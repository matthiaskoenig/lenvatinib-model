"""The definition of the lenvatinib model on the PBPK library `pkpdsim.pbpk`.

Lenvatinib is a multikinase inhibitor of the VEGF receptors. It is bound to the
plasma proteins by about 98 % (fraction unbound 2.2 %, Mano2015) and stays
mostly outside the erythrocytes (blood to plasma ratio 0.6, Dubbelman2015), so
the studies measure it in plasma (`Carm_lvn`) and its unbound concentration
(`Carm_free_lvn`, by equilibrium dialysis or ultrafiltration; the centrifugal
filtration of the hepatic and renal impairment studies measures about three
times as much, `Carm_free_uc_lvn`). It is absorbed almost completely (1.86 %
of a dose of 14C-lenvatinib is recovered unchanged in the feces), metabolized
in the liver by CYP3A4 into the O-desmethyl metabolite M2 (`lvn_m2`, about 5 %
of the dose) and by CYP3A4 (the N-oxide M3), aldehyde oxidase (M5) and
non-enzymatic pathways into the other metabolites, which the model lumps as
`lvn_mx` in lenvatinib equivalents, as the assays of the total radioactivity
report them. The metabolites leave the hepatocytes into the bile and are
filtered into the urine; the dose is recovered as 63.6 % in the feces and
24.7 % in the urine (Dubbelman2015). Lenvatinib distributes into the tissues
and slowly into a deep pool of them (`SlowPool`), which gives the terminal
half-life of 22 to 35 hr.

CYP3A4 carries only a small part of the clearance: ketoconazole 400 mg, a
strong inhibitor, raises the AUC 1.15-fold and rifampicin for 14 days lowers it
to 0.82 (Shumaker2015a, Shumaker2014a), which is about 14 % of the clearance.
The model splits the formation of the other metabolites into the CYP3A4 part
(`LVN2M3`, 9 % of it, the N-oxide) and the part which CYP3A4 does not carry
(`LVN2MX`, aldehyde oxidase and the non-enzymatic pathways), so that the
activity `LI__f_cyp3a4` of the experiments acts on the CYP3A4 share alone; the
hand-written model had that share as its parameter `LI__fm_cyp3a4`.

The library builds the whole body, the segmented intestine with the dissolution
of the capsule and the oral solution, the liver with the metabolism and the
biliary excretion and the kidney with the filtration of lenvatinib and its
metabolites. The capsule dissolves by a Weibull function with a lag time
(`WeibullDissolution`): the fasted profiles of Shao2024 have no lenvatinib
before 0.33 hr and then rise steeply, and the fed profiles have none before
2 hr, which the lag of the fed state (`lag_ref_lvn * f_lag_fed_lvn`, 2 hr) and
the fed gastric emptying of the library (a mean residence of 63.5 instead of
22.8 min) describe; the hand-written model slowed a first order dissolution
with its own fed factor and could not delay the onset at all (TODO.md). The
model gives tmax 2.9 hr fasted and 4.8 hr fed with Cmax 0.74 of the fasted
state (Shao2024: 2.5 and 5.4-6.1 hr, Cmax 0.91), the rest of the food effect
is the refit's (TODO.md, food). The oral solution of 14C-lenvatinib (Dubbelman2015) is the
route `SOLDOSE_lvn` of the library instead of a factor of the dissolution.

The hand-written model ran on an exchange with one rest compartment and on the
total plasma concentration: its rates are converted to the organs and to the
unbound plasma concentration of the library (a rate of the liver times the
ratio of the liver volumes, a tissue exchange times `Kp/fu`, a renal clearance
relative to the GFR times the ratio of the GFRs), see
`pbpk-verify/lenvatinib/tables.md`. The converted values (`OLD`, `BOOTSTRAP_PK`)
are the start values and the bounds of the fit of the library model
(`fitting/parameters.py`); the values of the fitted parameters of this
definition come from the record of its adopted fit (`fitted`, `models/fits.py`).
"""

from pkpdsim.pbpk import (
    NONNEGATIVE,
    Binding,
    Direction,
    Erythrocytes,
    Excretion,
    FirstOrder,
    Formula,
    Kp,
    Membrane,
    Metabolism,
    ModelParameter,
    Observer,
    Organ,
    Part,
    PBPKDefinition,
    PDComponent,
    RateOf,
    Route,
    SegmentedIntestine,
    Sex,
    SlowPool,
    Substance,
    Transport,
    U,
    Value,
    Variants,
    WeibullDissolution,
    fitted,
    reference_individual,
)
from sbmlutils.factory.units import UnitType

from pkdb_models.models.lenvatinib.models import annotations, templates
from pkdb_models.models.lenvatinib.models.fits import FITS
from pkdb_models.models.lenvatinib.models.model_pd import model_pd

#: the builds of the model: the male and the female reference individual of the
#: library. Backes2021 (26 women with endometrial or ovarian cancer),
#: Nakamichi2015 (7 of 9 women, the 20 mg group all women), Shao2024 (29 women
#: of the 50 who completed) and Yamada2011 (17 of 27 women) are mostly women
#: and run on the female build; the CT+TT group
#: of Li2020a is 11 women and 8 men and runs on the female build as well
#: (`simulation_sexes`). Every other study is mostly men and states its counts
#: in its docstring.
SEXES: tuple[Sex, ...] = (Sex.MALE, Sex.FEMALE)

