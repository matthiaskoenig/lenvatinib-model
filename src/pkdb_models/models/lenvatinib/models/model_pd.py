"""Model for the serum biomarkers of lenvatinib, the PD component of the body.

The model is the PD component of the body model (`pd_component` of
`definition.py`): it reads the unbound lenvatinib of the venous plasma through
its input port, which drives the inhibition of the receptor kinases (one
potency for all) and through it the four serum biomarkers VEGF, ANG2, FGF19
and FGF23 and the thyroid tumour, and
it changes no parameter of the body. In the flat model the input is the element
of the body (`Cve_free_lvn`), the other elements are `PD__<id>`.

Run as a script the module writes the model on its own (`lenvatinib_pd.xml`
and its ODEs), where the unbound lenvatinib stays at its own value.
"""

import numpy as np
from sbmlutils.factory import (
    AssignmentRule,
    # Compartment,
    FactoryResult,
    InitialAssignment,
    Model,
    Parameter,
    RateRule,
    # Species,
    UnitDefinition,
    ValidationOptions,
    create_model,
)
from sbmlutils.metadata import (
    BQB,
    SBO,
)

from pkdb_models.models.lenvatinib.models import annotations, templates
from pkdb_models.models.lenvatinib.models.fits import FITS


class U(templates.U):
    """Units of the pharmacodynamic model."""

    ng_per_l = UnitDefinition("ng_per_l", "ng/l")


# ----------------------------------------------------------------------------------
#: the readouts of the effects with data: serum biomarkers VEGF, ANG2, FGF19, FGF23
pd_names: dict[str, str] = {
    "VEGF": "VEGF",
    "ANG2": "ANG2",
    "FGF19": "FGF19",
    "FGF23": "FGF23",
}

#: the baselines of uHCC subjects; a study sets its measured baseline
pd_reference_values: dict[str, float] = {
    "VEGF": 270,  # [ng/l] approx. median baseline serum biomarker concentration in uHCC patients from FigS2 (Finn2021)
    "ANG2": 4800,  # [ng/l] approx. median baseline serum biomarker concentration in uHCC patients from FigS2 (Finn2021)
    "FGF19": 250,  # [ng/l] approx. median baseline serum biomarker concentration in uHCC patients from FigS2 (Finn2021)
    "FGF23": 60,  # [ng/l] approx. median baseline serum biomarker concentration in uHCC patients from FigS2 (Finn2021)
}

pd_units: dict[str, UnitDefinition] = {
    "VEGF": U.ng_per_l,
    "ANG2": U.ng_per_l,
    "FGF19": U.ng_per_l,
    "FGF23": U.ng_per_l,
}

#: the direction of the effect: Finn2021
pd_directions: dict[str, str] = {"VEGF": "+", "ANG2": "-", "FGF19": "+", "FGF23": "+"}

#: the response half-lives of the biomarkers [hr]: assumptions for VEGF and
#: ANG2, whose first measurement after the start is on day 15 (Finn2021), so
#: their response is complete in the data; the half-lives of FGF19 and FGF23,
#: whose increase is measured first at C3D1 and C4D1 (about 8 and 12 weeks),
#: are the start values of their fitted `kout_FGF19` and `kout_FGF23`
#: (`FITTED_KOUT`)
pd_half_lives: dict[str, float] = {
    "VEGF": 24.0,  # [hr] fixed assumption
    "ANG2": 24.0,  # [hr] fixed assumption
    "FGF19": 500.0,  # [hr] start value of the fit
    "FGF23": 400.0,  # [hr] start value of the fit
}

#: the biomarkers whose rate constant of the response is fitted (fit PD,
#: `fitting/parameters.py`), the others take theirs from `pd_half_lives`
FITTED_KOUT: frozenset[str] = frozenset({"FGF19", "FGF23"})

#: the maximal effect of the drug on the response of a biomarker [-]: for VEGF
#: the largest fraction of the elimination which the inhibition removes, for
#: ANG2 the largest fraction of the production it removes, and for FGF19 and
#: FGF23 the largest relative increase of the production. They are fitted to
#: the changes of Finn2021 (fit PD); the values here are the start values of
#: the fit, the model takes the fitted ones from the record of the adopted fit.
pd_Emaxs: dict[str, float] = {
    "VEGF": 0.9,  # [-] start value
    "ANG2": 0.6,  # [-] start value (Finn2021 C1D15: -29.4 %)
    "FGF19": 1.0,  # [-] start value (Finn2021 C3D1: +40.8 %)
    "FGF23": 1.0,  # [-] start value (Finn2021 C4D1: +30.6 %)
}

#: the potency of lenvatinib, one for all receptors of the biomarkers and of
#: the tumour [mM]: the IC50 of VEGFR2 in the kinase assay, 4 nM (Matsui2008),
#: the main target. The IC50 of FGFR1 (61 nM) and FGFR4 (43 nM, Tohyama2014)
#: are above the unbound lenvatinib of the patients (about 6.5 nM on average
#: at 24 mg), where their inhibition is proportional to the concentration and
#: only the ratio of Emax to IC50 is determined by the data (Finn2021, two
#: doses); with the one potency the biomarkers differ only in the direction,
#: the size (Emax) and the rate of their response.
IC50 = 4.0e-6

# the tables above describe the same biomarkers
for _table_name, _table in (
    ("pd_reference_values", pd_reference_values),
    ("pd_units", pd_units),
    ("pd_directions", pd_directions),
    ("pd_half_lives", pd_half_lives),
    ("pd_Emaxs", pd_Emaxs),
):
    if set(_table) != set(pd_names):
        raise ValueError(
            f"`{_table_name}` describes {sorted(_table)}, `pd_names` {sorted(pd_names)}"
        )

# ----------------------------------------------------------------------------------