#: the adopted fit of the hand-written model, from which the start values and
#: the bounds of the fit of the library model are bootstrapped
#: (`fitting/parameters.py`); the values of this definition come from the
#: adopted fit of the library model (`fitted(FITS.parameter(...))`). Its record
#: is no longer in `models/output/fits`, which tracks the adopted record of the
#: library model only: its values are `OLD` below, the id names their source.
BOOTSTRAP_PK = "PK_20261017_192625__cdb45"

#: the adopted values of the PK fit of the hand-written model (`BOOTSTRAP_PK`)
OLD: dict[str, float] = {
    "GU__Ka_dis_lvn": 0.501818475674732,  # 1/hr
    "GU__SOLUTION_f_dissolution": 5.439152567047954,
    "GU__FED_f_dissolution": 0.528021645021382,
    "LI__LVN2MX_k": 3.2692642871533053,  # 1/min
    "LI__LVN2M2_k": 0.22089135565776932,  # 1/min
    "ftissue_lvn": 252.51735647478756,  # l/min
    "Kp_lvn": 0.5991229674165036,
    "KI__LVNEX_f": 0.5392201200622603,
    "KI__M2EX_f": 1.2011862415209278,
    "KI__MXEX_f": 0.36426794522158595,
    "LI__M2EXBI_k": 2.335296678339941,  # 1/min
    "LI__MXEXBI_k": 0.058313294866139335,  # 1/min
    "GU__MXEXC_k": 0.00046062169500225625,  # 1/min
}
#: the fixed values of the hand-written model which the model converts: the
#: deep pool of the tissue (outside the fit record), the fraction of the flux
#: leaving the lumen which is absorbed, the absorption from the lumen [1/min],
#: the exchange of the liver with its plasma [1/min], the export of the
#: metabolites from the hepatocytes [1/min] and the CYP3A4 share of the
#: formation of the other metabolites
OLD_FIXED: dict[str, float] = {
    "Kpdeep_lvn": 3.2,
    "kdeep_lvn": 5.4e-4,  # 1/min
    "GU__F_lvn_abs": 0.98,
    "GU__LVNABS_k": 0.05,  # 1/min
    "LI__LVNIM_k": 1000.0,  # 1/min
    "LI__M2EX_k": 1000.0,  # 1/min
    "LI__fm_cyp3a4": 0.09,
}

#: the molecular weight of lenvatinib [g/mole]
MR_LVN = 426.86
#: the molecular weight of the O-desmethyl metabolite M2 [g/mole]
MR_M2 = 412.83

#: the fraction unbound of lenvatinib in plasma, 2.2 % (Mano2015; 97.9 to 98.6
#: % bound to the plasma proteins, mostly to albumin). It is fixed and never
#: fitted: with it every rate of the model acts on `fu*C`, so the fraction
#: unbound and the clearances are not identifiable against each other.
FU_LVN = 0.022
#: the source of the fraction unbound
MANO2015 = (
    "Mano Y, Kusano K. A validated LC-MS/MS method of total and unbound "
    "lenvatinib quantification in human serum for protein binding studies by "
    "equilibrium dialysis. J Pharm Biomed Anal 114:82-87, 2015, PMID 26026255, "
    "doi:10.1016/j.jpba.2015.05.008"
)
#: the source of the binding measured in renal and in hepatic impairment
MANO2019 = (
    "Mano Y, Mizuo H. Minimal impact of hepatic and renal impairment on plasma "
    "protein binding of lenvatinib. Biopharm Drug Dispos 40(5-6):220-223, 2019, "
    "doi:10.1002/bdd.2204"
)
#: the source of the label of lenvatinib
LABEL = (
    "LENVIMA (lenvatinib) US prescribing information, Eisai, revised 2024, "
    "reference ID 206947s030"
)
#: the blood to plasma ratio of lenvatinib, 0.6 (Dubbelman2015, the mass
#: balance study of 14C-lenvatinib). The hand-written model stated it in its
#: notes and carried plasma concentrations in its flows.
BP_LVN = 0.6
#: the source of the blood to plasma ratio, of the excretion in urine and feces
#: and of the plasma concentrations of lenvatinib, M2 and the total
#: radioactivity
DUBBELMAN2015 = (
    "Dubbelman AC, Nijenhuis CM, Jansen RS, et al. Pharmacokinetics and "
    "excretion of 14C-lenvatinib in patients with advanced solid tumours or "
    "lymphomas. Invest New Drugs 33(1):233-240, 2015, PMID 25377424, "
    "doi:10.1007/s10637-014-0181-7"
)
#: the source of the unbound lenvatinib by centrifugal filtration
SHUMAKER2015 = (
    "Shumaker R, Aluri J, Fan J, et al. Influence of hepatic impairment on "
    "lenvatinib pharmacokinetics following single-dose oral administration. "
    "J Clin Pharmacol 55(3):317-327, 2015, PMID 25204557, doi:10.1002/jcph.398"
)
#: the percent free of lenvatinib in healthy subjects by the centrifugal
#: filtration of Shumaker2015 (Amicon Ultracel-3K, 7000 rcf, 30 min, which
#: the study calls ultracentrifugation): 6.3 % (SD 1.2 %, 4.4 to 8.4 %), the
#: ratio of the AUC of the unbound and the total lenvatinib
FU_LVN_UC = 0.063

#: the source of the fasted and fed profiles of the capsules
SHAO2024 = (
    "Shao R, Li X, Hu Y, et al. Bioequivalence and food effect of lenvatinib "
    "mesylate capsules in healthy Chinese subjects. Drug Des Devel Ther "
    "18:1427-1437, 2024, doi:10.2147/DDDT.S455161"
)

#: the liver tissue of the hand-written model at its 75 kg (`Vli_tissue`,
#: `BW*FVli*(1 - Fblood)` = 75 * 0.021 * 0.98), whose concentration its rates
#: of the liver read [l]
_VLI_OLD = 75 * 0.0210 * (1 - 0.02)
#: the male reference individual of the library (ICRP 89)
_REF = reference_individual(Sex.MALE)
#: the liver of the reference individual [l]
_VLI_REF = _REF.volumes[Organ.LIVER]
#: the healthy GFR of the male reference individual of the library [ml/min],
#: against which the renal clearances of the hand-written model are converted;
#: `GFR_base` of a build follows the body surface area of its individual, and
#: `test_the_healthy_gfr_is_the_one_of_the_reference_individual` measures it
_GFR_REF = _REF.gfr * 1000
#: the healthy GFR of the hand-written model [ml/min], relative to which its
#: renal clearances were fitted
_GFR_OLD = 101.0
#: the hematocrit of the male reference individual of the library (ICRP 89), at
#: which the blood to plasma ratio gives the blood cell to plasma coefficient.
#: The library exposes no accessor for it, so it is copied here; a blood to
#: plasma ratio of a build follows its hematocrit.
_HCT_MALE = 0.43


def _kbc(bp: float) -> float:
    """Get the blood cell to plasma coefficient of a blood to plasma ratio.

    `BP = 1 - HCT + HCT*Kbc` at the hematocrit of the male reference
    individual, so the blood to plasma ratio of the build follows its
    hematocrit.
    """
    return (bp - (1 - _HCT_MALE)) / _HCT_MALE


def per_volume(value: float, fu: float = 1.0) -> float:
    """Convert a first order constant of the hand-written liver to the library.

    The hand-written model had `k*Vli_tissue*C` with the concentration of its
    liver tissue, which its fast exchange held at `fu` times the plasma
    concentration; the library has `k*Vli*Cu_ti` per litre of its liver on the
    unbound concentration of the merged tissue, which the same fast exchange
    holds at `fu` times the plasma concentration: `k*Vli_tissue/Vli` for a
    rate on the same concentration, divided by `fu` for a rate which the
    library puts on the unbound concentration of an exchange the hand-written
    model wrote on the total one.
    """
    return value * _VLI_OLD / (_VLI_REF * fu)


def reabsorbed(factor: float) -> float:
    """Get the reabsorbed fraction of a renal clearance relative to the GFR.

    The hand-written model excreted `factor*fu*GFR*C` at its healthy GFR of
    101 ml/min, the library filters `fu*GFR*(1 - f_reabsorbed)*C` at the GFR
    of its reference individual: `1 - f_reabsorbed = factor*GFR_old/GFR_ref`.
    A clearance above the filtration of the unbound substance would need a
    secretion, which the port does not declare (the transporters of lenvatinib
    are the open item of TODO.md).
    """
    return 1.0 - factor * _GFR_OLD / _GFR_REF


def ftissue_unbound(ftissue: float, kp: float, fu: float) -> float:
    """Convert a whole-body exchange of the hand-written model to the library.

    The hand-written model exchanged `ftissue*(C - Cti/Kp)` with its rest
    compartment on the total plasma concentration, the library exchanges
    `ftissue*(Cu - Cu_ti)` on the unbound one, `Cu = fu*C` and `Cu_ti =
    fu/Kp*Cti`: the same flux at `ftissue*Kp/fu`.
    """
    return ftissue * kp / fu


def _fit(pid: str, unit: UnitType, notes: str) -> Value:
    """Get the value of a fitted parameter from the record of the adopted fit.

    The value, its uncertainty and the provenance of both come from the record
    (`models/fits.py`, `pkpdsim.pbpk.fitted`); the start value and the bounds
    of the fit are in `fitting/parameters.py`.
    """
    return fitted(FITS.parameter(pid, unit=unit), notes=notes)


#: the organs of the slow pool of lenvatinib: the tissues which drain into the
#: venous blood, the rest compartment of the hand-written model (every tissue
#: but the liver, the kidneys, the lung and the gut); the spleen, the pancreas
#: and the stomach drain into the portal vein of the library and are left out.
#: Their tissue volume is 60.5 l of the 64.1 l of the rest compartment of the
#: hand-written model at 75 kg, so the pool holds nearly the same amount.
DEEP_ORGANS: frozenset[Organ] = frozenset(
    {
        Organ.ADIPOSE,
        Organ.BONE,
        Organ.BRAIN,
        Organ.HEART,
        Organ.MUSCLE,
        Organ.SKIN,
        Organ.GONADS,
    }
)