_m = Model(
    sid="PD",
    name="Model for the serum biomarkers of lenvatinib.",
    notes="""
    # Model for the effects on serum biomarkers of lenvatinib

    Lenvatinib is a multikinase inhibitor targeting VEGFR1-3, FGFR1-4, PDGFR-alpha,
    RET, and KIT. The serum biomarkers VEGF, ANG2, FGF19, and FGF23 are
    considered in this model to characterize the pharmacodynamic response
    to lenvatinib, as changes in their circulating concentrations have been
    reported during treatment (Finn2021).
    The unbound lenvatinib concentration in venous plasma (Cve_free_lvn)
    is used to describe the inhibition of the receptor kinases, with one
    potency for all receptors (the IC50 of VEGFR2, the main target):

    I_lvn = Cve_free_lvn / (Cve_free_lvn + IC50_lvn)

    The IC50 of FGFR1 and FGFR4 in the kinase assays are above the unbound
    lenvatinib of the patients, where the data determine only the ratio of
    the maximal effect to the IC50, so all biomarkers share the one potency
    and differ in the direction, the size and the rate of their response.

    VEGF is represented by an indirect-response model. Lenvatinib is assumed to
    reduce VEGF elimination through VEGFR2-related processes, resulting in
    increased circulating VEGF. This represents a modeling hypothesis.
    The VEGF concentration relative to baseline (VEGF_ratio) follows:

    dVEGF_ratio/dt = kout_VEGF * (1 - (1 - Emax_VEGF * I_lvn) * VEGF_ratio)

    The serum VEGF concentration is calculated as:

    VEGF = VEGF_ref * VEGF_ratio

    ANG2 is an endothelial-derived ligand of TIE2 (Fiedler2004).
    VEGF has been shown to increase ANG2 expression in endothelial cells
    (Oh1999). Therefore, the model assumes that inhibition of VEGF signalling
    by lenvatinib indirectly reduces ANG2 production.

    ANG2 is represented by an indirect-response model with inhibited
    production. The ANG2 concentration relative to baseline (ANG2_ratio)
    follows:

    dANG2_ratio/dt = kout_ANG2 * (1 - Emax_ANG2 * I_lvn - ANG2_ratio)

    The serum ANG2 concentration is calculated as:

    ANG2 = ANG2_ref * ANG2_ratio

    This is a simplified modelling assumption. The specific contribution
    of VEGFR2 inhibition to circulating ANG2 changes has not been established.
    Tumour response and hypoxia, which also change ANG2, are not modelled.

    FGF19 and FGF23 are hormones that regulate their own physiological
    pathways through FGF receptors. They are not direct targets of lenvatinib;
    instead, lenvatinib inhibits their receptors (Finn2021).

    FGF19 regulates liver bile acid synthesis through FGFR4, while FGF23
    regulates renal phosphate reabsorption through FGFR1. The model assumes
    that receptor inhibition interrupts their feedback regulation and
    increases hormone production:

    dFGF19_ratio/dt = kout_FGF19 * (1 + Emax_FGF19 * I_lvn - FGF19_ratio)

    FGF19 = FGF19_ref * FGF19_ratio

    dFGF23_ratio/dt = kout_FGF23 * (1 + Emax_FGF23 * I_lvn - FGF23_ratio)

    FGF23 = FGF23_ref * FGF23_ratio

    These are simplified modelling assumptions. Tumour-derived FGF19,
    bile acid concentrations and the phosphate regulation are not modelled.

    ## Thyroid tumour and thyroglobulin

    The tumour of differentiated thyroid cancer (SELECT, Robinson2016,
    Tahara2017) is described by its volume relative to the baseline, in three
    pools: the viable tumour which is sensitive to lenvatinib (Vs), the viable
    tumour which is resistant to it (Vr, the fraction f_res_tumor of the
    baseline) and the dead tumour tissue (D) which the kill forms and which is
    cleared slowly. The antiangiogenic effect, the inhibition of VEGFR2
    (I_lvn),
    kills the sensitive tumour and slows the growth of the resistant one:

    dVs/dt = kg_tumor * Vs - kd_tumor * I_lvn * Vs

    dVr/dt = kg_tumor * (1 - Emax_growth_tumor * I_lvn) * Vr

    dD/dt = kd_tumor * I_lvn * Vs - k_clear_tumor * D

    The sum of the target lesion diameters (SLD, RECIST 1.1) reads the whole
    tumour tissue, viable and dead, of lesions which shrink alike in every
    direction, so its ratio to the baseline is the cube root of the volume
    ratio:

    SLD_ratio = (Vs + Vr + D)^(1/3)
    SLDv_ratio = (Vs + Vr)^(1/3)    (the viable lesion of mRECIST)

    Thyroglobulin (Tg) is made by the viable thyroid tumour cells, so its
    production follows the viable volume, and it is cleared from the serum
    with its half-life:

    dTg_ratio/dt = kout_Tg * (Vs + Vr - Tg_ratio)

    The serum Tg thus falls fast and stays at the resistant rest, while the
    SLD falls slowly as the dead tissue clears. Without lenvatinib the tumour
    grows and Tg rises (placebo). The pools are dimensionless (1 at the
    baseline); the model gives no absolute volume or Tg concentration.
    """
    + templates.terms_of_use,
    creators=templates.creators,
    units=U,
    model_units=templates.model_units,
    annotations=[
        *annotations.model,
        (BQB.HAS_PROPERTY, "NCIT:C15720"),  # pharmacodynamics
    ],
)

# the venous plasma of lenvatinib is defined in the body model
# _m.compartments = [
#     Compartment(
#         "Vve",
#         metaId="meta_Vve",
#         value=1,
#         unit=U.liter,
#         constant=False,
#         name="venous blood",
#         sboTerm=SBO.PHYSICAL_COMPARTMENT,
#         annotations=annotations.compartments["ve"],
#     ),
# ]