LENVATINIB = Substance(
    "lvn",
    name="lenvatinib",
    mr=MR_LVN,
    annotations=annotations.species["lvn"],
    binding=Binding(
        fu=Value(
            FU_LVN,
            U.dimensionless,
            notes=(
                "The fraction unbound of lenvatinib in plasma, 2.2 % (97.9 to "
                "98.6 % bound, mostly to albumin; equilibrium dialysis in human "
                f"serum, Mano2015: {MANO2015}). It is not fitted: every rate of "
                "the model acts on `fu*C`, so the fraction unbound and the "
                "clearances are not identifiable against each other. "
                "Shumaker2015 measured 6.3 % (normal hepatic function) to 9.4 % "
                "(severe cirrhosis) with the ultracentrifugation of its assay, "
                "which the constant fraction of the model does not describe "
                "(TODO.md).\n\nThe binding is measured unchanged in renal "
                "impairment, so the CKD profile of the plasma proteins does not "
                "act on the fraction unbound (`ckd=False`): equilibrium dialysis "
                "gives 98.0 to 98.4 % bound in renal impairment and 97.5 to "
                "98.2 % in hepatic impairment, as in healthy volunteers "
                f"({MANO2019}), and 'Protein binding of lenvatinib is 97% to "
                "99%, which is independent of concentration, and is not impacted "
                "by hepatic or renal function' (12.3 Distribution of the label, "
                f"{LABEL}), which is also why 'renal impairment (creatinine "
                "clearance: 15-89 mL/min) did not have a significant effect on "
                "apparent oral clearance (CL/F)' (12.3 Specific Populations). "
                "The fraction unbound still follows albumin in cirrhosis, the "
                "factor of its binding protein."
            ),
        ),
        protein="albumin",
        ckd=False,
    ),
    erythrocytes=Erythrocytes(
        "equilibrium",
        kbc=Value(
            _kbc(BP_LVN),
            U.dimensionless,
            notes=(
                "The blood cell to plasma coefficient of lenvatinib from its "
                f"blood to plasma ratio {BP_LVN:g} (Dubbelman2015: "
                f"{DUBBELMAN2015}): lenvatinib stays mostly outside the "
                "erythrocytes. `Kbc = (BP - (1 - HCT))/HCT` at the hematocrit "
                f"{_HCT_MALE} of the male reference individual, so the blood to "
                "plasma ratio of a build follows its hematocrit. The "
                "hand-written model stated the ratio in its notes and carried "
                "the plasma concentration in its flows."
            ),
        ),
    ),
    distribution=Kp(
        value=_fit(
            "Kp_lvn",
            U.dimensionless,
            "The tissue to plasma coefficient of lenvatinib in every organ: the "
            "distribution of the first hours after a dose, which the fit "
            "identifies (profile 0.296 to 0.769). The hand-written model had "
            "the coefficient for its rest compartment alone.",
        ),
        ftissue=_fit(
            "ftissue_lvn",
            U.l_per_min,
            "The whole-body exchange of the unbound lenvatinib, shared over "
            "every tissue by volume; the liver has its share of it, which "
            "replaces the fast exchange `LI__LVNIM_k` of the hand-written "
            "model. The exchange is not identifiable upwards and sits at the "
            "upper bound of the fit, as in the hand-written model: above about "
            "135 l/min (the lower end of its profile) the distribution is "
            "limited by the blood flow and the plasma curve no longer changes "
            "(TODO.md).",
        ),
    ),
    excretion=Excretion(
        urine=True,
        fraction_reabsorbed=_fit(
            "f_reabsorbed_lvn",
            U.dimensionless,
            "The fraction of the filtered lenvatinib which is reabsorbed: the "
            "renal clearance of unchanged lenvatinib is 0.042 to 0.05 l/hr and "
            "0.64 % of a dose is recovered unchanged in the urine "
            "(Dubbelman2015, Shumaker2015), well below the filtration of its "
            "unbound fraction. The library filters "
            f"`fu*GFR*(1 - f_reabsorbed)` at the GFR {_GFR_REF:.1f} ml/min of "
            "the reference individual; the fit identifies the fraction "
            "(profile 0.321 to 0.881) from the urine of Dubbelman2015.",
        ),
    ),
)
"""Lenvatinib, metabolized in the liver by CYP3A4, aldehyde oxidase and
non-enzymatic pathways."""

M2 = Substance(
    "lvn_m2",
    name="M2 (O-desmethyl lenvatinib)",
    mr=MR_M2,
    annotations=annotations.species["lvn_m2"],
    # no binding (fu = 1) and no erythrocytes: neither is measured for M2, and
    # the hand-written model had neither (TODO.md: the metabolites)
    distribution=Kp(
        # M2 enters the liver only, which its biliary efflux needs (the efflux
        # crosses the apical membrane of the hepatocytes); the hand-written
        # model gave it no tissue either
        organs=frozenset({Organ.LIVER}),
        value=Value(
            1.0,
            U.dimensionless,
            notes=(
                "The liver tissue to plasma coefficient of M2: the fast export "
                "of the hand-written model held its hepatocytes at the plasma "
                "concentration of the liver, a coefficient of 1. M2 enters no "
                "other tissue, as in the hand-written model."
            ),
        ),
        ps={
            Organ.LIVER: Value(
                per_volume(OLD_FIXED["LI__M2EX_k"]),
                U.per_min,
                notes=(
                    "The fast exchange of M2 with the liver per litre of liver "
                    "(not fitted): the export of the hand-written model, "
                    f"{OLD_FIXED['LI__M2EX_k']:g} 1/min of its liver tissue of "
                    f"{_VLI_OLD} l, times the ratio of the liver volumes; the "
                    "hepatocytes equilibrate with their plasma within seconds."
                ),
            )
        },
    ),
    excretion=Excretion(
        urine=True,
        fraction_reabsorbed=_fit(
            "f_reabsorbed_lvn_m2",
            U.dimensionless,
            "The fraction of the filtered M2 which is reabsorbed: 0.13 % of a "
            "dose is recovered as M2 in the urine and 4.76 % in the feces "
            "(Dubbelman2015), so almost all of the M2 which the liver forms "
            "leaves with the bile. The fit puts the fraction at its lower "
            "bound of 1e-3, i.e. at the whole filtration of the unbound M2, "
            "and its profile is flat below 0.588: the hand-written model "
            "cleared M2 at 1.20 times the GFR, which needs a tubular "
            "secretion the library does not have, so the renal clearance of "
            "M2 cannot be raised any further (TODO.md, transporters).",
        ),
    ),
)
"""M2, the O-desmethyl metabolite of lenvatinib formed by CYP3A4 in the liver,
excreted into the bile and the urine."""

MX = Substance(
    "lvn_mx",
    name="other metabolites of lenvatinib",
    # the metabolites but M2 (M1, M3, M5 and the rest) are lumped into one
    # species in lenvatinib equivalents, as the assays of the total
    # radioactivity report them, so they carry the molecular weight of
    # lenvatinib
    mr=MR_LVN,
    annotations=annotations.species["lvn_mx"],
    distribution=Kp(
        organs=frozenset({Organ.LIVER}),
        value=Value(
            1.0,
            U.dimensionless,
            notes=(
                "The liver tissue to plasma coefficient of the other "
                "metabolites: the fast export of the hand-written model held "
                "its hepatocytes at the plasma concentration of the liver, a "
                "coefficient of 1. They enter no other tissue, as in the "
                "hand-written model."
            ),
        ),
        ps={
            Organ.LIVER: Value(
                per_volume(OLD_FIXED["LI__M2EX_k"]),
                U.per_min,
                notes=(
                    "The fast exchange of the other metabolites with the liver "
                    "per litre of liver (not fitted): the export of the "
                    "hand-written model, converted as the exchange of M2; the "
                    "hepatocytes equilibrate with their plasma within seconds."
                ),
            )
        },
    ),
    excretion=Excretion(
        urine=True,
        fraction_reabsorbed=_fit(
            "f_reabsorbed_lvn_mx",
            U.dimensionless,
            "The fraction of the filtered other metabolites which is "
            "reabsorbed: with the biliary excretion it sets the split of the "
            "metabolites between the urine (24.7 % of the dose) and the feces "
            "(63.6 %; Dubbelman2015). The fit lowers it to almost the whole "
            "filtration of the unbound metabolites and its profile is flat "
            "below 0.824: the split is carried by the biliary excretion "
            f"`LI__MXEXBI_k`. The GFR is {_GFR_REF:.1f} ml/min in the "
            "reference individual of the library.",
        ),
    ),
)
"""The other metabolites of lenvatinib, lumped into one species in lenvatinib
equivalents: formed by CYP3A4 (M3), aldehyde oxidase (M5) and non-enzymatic
pathways in the liver, excreted into the bile and the urine."""