_m.parameters = [
    Parameter(
        "Cve_free_lvn",
        0.0,
        U.mM,
        constant=False,
        name="lenvatinib free concentration (venous blood)",
        sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
        notes="""
        The unbound lenvatinib of the venous plasma (`Cve_free_lvn` of the
        body), read through the port; it drives the inhibition of the
        receptors. It stays at 0 in the model on its own.
        """,
        port=True,
    ),
]
_m.parameters.extend(
    [
        Parameter(
            "IC50_lvn",
            value=IC50,
            unit=U.mM,
            name="IC50 lenvatinib",
            sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
            notes="""
            One potency for all receptors, the IC50 of VEGFR2 in the kinase
            assay (4 nM, Matsui2008).
            """,
        ),
        Parameter(
            "I_lvn",
            np.nan,
            U.dimensionless,
            constant=False,
            name="inhibition of the receptor kinases",
            sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
        ),
    ]
)
_m.rules.append(
    AssignmentRule(
        "I_lvn",
        "Cve_free_lvn/(Cve_free_lvn + IC50_lvn)",
        unit=U.dimensionless,
    )
)

_m.rate_rules = []

for sid, pname in pd_names.items():
    unit = pd_units[sid]
    _m.parameters.extend(
        [
            # baseline values
            Parameter(
                sid=f"{sid}_ref",
                name=f"{pname} reference",
                value=pd_reference_values[sid],
                unit=unit,
                constant=True,
                sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
            ),
            # effect
            Parameter(
                sid=f"Emax_{sid}",
                name=f"relative maximal effect {pname} (magnitude)",
                **FITS.parameter(f"PD__Emax_{sid}", unit=U.dimensionless),
                sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
            ),
            Parameter(
                sid=f"kout_{sid}",
                name=f"elimination rate constant {pname}",
                **(
                    FITS.parameter(f"PD__kout_{sid}", unit=U.per_min)
                    if sid in FITTED_KOUT
                    else {
                        "value": np.log(2) / (pd_half_lives[sid] * 60),
                        "unit": U.per_min,
                        "notes": (
                            "Effective biomarker elimination rate constant "
                            "calculated from the assumed response half-life."
                        ),
                    }
                ),
                constant=True,
                sboTerm=SBO.KINETIC_CONSTANT,
            ),
            # dynamical values
            Parameter(
                sid=sid,
                name=pname,
                value=pd_reference_values[sid],
                unit=unit,
                constant=False,
                sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
            ),
            Parameter(
                f"{sid}_ratio",
                name=f"{pname} ratio",
                value=1,  # 1 means 100% of the baseline concentration
                unit=U.dimensionless,
                constant=False,
                sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
                notes=f"The {pname} relative to its baseline.",
            ),
            Parameter(
                f"{sid}_change",
                name=f"{pname} change",
                value=np.nan,
                unit=unit,
                constant=False,
                sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
            ),
            Parameter(
                f"{sid}_relchange",
                name=f"{pname} relative change",
                value=np.nan,
                unit=U.dimensionless,
                constant=False,
                sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
                notes=f"Change of the {pname} relative to its baseline.",
            ),
        ]
    )
    _m.rules.extend(
        [
            AssignmentRule(
                sid,
                f"{sid}_ref * {sid}_ratio",
                unit=unit,
            ),
            AssignmentRule(f"{sid}_change", f"{sid} - {sid}_ref", unit=unit),
            AssignmentRule(
                f"{sid}_relchange",
                f"{sid}_ratio - 1 dimensionless",
                unit=U.dimensionless,
            ),
        ]
    )

    # Calculate how the biomarker ratio changes over time in response to lenvatinib
    inhibition = "I_lvn"
    if sid == "VEGF":
        # Inhibited elimination
        formula = (
            f"kout_{sid} * (1 dimensionless - "
            f"(1 dimensionless - Emax_{sid} * {inhibition}) "
            f"* {sid}_ratio)"
        )
    else:
        # Inhibited or stimulated production
        formula = (
            f"kout_{sid} * (1 dimensionless {pd_directions[sid]} "
            f"Emax_{sid} * {inhibition} - {sid}_ratio)"
        )
    _m.rate_rules.append(
        RateRule(
            f"{sid}_ratio",
            formula,
            U.per_min,
        )
    )