CHEMISTRY = [
    Metabolism(
        "LVN2M2",
        Organ.LIVER,
        "lvn",
        {"lvn_m2": 1.0},
        FirstOrder(
            k=_fit(
                "LI__LVN2M2_k",
                U.per_min,
                "The O-demethylation of the unbound lenvatinib to M2 by CYP3A4 "
                "in the liver per litre of liver: about 5 % of the dose is "
                "recovered as M2 (Dubbelman2015). The metabolism is linear at "
                "the therapeutic doses. The fit bounds the rate below (profile "
                "above 0.053 1/min) and not above: the plasma M2 of "
                "Dubbelman2015 is the only data of it and is described poorly "
                "(TODO.md, M2 in plasma).",
            ),
            per_volume=True,
        ),
        protein="CYP3A4",
    ),
    Metabolism(
        "LVN2MX",
        Organ.LIVER,
        "lvn",
        {"lvn_mx": 1.0},
        FirstOrder(
            k=_fit(
                "LI__LVN2MX_k",
                U.per_min,
                "The formation of the other metabolites of the unbound "
                "lenvatinib by aldehyde oxidase (M5) and by the non-enzymatic "
                "pathways per litre of liver, which CYP3A4 does not carry and "
                "which no activity of the model changes (aldehyde oxidase is no "
                "protein of the library). It is most of the clearance of "
                "lenvatinib, CL/F 8.8 to 10.1 l/hr in healthy subjects. The "
                "CYP3A4 part of this pathway is `LVN2M3`, a fixed share of it. "
                "The fit bounds the rate below (profile above 1.108 1/min) and "
                "not above: at a higher rate the hepatic extraction is limited "
                "by the liver blood flow and the systemic clearance no longer "
                "follows the rate.",
            ),
            per_volume=True,
        ),
    ),
    Metabolism(
        "LVN2M3",
        Organ.LIVER,
        "lvn",
        {"lvn_mx": 1.0},
        FirstOrder(
            k=RateOf(
                "LVN2MX",
                Value(
                    OLD_FIXED["LI__fm_cyp3a4"] / (1 - OLD_FIXED["LI__fm_cyp3a4"]),
                    U.dimensionless,
                    notes=(
                        "The formation of the other metabolites by CYP3A4 (the "
                        "N-oxide M3) relative to the formation by aldehyde "
                        "oxidase and the non-enzymatic pathways: the share "
                        f"{OLD_FIXED['LI__fm_cyp3a4']:g} of the hand-written "
                        "model (`LI__fm_cyp3a4`, fixed) over the rest. With M2 "
                        "it makes CYP3A4 about 14 % of the clearance, which the "
                        "interaction studies measure: ketoconazole 400 mg "
                        "(about 95 % inhibition) raises the AUC 1.15-fold, "
                        "`1/(1 - 0.95*0.14)` (Shumaker2015a). The two rates are "
                        "not identifiable against each other from the plasma "
                        "data, which measure their sum, so the share is kept "
                        "and the sum is fitted."
                    ),
                ),
            ),
            per_volume=True,
        ),
        protein="CYP3A4",
    ),
    Transport(
        "M2EXBI",
        Organ.LIVER,
        "lvn_m2",
        Direction.EFFLUX,
        Membrane.APICAL,
        FirstOrder(
            k=_fit(
                "LI__M2EXBI_k",
                U.per_min,
                "The biliary excretion of M2 per litre of liver: M2 is found in "
                "the feces (4.76 % of the dose) but hardly in the plasma (Cmax "
                "0.61 ng/ml, 700-fold below lenvatinib) or the urine (0.13 %), "
                "so most of it leaves the hepatocyte with the bile "
                "(Dubbelman2015). The transporter is not known (ABCC2 and ABCB1 "
                "are the candidates, the hand-written model named none, "
                "TODO.md), so the efflux carries no protein and no activity of "
                "the model changes it. The fit identifies the rate (profile "
                "0.740 to 3.507 1/min) from the M2 of the feces; M2 follows the "
                "bile into the duodenum and is not reabsorbed.",
            ),
            per_volume=True,
        ),
    ),
    Transport(
        "MXEXBI",
        Organ.LIVER,
        "lvn_mx",
        Direction.EFFLUX,
        Membrane.APICAL,
        FirstOrder(
            k=_fit(
                "LI__MXEXBI_k",
                U.per_min,
                "The biliary excretion of the other metabolites per litre of "
                "liver: with their filtration it sets the split between the "
                "feces (63.6 % of the dose) and the urine (24.7 %; "
                "Dubbelman2015). The transporter is not known (TODO.md), so the "
                "efflux carries no protein. The fit identifies the rate "
                "(profile 0.022 to 0.183 1/min) from the feces and the urine of "
                "Dubbelman2015; the metabolites follow the bile into the "
                "duodenum, are not reabsorbed and reach the feces with the "
                "transit of the lumen, which replaces the rate `GU__MXEXC_k` of "
                "the hand-written model.",
            ),
            per_volume=True,
        ),
    ),
]
"""The metabolism of lenvatinib in the liver by CYP3A4 (M2, the N-oxide M3), by
aldehyde oxidase and non-enzymatically, and the biliary excretion of the
metabolites."""

SLOW_POOLS = [
    SlowPool(
        "lvn",
        DEEP_ORGANS,
        k=Value(
            OLD_FIXED["kdeep_lvn"],
            U.per_min,
            notes=(
                "The exchange of lenvatinib between the tissue and its slow "
                "pool per litre of tissue: after the distribution of the first "
                "hours the concentration falls with the terminal half-life of "
                "22 to 35 hr, which the release from the pool limits. Fixed in "
                "the hand-written model outside its fit record: the normalized "
                "residuals of its fit hardly weighed the points after 24 hr, so "
                "the fit lost the terminal phase (t1/2 14 hr), and the value is "
                "a least squares of the log concentrations of the training "
                "curves (TODO.md)."
            ),
        ),
        kp=Value(
            OLD_FIXED["Kpdeep_lvn"],
            U.dimensionless,
            notes=(
                "The concentration of the slow pool of lenvatinib to the "
                "concentration of its tissue at equilibrium: the volume of the "
                "slow distribution phase, which gives Vz/F 320 to 410 l "
                "(Shumaker2014a, Dubbelman2015). Fixed in the hand-written "
                "model outside its fit record (TODO.md)."
            ),
        ),
        source=Part.TISSUE,
    )
]
"""The slow distribution of lenvatinib into a deep pool of the tissues which
drain into the venous blood (the rest compartment of the hand-written
model)."""

#: the parameters of the model which no field of the library holds: the
#: factor of the unbound lenvatinib of the centrifugal filtration, the lag
#: time of the dissolution of the capsule in the fasted state and its factor
#: in the fed state, which the Weibull dissolution reads as a formula over
#: `FED` (`WeibullDissolution` has no fed factor of its own). The time of half
#: dissolution and the shape do not change with food: a high fat meal only
#: delays the onset, the gastric emptying of the library does the rest.
PARAMETERS: list[ModelParameter] = [
    ModelParameter(
        "f_fu_uc_lvn",
        Value(
            FU_LVN_UC / FU_LVN,
            U.dimensionless,
            notes=(
                "The unbound lenvatinib which the centrifugal filtration of "
                "Shumaker2015 and PMDA2015 measures, relative to the unbound "
                f"lenvatinib of the model: {FU_LVN_UC:.1%} free in the healthy "
                f"subjects of Shumaker2015 ({SHUMAKER2015}; the ratio of the "
                "AUC of the unbound and the total lenvatinib, SD 1.2 %) against "
                f"the fraction unbound of the model, {FU_LVN:.1%} (equilibrium "
                "dialysis, Mano2015). The equilibrium dialysis of the same "
                f"patients gives 98.0 to 98.4 % bound ({MANO2019}), and the "
                "free lenvatinib of Shumaker2014a is 2.4 % of the total, so the "
                "difference is the assay and not the subjects: the fraction "
                "unbound of the model, which drives the clearance and the PD, "
                "stays the one of the equilibrium dialysis, and the factor "
                "acts only on the observer of the assay (`Carm_free_uc_lvn`). "
                "The renal impairment study (PMDA2015) is the validation: its "
                "healthy subjects have 7.1 % free by the same assay."
            ),
        ),
        U.dimensionless,
        name="unbound fraction of the centrifugal filtration relative to the fraction unbound lenvatinib",
        domain=NONNEGATIVE,
    ),
    ModelParameter(
        "lag_ref_lvn",
        _fit(
            "lag_ref_lvn",
            U.min,
            "The time after the dose before the capsule dissolves in the fasted "
            f"state: the fasted profiles of Shao2024 ({SHAO2024}) have 0.1 "
            "ng/ml at 0.33 hr, 7 at 0.67 hr and 27 at 1 hr after 4 mg, so the "
            "dissolution starts within the first minutes. The hand-written model "
            "had no lag. The fit bounds the lag above (profile below 40.7 min, "
            "where the onset of the fasted profiles is missed) and not below: a "
            "shorter fasted lag is absorbed by the shape of the Weibull "
            "dissolution, which starts slowly either way.",
        ),
        U.min,
        name="dissolution lag time lenvatinib (fasted) [min]",
        domain=NONNEGATIVE,
    ),
    ModelParameter(
        "f_lag_fed_lvn",
        _fit(
            "f_lag_fed_lvn",
            U.dimensionless,
            "The factor of the lag time in the fed state (`FED` 1): the fed "
            "profiles of Shao2024 have no lenvatinib before 2 hr, which is the "
            "lag of about 1.7 hr of the fit (`lag_ref_lvn * f_lag_fed_lvn`); "
            "the fed gastric emptying of the library (a mean residence of 63.5 "
            "instead of 22.8 min) delays the onset further. A high fat meal "
            "delays tmax from 2.5 to 5.4-6.1 hr (Shao2024) and from 2 to 4 hr "
            "(the LENVIMA label). The fit bounds the factor below (profile "
            "above 2.02) and not above, since it enters the model only as the "
            "product with `lag_ref_lvn`, which is not bounded below.",
        ),
        U.dimensionless,
        name="fed effect on the dissolution lag time lenvatinib",
        domain=NONNEGATIVE,
    ),
]


def _fed(reference: str, factor: str, unit: UnitType, notes: str) -> Formula:
    """Get a parameter of the dissolution with its factor in the fed state.

    `reference * (1 + FED*(factor - 1))`: the value of the fasted state
    (`FED` 0) times the factor of the fed state (`FED` 1), interpolated in
    between. `WeibullDissolution` has no fed factor of its own, so the lag
    time reads the fed state as a formula.
    """
    return Formula(
        f"{reference} * (1 dimensionless + FED * ({factor} - 1 dimensionless))",
        unit,
        notes=notes,
    )


OBSERVERS = [
    Observer(
        "Carm_free_uc_lvn",
        "f_fu_uc_lvn * Carm_free_lvn",
        U.mM,
        name="unbound lenvatinib, centrifugal filtration (arm vein plasma)",
        notes=(
            "The unbound lenvatinib as the centrifugal filtration of the "
            "hepatic and the renal impairment studies measures it "
            "(Shumaker2015, PMDA2015): the unbound concentration of the model "
            "times the factor of the assay (`f_fu_uc_lvn`). The healthy "
            "subjects of both studies have 6.3 and 7.1 % free, the ones of "
            "Shumaker2014a 2.4 % (the same ratio of the AUC of the unbound "
            "and the total lenvatinib), which agrees with the 2.2 % of the "
            "equilibrium dialysis (Mano2015) and with the 97 to 99 % binding "
            "of the label."
        ),
    ),
    Observer(
        "Carm_lvntot",
        "Carm_lvn + Carm_lvn_m2 + Carm_lvn_mx",
        U.mM,
        name="lenvatinib and metabolites (arm vein plasma)",
        notes=(
            "Lenvatinib and its metabolites in plasma, in lenvatinib "
            "equivalents, for the comparison with the total radioactivity of "
            "the plasma after 14C-lenvatinib (Dubbelman2015)."
        ),
    ),
    Observer(
        "Aurine_lvntot",
        "Aurine_lvn + Aurine_lvn_m2 + Aurine_lvn_mx",
        U.mmole,
        name="lenvatinib and metabolites (urine)",
        notes=(
            "Lenvatinib and its metabolites in the urine, in lenvatinib "
            "equivalents: the total radioactivity of the urine, 24.7 % of the "
            "dose (Dubbelman2015)."
        ),
    ),
    Observer(
        "Afeces_lvntot",
        "Afeces_lvn + Afeces_lvn_m2 + Afeces_lvn_mx",
        U.mmole,
        name="lenvatinib and metabolites (feces)",
        notes=(
            "Lenvatinib and its metabolites in the feces, in lenvatinib "
            "equivalents: the unabsorbed lenvatinib and the metabolites of the "
            "bile, 63.6 % of the dose (Dubbelman2015)."
        ),
    ),
]
"""The sums of lenvatinib and its metabolites which the studies measure as the
total radioactivity after 14C-lenvatinib."""