# ----------------------------------------------------------------------------------
# thyroid tumour and thyroglobulin
# ----------------------------------------------------------------------------------
#: the parameters of the thyroid tumour [value, unit, name, notes]; the values
#: are the start values of the fit of the tumour (fit TUMOR) until it is
#: adopted
_MIN_PER_DAY = 24 * 60
tumor_parameters: dict[str, tuple[float, UnitDefinition, str, str]] = {
    "kg_tumor": (
        0.003 / _MIN_PER_DAY,
        U.per_min,
        "growth rate constant thyroid tumour",
        "Start value: the serum Tg of the placebo arm of Tahara2017 rises by "
        "50 to 80 % over 16 to 32 weeks, about 0.003/day.",
    ),
    "kd_tumor": (
        0.16 / _MIN_PER_DAY,
        U.per_min,
        "maximal kill rate constant sensitive thyroid tumour",
        "Start value: the serum Tg falls by about 60 % within 2 weeks of "
        "24 mg lenvatinib daily (Robinson2016, Tahara2017).",
    ),
    "f_res_tumor": (
        0.12,
        U.dimensionless,
        "resistant fraction of the thyroid tumour at baseline",
        "Start value: the serum Tg plateaus at about -85 to -88 % from week "
        "16 of 24 mg lenvatinib daily (Robinson2016).",
    ),
    "Emax_growth_tumor": (
        1.0,
        U.dimensionless,
        "maximal inhibition of the growth of the resistant thyroid tumour",
        "Start value: the growth of the resistant tumour stops at full "
        "inhibition of the receptor kinases.",
    ),
    "k_clear_tumor": (
        np.log(2) / (35 * _MIN_PER_DAY),
        U.per_min,
        "clearance rate constant dead thyroid tumour tissue",
        "Start value: a half-life of 5 weeks of the dead tissue, the SLD "
        "falls by 25 % within 8 weeks (Robinson2016).",
    ),
    "kout_Tg": (
        np.log(2) / (65 * 60),
        U.per_min,
        "elimination rate constant thyroglobulin",
        "Fixed: the serum half-life of thyroglobulin of about 65 hr after "
        "thyroidectomy (Hocevar1997).",
    ),
}
#: the parameters of the tumour fitted by the fit TUMOR; the values above are
#: their start values, the model takes the fitted ones from the adopted record
FITTED_TUMOR: frozenset[str] = frozenset(
    {"kg_tumor", "kd_tumor", "f_res_tumor", "Emax_growth_tumor", "k_clear_tumor"}
)
for _pid, (_value, _unit, _name, _notes) in tumor_parameters.items():
    _m.parameters.append(
        Parameter(
            _pid,
            constant=True,
            name=_name,
            sboTerm=SBO.KINETIC_CONSTANT
            if _unit is U.per_min
            else SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
            **(
                FITS.parameter(f"PD__{_pid}", unit=_unit)
                if _pid in FITTED_TUMOR
                else {"value": _value, "unit": _unit, "notes": _notes}
            ),
        )
    )
_m.parameters.extend(
    [
        Parameter(
            "Vs_tumor",
            np.nan,
            U.dimensionless,
            constant=False,
            name="viable sensitive thyroid tumour (relative volume)",
            sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
        ),
        Parameter(
            "Vr_tumor",
            np.nan,
            U.dimensionless,
            constant=False,
            name="viable resistant thyroid tumour (relative volume)",
            sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
        ),
        Parameter(
            "D_tumor",
            0.0,
            U.dimensionless,
            constant=False,
            name="dead thyroid tumour tissue (relative volume)",
            sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
        ),
        Parameter(
            "V_viable_tumor",
            np.nan,
            U.dimensionless,
            constant=False,
            name="viable thyroid tumour (relative volume)",
            sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
        ),
        Parameter(
            "V_tumor",
            np.nan,
            U.dimensionless,
            constant=False,
            name="thyroid tumour (relative volume)",
            sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
            notes="The viable and the dead tumour tissue relative to the "
            "volume of the tumour at baseline.",
        ),
        Parameter(
            "SLD_ratio",
            np.nan,
            U.dimensionless,
            constant=False,
            name="sum of target lesion diameters ratio",
            sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
            notes="The sum of the target lesion diameters (RECIST 1.1) "
            "relative to its baseline.",
        ),
        Parameter(
            "SLD_relchange",
            np.nan,
            U.dimensionless,
            constant=False,
            name="sum of target lesion diameters relative change",
            sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
        ),
        Parameter(
            "SLDv_ratio",
            np.nan,
            U.dimensionless,
            constant=False,
            name="sum of viable target lesion diameters ratio",
            sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
            notes="The sum of the diameters of the viable (arterially "
            "enhancing) target lesions (mRECIST) relative to its baseline: "
            "the viable tumour without the dead tissue, which RECIST 1.1 "
            "measures with the whole lesion (`SLD_ratio`).",
        ),
        Parameter(
            "SLDv_relchange",
            np.nan,
            U.dimensionless,
            constant=False,
            name="sum of viable target lesion diameters relative change",
            sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
        ),
        Parameter(
            "Tg_ratio",
            1.0,
            U.dimensionless,
            constant=False,
            name="thyroglobulin ratio",
            sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
            notes="The serum thyroglobulin relative to its baseline.",
        ),
        Parameter(
            "Tg_relchange",
            np.nan,
            U.dimensionless,
            constant=False,
            name="thyroglobulin relative change",
            sboTerm=SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER,
        ),
    ]
)
# the viable pools start at their fractions of the baseline
_m.assignments = [
    InitialAssignment(
        "Vs_tumor", "1 dimensionless - f_res_tumor", unit=U.dimensionless
    ),
    InitialAssignment("Vr_tumor", "f_res_tumor", unit=U.dimensionless),
]
_m.rules.extend(
    [
        AssignmentRule("V_viable_tumor", "Vs_tumor + Vr_tumor", unit=U.dimensionless),
        AssignmentRule("V_tumor", "V_viable_tumor + D_tumor", unit=U.dimensionless),
        AssignmentRule("SLD_ratio", "V_tumor^(1/3)", unit=U.dimensionless),
        AssignmentRule(
            "SLD_relchange", "SLD_ratio - 1 dimensionless", unit=U.dimensionless
        ),
        AssignmentRule("SLDv_ratio", "V_viable_tumor^(1/3)", unit=U.dimensionless),
        AssignmentRule(
            "SLDv_relchange", "SLDv_ratio - 1 dimensionless", unit=U.dimensionless
        ),
        AssignmentRule(
            "Tg_relchange", "Tg_ratio - 1 dimensionless", unit=U.dimensionless
        ),
    ]
)
_m.rate_rules.extend(
    [
        RateRule(
            "Vs_tumor",
            "kg_tumor * Vs_tumor - kd_tumor * I_lvn * Vs_tumor",
            U.per_min,
        ),
        RateRule(
            "Vr_tumor",
            "kg_tumor * (1 dimensionless - Emax_growth_tumor * I_lvn) * Vr_tumor",
            U.per_min,
        ),
        RateRule(
            "D_tumor",
            "kd_tumor * I_lvn * Vs_tumor - k_clear_tumor * D_tumor",
            U.per_min,
        ),
        RateRule(
            "Tg_ratio",
            "kout_Tg * (V_viable_tumor - Tg_ratio)",
            U.per_min,
        ),
    ]
)

model_pd = _m


if __name__ == "__main__":
    from sbmlsim_core import OdeSystem

    from pkdb_models.models.lenvatinib import MODEL_BASE_PATH

    results: FactoryResult = create_model(
        model=model_pd,
        filepath=MODEL_BASE_PATH / "lenvatinib_pd.xml",
        sbml_level=3,
        sbml_version=2,
        validation_options=ValidationOptions(units_consistency=True),
    )
    # create differential equations
    md_path = MODEL_BASE_PATH / "lenvatinib_pd.md"
    ode_system = OdeSystem.from_sbml(results.sbml_path)
    ode_system.write(md_path)