def pd_component() -> PDComponent:
    """Get the model of the serum biomarkers as PD component of the body.

    The model reads the unbound lenvatinib of the venous plasma, which drives
    the inhibition of the receptor kinases and through it the four serum
    biomarkers VEGF, ANG2, FGF19 and FGF23 (`models/model_pd.py`); it changes
    no parameter of the body. One potency for all receptors, the IC50 of
    VEGFR2 in the kinase assay (Matsui2008); the maximum effects and the rate
    constants of the responses of FGF19 and FGF23 are fitted to the changes of
    Finn2021 (fit PD), the response half-lives of VEGF and ANG2 are fixed at
    24 hr (TODO.md).

    Returns:
        The PD component of the biomarkers.
    """
    return PDComponent(
        model=model_pd,
        inputs={"Cve_free_lvn": "Cve_free_lvn"},
        outputs={},
    )


DEFINITION = PBPKDefinition(
    sid="lenvatinib_body",
    substances=[LENVATINIB, M2, MX],
    chemistry=CHEMISTRY,
    slow_pools=SLOW_POOLS,
    variants=Variants(
        organs={
            Organ.SMALL_INTESTINE: SegmentedIntestine(
                ka={
                    "lvn": Value(
                        60 * OLD_FIXED["GU__LVNABS_k"],
                        U.per_hr,
                        notes=(
                            "The absorption of the dissolved lenvatinib from "
                            "the lumen of every segment: the fixed "
                            f"{OLD_FIXED['GU__LVNABS_k']:g} 1/min of the "
                            "hand-written model, not fitted. The absorption is "
                            "fast against the dissolution, which sets the "
                            "maximum (tmax 2 to 3 hr fasted); two first order "
                            "steps in series with similar rates cannot be "
                            "separated by the data."
                        ),
                    )
                },
                fabs={
                    "lvn": Value(
                        OLD_FIXED["GU__F_lvn_abs"],
                        U.dimensionless,
                        notes=(
                            "The fraction of the absorbed flux of lenvatinib "
                            "which enters the body, the rest passes into the "
                            "feces: 1.86 % of a dose of 14C-lenvatinib is "
                            "recovered unchanged in the feces "
                            f"(Dubbelman2015: {DUBBELMAN2015}), an upper bound "
                            "of the unabsorbed fraction. Fixed, as in the "
                            "hand-written model: without intravenous data the "
                            "clearance and the bioavailability cannot be "
                            "separated (TODO.md); the label states an "
                            "absolute bioavailability of about 85 % from the "
                            "mass balance."
                        ),
                    )
                },
            )
        }
    ),
    routes=[
        Route.iv("lvn"),
        Route.oral(
            "lvn",
            WeibullDissolution(
                t50=_fit(
                    "t50_dis_lvn",
                    U.min,
                    "The time of half dissolution of the capsule after the lag "
                    "time, which sets tmax of 2 to 3 hr fasted. It does not "
                    "change with food. The fit identifies it (profile 44.0 to "
                    "201.8 min).",
                ),
                shape=_fit(
                    "shape_dis_lvn",
                    U.dimensionless,
                    "The shape of the Weibull dissolution (1 is a first order "
                    "dissolution): the fit puts it slightly below 1, so the "
                    "dissolution is fastest at the start and slows down, which "
                    "with the short fasted lag gives the steep rise of the "
                    f"fasted profiles of Shao2024 ({SHAO2024}; 0.1 ng/ml at "
                    "0.33 hr, 7 at 0.67 hr and 27 at 1 hr after 4 mg). The "
                    "profile is bounded above (below 1.39) and not below.",
                ),
                lag=_fed(
                    "lag_ref_lvn",
                    "f_lag_fed_lvn",
                    U.min,
                    "The time after the dose before the capsule dissolves, "
                    "fasted (`lag_ref_lvn`) and longer in the fed state by "
                    "`f_lag_fed_lvn`: the fasted profiles of Shao2024 have no "
                    "lenvatinib before 0.33 hr and the fed profiles none "
                    "before 2 hr. The hand-written model had no lag and could "
                    "not describe the delayed onset of the fed state at all "
                    "(TODO.md, food).",
                ),
            ),
        ),
        Route.oral_solution("lvn"),
    ],
    pd=[pd_component()],
    observers=OBSERVERS,
    parameters=PARAMETERS,
    name="Lenvatinib body model",
    notes="""
    # Physiologically based pharmacokinetic (PBPK) model lenvatinib (body model)

    Whole-body physiologically based pharmacokinetic (PBPK) model of
    lenvatinib and its metabolites, built with the PBPK library
    `pkpdsim.pbpk`: the dissolution of the capsule and the absorption of
    lenvatinib in the intestine with the effect of food, its distribution into
    the tissues with a slow deep pool, its metabolism in the liver by CYP3A4
    (M2, the N-oxide M3), by aldehyde oxidase (M5) and non-enzymatically, and
    the excretion of lenvatinib and its metabolites into the bile and the
    urine, with the effects of the inhibitors and inducers of CYP3A4, of
    cirrhosis and of renal impairment. The readouts are the total and the
    unbound plasma concentration of the arm vein and the amounts in urine and
    feces of lenvatinib, M2 and the other metabolites.
    """
    + templates.terms_of_use,
    creators=templates.creators,
)
"""The lenvatinib model."""
