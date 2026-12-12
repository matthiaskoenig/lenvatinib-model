"""The reported pharmacokinetic parameters of the studies against the model.

Every study of the model reports the pharmacokinetic parameters of its arms in
a table (`Tab*` of `data/`), which the experiments of the studies do not use:
they compare the concentration profiles. This experiment simulates the single
oral dose of every reported arm and compares the parameters of the
non-compartmental analysis of the simulation (`lenvatinib_pk.nca_single_dose`)
with the reported ones, one panel per parameter, observed against predicted
with the line of identity and the band of a factor of two.

The arms are the single doses of the tables, with the dose and the body weight
of the experiment of their study, so the protocols stay in one place.

Three studies report the parameters of the unbound lenvatinib next to the ones
of the total (Shumaker2014a, Shumaker2015 and PMDA2015). The curation marks
them: the measurement types `clearance_unbound` and `vd_unbound`, and for the
parameters without an unbound type a comment which starts with "unbound"
(`is_unbound`). The unbound parameters are compared with the unbound
concentration of the model (`Carm_free_lvn`, or `Carm_free_uc_lvn` for the
centrifugal filtration of Shumaker2015 and PMDA2015,
`CENTRIFUGAL_FILTRATION`).

The excretion of unchanged lenvatinib into the urine is compared as the
fraction of the dose (`recovery`, in the window of the table, else over the
whole simulated excretion) and the renal clearance (`clearance_renal`, the
amount in the urine over the area of the plasma concentration, both to the
end of the simulation): Dubbelman2015, Hong2015a, Shumaker2015 and PMDA2015,
the hepatic and the renal impairment included (`URINE_PARAMETERS`).

The accumulation indices of Kitano2022 and Nakamichi2015 (the ratio of the
exposure of the day 15 to the one of the day 1 of daily doses) are the
reported parameters of a multiple dose which one profile gives, and are
compared with the ratios of a simulation of the 15 doses (`ACCUMULATIONS`).

What the analysis of a single profile cannot give is left out and stays open
(TODO.md): the other parameters of the steady state (`cmin`, `cthrough`,
`multiple_dosing_cmax`), the absorption lag of the analyses of
the publications, the parameters in whole blood of Dubbelman2015 (the model
has the plasma) and the subgroups which the model does not distinguish (the
transporter genotypes of Li2020a).
"""

import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import ClassVar, override

import numpy as np
from pkpdsim.pbpk import Sex
from sbmlsim import Q
from sbmlsim.data import Data
from sbmlsim.experiment.sids import to_sid
from sbmlsim.plot.chart import Chart, ChartAxis
from sbmlsim.result import ScanResult
from sbmlsim.simulation import Change, Simulation
from sbmlsim.units import Quantity

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    IQR_PER_SD,
    LenvatinibSimulationExperiment,
    sd_from_range,
    sd_from_se,
)
from pkdb_models.models.lenvatinib.experiments.studies import (
    PMDA2015,
    Backes2021,
    Dubbelman2015,
    Hong2015a,
    Ikeda2016,
    Kitano2022,
    Li2020a,
    Nakamichi2015,
    Shao2024,
    Shumaker2014a,
    Shumaker2015,
    Shumaker2015a,
    Yamada2011,
)
from pkdb_models.models.lenvatinib.lenvatinib_pk import nca_single_dose

#: the analysed profiles: the total and the unbound lenvatinib in plasma
CONCENTRATIONS: Mapping[bool, str] = {False: "Carm_lvn", True: "Carm_free_lvn"}
#: the studies whose unbound lenvatinib is the centrifugal filtration, which
#: measures about three times the unbound lenvatinib of the equilibrium
#: dialysis (`Carm_free_uc_lvn`, `f_fu_uc_lvn` of `models/definition.py`)
CENTRIFUGAL_FILTRATION: frozenset[str] = frozenset({"Shumaker2015", "PMDA2015"})


def observable(study: str, free: bool) -> str:
    """Get the observable of the total or the unbound lenvatinib of a study."""
    if free and study in CENTRIFUGAL_FILTRATION:
        return "Carm_free_uc_lvn"
    return CONCENTRATIONS[free]


#: the measurement types of the unbound parameters -> the parameter whose
#: unbound value they are
UNBOUND_TYPES: Mapping[str, str] = {
    "clearance_unbound": "oral clearance",
    "vd_unbound": "vd",
}

#: the parameters of the excretion of unchanged lenvatinib into the urine,
#: which the amount in the urine of the simulation gives, not the analysis of
#: the plasma profile
URINE_PARAMETERS: frozenset[str] = frozenset({"recovery", "clearance_renal"})


#: the interquartile range of a median in the comment of a row
#: ("interquartile range 484.7-635.8")
QUARTILES = re.compile(r"interquartile range (-?[\d.]+)\s*-\s*(-?[\d.]+)")


def is_unbound(row: Mapping[str, object]) -> bool:
    """Whether a row of a table is a parameter of the unbound lenvatinib.

    The unbound measurement types (`UNBOUND_TYPES`), else a comment which
    starts with "unbound" (`cmax`, `auc_end` and the others have no unbound
    type in the vocabulary of PK-DB).
    """
    if str(row.get("measurement_type")) in UNBOUND_TYPES:
        return True
    comment = row.get("comments")
    return isinstance(comment, str) and comment.lower().startswith("unbound")


#: the end of the simulated profile [hr]: long against the terminal half-life
#: of 22 to 35 hr, so that the extrapolated part of `auc_inf` stays small
END = 336.0

#: the reported parameters of the tables -> the parameter of the analysis
#: (`pkpdutils.NCAResult`, the title of a parameter of `URINE_PARAMETERS`)
#: and the unit the comparison uses
PARAMETERS: Mapping[str, tuple[str, str]] = {
    "cmax": ("cmax", "ng/ml"),
    "tmax": ("tmax", "hr"),
    "auc_end": ("auc_last", "ng*hr/ml"),
    "auc_inf": ("auc_inf_obs", "ng*hr/ml"),
    "thalf": ("thalf", "hr"),
    "oral clearance": ("cl_f", "l/hr"),
    "clearance": ("cl_f", "l/hr"),
    "vd": ("vz_f", "l"),
    "recovery": ("unchanged in urine", "percent"),
    "clearance_renal": ("renal clearance", "l/hr"),
}

#: the colors of the studies, none purple, pink or navy: the colors of the
#: scan of the dose
COLORS: Mapping[str, str] = {
    "Backes2021": "tab:blue",
    "Dubbelman2015": "tab:orange",
    "Hong2015a": "tab:green",
    "Ikeda2016": "tab:red",
    "Kitano2022": "#e6ab02",
    "Li2020a": "tab:brown",
    "Nakamichi2015": "#1b9e77",
    "PMDA2015": "#8c6d31",
    "Shao2024": "tab:olive",
    "Shumaker2014a": "tab:cyan",
    "Shumaker2015": "tab:gray",
    "Shumaker2015a": "#a6761d",
    "Yamada2011": "black",
}


@dataclass(frozen=True)
class Arm:
    """A reported arm of a study: its protocol and the rows of its parameters.

    Attributes:
        sid: the key of the simulation of the arm.
        study: the study of the arm, the folder of its data.
        sources: the tables of the reported parameters, e.g. `("Tab3",)`.
        dose: the single oral dose [mg].
        bodyweight: the body weight of the subjects [kg].
        rows: the values which select the rows of the arm in the table, by
            column (`group`, `individual`, `intervention`).
        sex: the build the arm runs on, the sex of the majority of its
            subjects.
        fed: the fed state of the library.
        cyp3a4: the activity of hepatic CYP3A4 with a perpetrator
            (`cyp3a4_interaction` of the base experiment).
        cirrhosis: the severity of the cirrhosis (`cirrhosis_map`).
        solution: the oral solution instead of the capsule.
        renal: the renal function (`f_renal_function`), 1 for normal.
        height: the height of the subjects [cm], `None` for the one of the
            build.
    """

    sid: str
    study: str
    sources: tuple[str, ...]
    dose: float
    bodyweight: float
    rows: Mapping[str, str] = field(default_factory=dict)
    sex: Sex = Sex.MALE
    fed: bool = False
    cyp3a4: float = 1.0
    cirrhosis: float = 0.0
    solution: bool = False
    renal: float = 1.0
    height: float | None = None


_INTERACTION = LenvatinibSimulationExperiment.cyp3a4_interaction

#: the build of the genotypes of Li2020a: its CT+TT group is mostly women
#: (`simulation_sexes` of the experiment of the study)
_LI_SEX: Mapping[str, Sex] = {"CC": Sex.MALE, "CT+TT": Sex.FEMALE}

ARMS: Sequence[Arm] = (
    # Backes2021: lenvatinib with paclitaxel 80 mg/m2 on day 1, the women of
    # the female build; paclitaxel does not change the exposure of lenvatinib
    *(
        Arm(
            sid=to_sid(f"Backes2021_{dose:g}"),
            study="Backes2021",
            sources=("TabS1",),
            dose=dose,
            bodyweight=Backes2021.bodyweight,
            rows={"intervention": f"LVN{dose:g},PTX80_D1"},
            sex=Sex.FEMALE,
        )
        for dose in (Backes2021.doses[group] for group in ("LVN_8_D1", "LVN_12_D1"))
    ),
    *(
        Arm(
            sid=to_sid(f"Backes2021_{dose:g}"),
            study="Backes2021",
            sources=("TabS1",),
            dose=dose,
            bodyweight=Backes2021.bodyweight,
            rows={"intervention": f"LVN{dose:g},PTX80_D1"},
            sex=Sex.FEMALE,
        )
        for dose in (Backes2021.doses[group] for group in ("LVN_16_D1", "LVN_20_D1"))
    ),
    # Dubbelman2015: the oral solution of 24 mg [14C]-lenvatinib
    Arm(
        sid=to_sid("Dubbelman2015"),
        study="Dubbelman2015",
        sources=("Tab1", "Tab2"),
        dose=Dubbelman2015.dose,
        bodyweight=Dubbelman2015.bodyweight,
        height=Dubbelman2015.bodyheight,
        rows={"intervention": "LVN24_TRA"},
        solution=True,
    ),
    # Hong2015a: the first dose of the schedules of the phase I study; the
    # doses 3.2 and 5 mg are reported in Tab3 alone, the experiment of the
    # study draws the profiles of 8, 10 and 12 mg
    *(
        Arm(
            sid=to_sid(f"Hong2015a_{label}"),
            study="Hong2015a",
            sources=("Tab3",),
            dose=dose,
            bodyweight=Hong2015a.bodyweight,
            rows={"intervention": f"LVN{label}"},
        )
        for label, dose in (("3.2", 3.2), ("5", 5.0), ("8", 8.0), ("12", 12.0))
    ),
    Arm(
        sid=to_sid("Hong2015a_10"),
        study="Hong2015a",
        sources=("Tab3",),
        dose=Hong2015a.doses["LVN10_melanoma_single"],
        bodyweight=Hong2015a.bodyweight,
        rows={"intervention": "LVN10"},
    ),
    # Ikeda2016: the first dose of the HCC patients of Child-Pugh class A and B
    # and of the patients with solid tumors
    *(
        Arm(
            sid=to_sid(f"Ikeda2016_{population}_{dose:g}"),
            study="Ikeda2016",
            sources=("Tab3",),
            dose=dose,
            bodyweight=Ikeda2016.bodyweight,
            rows={"group": population, "intervention": f"LVN{dose:g}"},
            cirrhosis=Ikeda2016.hepatic_impairment[population],
        )
        for population, dose in (
            ("CPA", 12.0),
            ("CPA", 16.0),
            ("CPB", 8.0),
            ("CPB", 12.0),
            ("TUMOR", 12.0),
            ("TUMOR", 25.0),
        )
    ),
    # Kitano2022: the first dose of 20 mg with pembrolizumab 200 mg
    Arm(
        sid=to_sid("Kitano2022"),
        study="Kitano2022",
        sources=("TabS5",),
        dose=Kitano2022.doses["LVN20_D1"],
        bodyweight=Kitano2022.bodyweight,
        rows={"intervention": "LVN20,PZB200"},
    ),
    # Li2020a: the ABCB1 1236 C/T genotypes, whose CT+TT group is mostly women
    # (the model has no transporter genotype: the groups differ by the build
    # and the body weight alone)
    *(
        Arm(
            sid=to_sid(f"Li2020a_{genotype}"),
            study="Li2020a",
            sources=("Tab3",),
            dose=Li2020a.dose[genotype],
            bodyweight=Li2020a.bodyweight[genotype],
            height=Li2020a.bodyheight[genotype],
            rows={"group": genotype},
            sex=_LI_SEX[genotype],
        )
        for genotype in ("CC", "CT+TT")
    ),
    # Li2020a: the fasted and the fed arms of the genotypes (Tab4)
    *(
        Arm(
            sid=to_sid(f"Li2020a_{state}_{genotype}"),
            study="Li2020a",
            sources=("Tab4",),
            dose=Li2020a.dose[genotype],
            bodyweight=Li2020a.bodyweight[genotype],
            height=Li2020a.bodyheight[genotype],
            rows={"group": f"{state}_{genotype}"},
            sex=_LI_SEX[genotype],
            fed=state == "fed",
        )
        for state in ("fasted", "fed")
        for genotype in ("CC", "CT+TT")
    ),
    # Nakamichi2015: the first dose of the Japanese patients, mostly women
    *(
        Arm(
            sid=to_sid(f"Nakamichi2015_{dose:g}"),
            study="Nakamichi2015",
            sources=("Tab3",),
            dose=dose,
            bodyweight=Nakamichi2015.bodyweights[f"LVN_{dose:g}_D1"],
            rows={"group": f"LVN_{dose:g}_D1"},
            sex=Sex.FEMALE,
        )
        for dose in (20.0, 24.0)
    ),
    # PMDA2015: the thorough QT study, 32 mg in healthy adults
    Arm(
        sid=to_sid("PMDA2015_qt"),
        study="PMDA2015",
        sources=("Tab14-3",),
        dose=float(PMDA2015.qt_dose),
        bodyweight=PMDA2015.qt_bodyweight,
        height=PMDA2015.qt_height,
        rows={"group": PMDA2015.qt},
    ),
    # PMDA2015: the renal impairment study, 24 mg in every group; its severe
    # group is mostly women
    *(
        Arm(
            sid=to_sid(f"PMDA2015_{group}"),
            study="PMDA2015",
            sources=("Tab13-3", "Tab13-5", "Tab13-8"),
            dose=float(PMDA2015.dose),
            bodyweight=PMDA2015.bodyweights[group],
            height=PMDA2015.heights[group],
            rows={"group": group},
            sex=PMDA2015.sex_of(group),
            renal=float(
                PMDA2015.renal_function(
                    PMDA2015.creatinine_clearances[group],
                    bw=PMDA2015.bodyweights[group],
                    height=PMDA2015.heights[group],
                    simulation=group,
                ).magnitude
            ),
        )
        for group in PMDA2015.groups
    ),
    # Shao2024: the bioequivalence study of 4 mg fasted and fed; the model has
    # one formulation, so the reference and the test formulation of a state are
    # compared with the same simulation
    *(
        Arm(
            sid=to_sid(f"Shao2024_{state}_{formulation}"),
            study="Shao2024",
            sources=("Tab1",),
            dose=4.0,
            bodyweight=Shao2024.bodyweight[state],
            rows={"group": state, "intervention": formulation},
            fed=state == "fed",
        )
        for state in ("fasted", "fed")
        for formulation in ("REF", "TEST")
    ),
    # Shumaker2014a: 24 mg alone, with a single dose of rifampicin (no
    # induction of CYP3A4) and after 14 days of rifampicin (induction)
    *(
        Arm(
            sid=to_sid(f"Shumaker2014a_{group}"),
            study="Shumaker2014a",
            sources=("Tab2",),
            dose=Shumaker2014a.dose[group],
            bodyweight=Shumaker2014a.bodyweight,
            rows={"group": group},
            cyp3a4=activity,
        )
        for group, activity in (
            ("alone", _INTERACTION["none"]),
            ("single", _INTERACTION["rifampicin single"]),
            ("multi", _INTERACTION["rifampicin multiple"]),
        )
    ),
    # Shumaker2015: the hepatic impairment study, 10 mg and 5 mg in the severe
    # group
    *(
        Arm(
            sid=to_sid(f"Shumaker2015_{group}"),
            study="Shumaker2015",
            sources=("Tab2", "Tab3"),
            dose=Shumaker2015.dose[group],
            bodyweight=Shumaker2015.bodyweights[group],
            rows={"group": group},
            cirrhosis=Shumaker2015.hepatic_impairment[group],
        )
        for group in ("normal", "mild", "moderate", "severe")
    ),
    # Shumaker2015a: 5 mg with placebo and with ketoconazole 400 mg
    *(
        Arm(
            sid=to_sid(f"Shumaker2015a_{group}"),
            study="Shumaker2015a",
            sources=("Tab1",),
            dose=Shumaker2015a.dose[group],
            bodyweight=Shumaker2015a.bodyweight,
            rows={"intervention": intervention},
            cyp3a4=Shumaker2015a.cyp3a4_activities[group],
        )
        for group, intervention in (
            ("LVN5", "LVN5"),
            ("KTZ400_LVN5", "KTZ400,LVN5"),
        )
    ),
    # Yamada2011: the first dose of the dose escalation, mostly women
    *(
        Arm(
            sid=to_sid(f"Yamada2011_{group}"),
            study="Yamada2011",
            sources=("Tab3",),
            dose=Yamada2011.doses[group],
            bodyweight=Yamada2011.bodyweight,
            rows={"intervention": group},
            sex=Sex.FEMALE,
        )
        for group in Yamada2011.groups
    ),
)
"""The reported arms of the studies, a single oral dose each."""

#: the arms of the accumulation indices, whose tables report the ratio of the
#: day 15 to the day 1 of daily doses: Kitano2022, 20 mg with pembrolizumab
#: 200 mg, and Nakamichi2015, 20 and 24 mg (women)
ACCUMULATIONS: Sequence[Arm] = (
    Arm(
        sid=to_sid("Kitano2022_D15"),
        study="Kitano2022",
        sources=("TabS5",),
        dose=Kitano2022.doses["LVN20M_D15"],
        bodyweight=Kitano2022.bodyweight,
        rows={"intervention": "LVN20M,PZB200"},
    ),
    *(
        Arm(
            sid=to_sid(f"Nakamichi2015_{dose:g}_D15"),
            study="Nakamichi2015",
            sources=("Tab3",),
            dose=dose,
            bodyweight=Nakamichi2015.bodyweights[f"LVN_{dose:g}_D15"],
            rows={"group": f"LVN_{dose:g}_D15"},
            sex=Sex.FEMALE,
        )
        for dose in (20.0, 24.0)
    ),
)

#: the days of the treatment of `ACCUMULATIONS` and the interval of its doses
ACCUMULATION_DAYS = 15
INTERVAL = 24.0

#: the reported accumulation indices -> the parameter of the interval whose
#: ratio they are
INDICES: Mapping[str, str] = {
    "auc_end (ratio)": "auc",
    "cmax (ratio)": "cmax",
}

#: the title and the unit of the panel of every reported parameter; the
#: indices are a ratio and have no unit
TITLES: Mapping[str, tuple[str, str]] = {
    **PARAMETERS,
    "auc_end (ratio)": ("accumulation index of the area (day 15 / day 1)", ""),
    "cmax (ratio)": ("accumulation index of cmax (day 15 / day 1)", ""),
}

#: the fonts of the charts, the defaults of matplotlib
FONTS: Mapping[str, float | str] = {
    "plot_title": 12,
    "title_weight": "normal",
    "label": 10,
    "tick": 10,
    "legend": 9,
}


@dataclass(frozen=True)
class Reported:
    """A reported parameter of an arm.

    Attributes:
        parameter: the reported parameter, a key of `PARAMETERS`.
        until: the window of an area, e.g. `24 hr`, `None` for the parameters
            of the whole profile.
        value: the reported value.
        unit: the unit of the value.
        free: the parameter of the unbound lenvatinib.
        low: the lower end of the error bar of the value in its unit, `NaN`
            for none (see `spread`).
        high: the upper end of the error bar, likewise.
        count: the number of subjects of the value, `NaN` where the table
            has none.
    """

    parameter: str
    until: str | None
    value: float
    unit: str
    free: bool
    low: float = np.nan
    high: float = np.nan
    count: float = np.nan


def spread(row: Mapping[str, object]) -> tuple[float, float]:
    """Get the error bar of the central value of a row of a table: its SD.

    Every error bar is the SD of the subjects: of the arithmetic mean the
    reported SD, else the standard error times the root of the number of
    subjects (`sd_from_se`); of the geometric mean the geometric SD (a
    factor, or the coefficient of variation `gcv` it is computed from); of
    the median the SD estimated from its range (`sd_from_range`), else from
    its interquartile range from the comment of the row (`QUARTILES`, the
    interquartile range of a normal distribution is 1.349 SDs).

    Args:
        row: a row of a table of the reported parameters.

    Returns:
        The lower and the upper end of the error bar, `NaN` for a statistic
        without its spread.
    """

    def number(column: str) -> float:
        value = row.get(column, np.nan)
        try:
            return float(value)  # ty: ignore[invalid-argument-type]
        except TypeError, ValueError:
            return np.nan

    mean, gmean, median = number("mean"), number("gmean"), number("median")
    count = number("count")
    if np.isfinite(mean):
        sd = number("sd")
        if not np.isfinite(sd):
            sd = float(sd_from_se(number("se"), count))
        if not np.isfinite(sd):
            sd = float(sd_from_range(number("min"), number("max"), count))
        return mean - sd, mean + sd
    if np.isfinite(gmean):
        gsd = number("gsd")
        if not np.isfinite(gsd) and np.isfinite(gcv := number("gcv")):
            gsd = float(np.exp(np.sqrt(np.log(gcv**2 + 1))))
        return gmean / gsd, gmean * gsd
    if np.isfinite(median):
        sd = float(sd_from_range(number("min"), number("max"), count))
        # a median with its interquartile range, which the curation writes
        # into the comment (Li2020a)
        comment = row.get("comments")
        if (
            not np.isfinite(sd)
            and isinstance(comment, str)
            and (match := QUARTILES.search(comment))
        ):
            sd = (float(match.group(2)) - float(match.group(1))) / IQR_PER_SD
        return median - sd, median + sd
    return np.nan, np.nan


@dataclass(frozen=True)
class Point:
    """A reported parameter against the prediction of the model.

    Attributes:
        study: the study of the arm.
        arm: the key of the simulation of the arm.
        parameter: the reported parameter, a key of `PARAMETERS`.
        free: the parameter of the unbound lenvatinib.
        observed: the reported value, in the unit of the comparison.
        predicted: the value of the analysis of the simulation, in the same
            unit.
    """

    study: str
    arm: str
    parameter: str
    free: bool
    observed: float
    predicted: float


def _finite(time: np.ndarray, concentration: np.ndarray) -> bool:
    """Whether a simulated profile was integrated to its end.

    The run over the draws of the fitted parameters
    (`run_simulation pkdb_models.models.lenvatinib --uncertainty`) has draws
    which the integrator cannot follow, whose profile is `NaN` from the point
    it failed at; such a profile has no parameters and is left out.

    Args:
        time: the time of the profile.
        concentration: the concentration of the profile.

    Returns:
        Whether every value of both is a number.
    """
    return bool(np.isfinite(time).all() and np.isfinite(concentration).all())


def in_unit(value: Quantity, unit: str, Mr: Quantity) -> float:
    """Get a value in a unit, with the molecular weight where the dimension differs.

    The concentrations and the areas of the model are molar and those of the
    publications are a mass per volume or the other way around, so a value
    whose dimension is not that of the unit is multiplied or divided by the
    molecular weight of lenvatinib.

    Args:
        value: the value, of the registry of the experiment.
        unit: the unit of the comparison.
        Mr: the molecular weight of lenvatinib.

    Returns:
        The magnitude of the value in the unit.

    Raises:
        DimensionalityError: for a value which the molecular weight does not
            bring to the unit either.
    """
    for candidate in (value, value * Mr, value / Mr):
        if candidate.is_compatible_with(unit):
            return float(candidate.to(unit).magnitude)
    return float(value.to(unit).magnitude)


def arm_simulation(experiment: LenvatinibSimulationExperiment, arm: Arm) -> Simulation:
    """Get the simulation of the single dose of an arm.

    Args:
        experiment: the experiment which simulates the arm, its default
            changes and its map of the fed state.
        arm: the arm of a study.

    Returns:
        The simulation of the arm until `END`.
    """
    dose = "SOLDOSE_lvn" if arm.solution else "PODOSE_lvn"
    return Simulation(
        time_unit="hr",
        end=END,
        preinit_changes={
            **experiment.default_changes(),
            "BW": Q(arm.bodyweight, "kg"),
            "FED": Q(
                experiment.fasting_map["fed" if arm.fed else "fasted"],
                "dimensionless",
            ),
            "LI__f_cyp3a4": Q(arm.cyp3a4, "dimensionless"),
            "CP_severity": Q(arm.cirrhosis, "dimensionless"),
            dose: Q(arm.dose, "mg"),
            **(
                {"f_renal_function": Q(arm.renal, "dimensionless")}
                if arm.renal != 1.0
                else {}
            ),
            **({"HEIGHT": Q(arm.height, "cm")} if arm.height else {}),
        },
    )


class PKParametersExperiment(LenvatinibSimulationExperiment):
    """The reported pharmacokinetic parameters of the studies against the model."""

    simulation_sexes: ClassVar[Mapping[str, Sex]] = {
        arm.sid: arm.sex for arm in (*ARMS, *ACCUMULATIONS) if arm.sex == Sex.FEMALE
    }

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations: dict[str, Simulation] = {
            arm.sid: arm_simulation(self, arm) for arm in ARMS
        }
        # the 15 daily doses of the accumulation indices of Kitano2022, whose
        # first and last interval the ratios compare
        times = [INTERVAL * day for day in range(ACCUMULATION_DAYS)]
        for arm in ACCUMULATIONS:
            dose = Q(arm.dose, "mg")
            simulations[arm.sid] = Simulation(
                time_unit="hr",
                end=INTERVAL * ACCUMULATION_DAYS,
                preinit_changes={
                    **self.default_changes(),
                    "BW": Q(arm.bodyweight, "kg"),
                },
                changes=[
                    Change(times[:1], {"PODOSE_lvn": dose}),
                    self.add_doses(times[1:], {"PODOSE_lvn": dose}),
                ],
            )
        return simulations

    @override
    def data(self) -> dict[str, Data]:
        self.add_selections_data(
            selections=[
                "time",
                *CONCENTRATIONS.values(),
                "Carm_free_uc_lvn",
                "Aurine_lvn",
            ]
        )
        return {}

    def reported(
        self, arm: Arm, parameters: Mapping[str, object] = PARAMETERS
    ) -> list[Reported]:
        """Get the reported parameters of an arm, the total and the unbound ones.

        The rows of the tables of the arm are selected by `Arm.rows`, by the
        plasma and, for the excretion (`URINE_PARAMETERS`), by the urine; a
        row of the unbound lenvatinib is marked by the curation (`is_unbound`).

        Args:
            arm: the arm of a study.
            parameters: the measurement types which are read, by their name in
                the tables.

        Returns:
            The reported parameters of the arm.

        Raises:
            ValueError: if a parameter of an arm has more than one row of the
                total or of the unbound lenvatinib in a table.
        """
        reported: list[Reported] = []
        for source in arm.sources:
            df = self.load_dataframe(source, study=arm.study)
            df = df[
                (df["substance"] == "lenvatinib")
                & df["tissue"].isin(["plasma", "urine"])
            ]
            for column, value in arm.rows.items():
                df = df[df[column].astype(str) == value]
            seen: set[tuple[str, str | None, bool]] = set()
            for _, row in df.iterrows():
                values = row.to_dict()
                free = is_unbound(values)
                measurement = str(row["measurement_type"])
                parameter = UNBOUND_TYPES.get(measurement, measurement)
                if parameter not in parameters:
                    continue
                # the parameters of the plasma profile are the ones of the
                # plasma; the renal clearance is the plasma or the urine
                # (its tables differ), the recovery the urine
                if parameter not in URINE_PARAMETERS and row["tissue"] != "plasma":
                    continue
                if parameter == "recovery" and row["tissue"] != "urine":
                    continue
                # the central value of the publication: the arithmetic or the
                # geometric mean, the median where the table has no mean
                value = next(
                    (
                        float(row[column])
                        for column in ("mean", "gmean", "median")
                        if np.isfinite(row[column])
                    ),
                    None,
                )
                if value is None:
                    continue
                until: str | None = None
                if parameter in ("auc_end", "recovery") and np.isfinite(row["time"]):
                    until = f"{row['time']:g} {row['time_unit']}"
                elif parameter == "auc_end":
                    # the area over the whole profile of the publication,
                    # whose end the table does not print
                    continue
                key = (parameter, until, free)
                if key in seen:
                    raise ValueError(
                        f"'{parameter}' ({'unbound' if free else 'total'}) of "
                        f"'{arm.sid}' has several rows in '{arm.study}' '{source}'."
                    )
                seen.add(key)
                reported.append(
                    Reported(
                        parameter,
                        until,
                        value,
                        str(row["unit"]),
                        free,
                        *spread(values),
                        count=float(row["count"]),
                    )
                )
        return reported

    def _points(self) -> list[Point]:
        """Get the reported parameters of every arm with the prediction."""
        points: list[Point] = []
        for arm in ARMS:
            points.extend(
                point
                for point, _ in self.arm_points(arm, self.results[f"task_{arm.sid}"])
            )
        return points

    def arm_points(
        self, arm: Arm, result: ScanResult
    ) -> list[tuple[Point, tuple[float, float]]]:
        """Get the reported parameters of an arm with the prediction of its simulation.

        Args:
            arm: the arm of a study.
            result: the result of the simulation of the arm (`simulations`),
                of this experiment or of another which simulates it.

        Returns:
            The points of the arm, each with the error bar of the reported
            value (its spread, see `spread`) in the unit of the comparison.
        """
        points: list[tuple[Point, tuple[float, float]]] = []
        # every quantity of the comparison is in the registry of the
        # experiment: the molecular weight, the reported values and the
        # parameters of the analysis, which come in the registry of pkpdutils
        ureg = self.ureg
        Mr = self._quantity(self.Mr["lvn"])
        units = result.units
        time = np.asarray(result["time"]).ravel()
        dose = (ureg.Quantity(arm.dose, "mg") / Mr).to("mmole")
        for item in self.reported(arm):
            name, target = PARAMETERS[item.parameter]
            if item.parameter in URINE_PARAMETERS:
                predicted = self._excretion(result, item, dose)
            else:
                selection = observable(arm.study, item.free)
                concentration = np.asarray(result[selection]).ravel()
                if not _finite(time, concentration):
                    continue
                nca = nca_single_dose(
                    time=time,
                    concentration=concentration,
                    dose=dose,
                    time_unit=str(units["time"]),
                    unit=str(units[selection]),
                    until=ureg.Quantity(item.until) if item.until else None,
                )
                predicted = self._quantity(nca.to_quantities()[name])
                if not np.isfinite(predicted.magnitude):
                    continue
            if predicted is None:
                continue
            observed = in_unit(ureg.Quantity(item.value, item.unit), target, Mr)
            # the spread in the unit of the comparison, by the factor of its
            # conversion
            factor = observed / item.value if item.value else np.nan
            points.append(
                (
                    Point(
                        study=arm.study,
                        arm=arm.sid,
                        parameter=item.parameter,
                        free=item.free,
                        observed=observed,
                        predicted=in_unit(predicted, target, Mr),
                    ),
                    (item.low * factor, item.high * factor),
                )
            )
        return points

    def _excretion(
        self, result: ScanResult, item: Reported, dose: Quantity
    ) -> Quantity | None:
        """Get the excretion of unchanged lenvatinib into the urine of a result.

        The recovery is the amount in the urine at the end of the window of
        the table, or at the end of the simulation for a table without one
        (the whole excretion), relative to the dose; the renal clearance is
        the amount in the urine over the area of the plasma concentration,
        both at the end of the simulation, which the window of a table hardly
        changes (the ratio of the two is the clearance of every window).

        Args:
            result: the simulation of the arm.
            item: the reported recovery or renal clearance.
            dose: the dose [mmole].

        Returns:
            The predicted parameter, `None` for a profile which the integrator
            did not follow to its end.
        """
        ureg = self.ureg
        units = result.units
        time = np.asarray(result["time"]).ravel()
        amount = np.asarray(result["Aurine_lvn"]).ravel()
        concentration = np.asarray(result["Carm_lvn"]).ravel()
        if not (_finite(time, amount) and _finite(time, concentration)):
            return None
        t = ureg.Quantity(time, str(units["time"]))
        a = ureg.Quantity(amount, str(units["Aurine_lvn"]))
        if item.parameter == "recovery":
            end = t[-1] if item.until is None else ureg.Quantity(item.until)
            excreted = ureg.Quantity(
                float(np.interp(end.to(t.units).magnitude, t.magnitude, a.magnitude)),
                a.units,
            )
            return self._quantity((excreted / dose).to("percent"))
        c = ureg.Quantity(concentration, str(units["Carm_lvn"]))
        area = ureg.Quantity(
            float(np.trapezoid(c.magnitude, t.magnitude)), c.units * t.units
        )
        return self._quantity((a[-1] / area).to("l/hr"))

    def _accumulation(self) -> list[Point]:
        """Get the accumulation indices of the arms with the prediction.

        The index of a parameter is its value in the last interval of the
        treatment divided by the one in the first, in the simulation of the
        15 daily doses; the exposure is the area of the interval and the
        maximum is its maximum, so the ratios need no analysis.

        Returns:
            The reported indices with the prediction of the model.
        """
        points: list[Point] = []
        for arm in ACCUMULATIONS:
            result = self.results[f"task_{arm.sid}"]
            # the time of a result is in the time unit of the model, the
            # intervals are in hours
            time = (
                self.ureg.Quantity(
                    np.asarray(result["time"]).ravel(), str(result.units["time"])
                )
                .to("hr")
                .magnitude
            )
            concentration = np.asarray(result[CONCENTRATIONS[False]]).ravel()
            if not _finite(time, concentration):
                continue
            last = INTERVAL * (ACCUMULATION_DAYS - 1)
            intervals = {
                "first": (time >= 0.0) & (time <= INTERVAL),
                "last": (time >= last) & (time <= last + INTERVAL),
            }
            values: dict[str, dict[str, float]] = {}
            for name, mask in intervals.items():
                values[name] = {
                    "auc": float(np.trapezoid(concentration[mask], time[mask])),
                    "cmax": float(np.max(concentration[mask])),
                }
            for item in self.reported(arm, parameters=INDICES):
                parameter = INDICES[item.parameter]
                points.append(
                    Point(
                        study=arm.study,
                        arm=arm.sid,
                        parameter=item.parameter,
                        free=False,
                        observed=item.value,
                        predicted=values["last"][parameter]
                        / values["first"][parameter],
                    )
                )
        return points

    def _quantity(self, value: Quantity) -> Quantity:
        """Get a quantity of another registry in the registry of the experiment.

        Args:
            value: the quantity, e.g. of the registry of pkpdutils.

        Returns:
            The same quantity in `self.ureg`.
        """
        return self.ureg.Quantity(value.magnitude, f"{value.units:~}")

    @override
    def charts(self) -> dict[str, Chart]:
        """Draw the reported parameters against the prediction, one panel each.

        Every panel is one parameter on logarithmic axes with the line of
        identity and the band of a factor of two, the arms of a study in its
        color; a filled circle is the total lenvatinib and an open square the
        unbound one.
        """
        points = self._points() + self._accumulation()
        parameters = [p for p in (*PARAMETERS, *INDICES) if p != "clearance"]
        shown = [p for p in parameters if any(q.parameter == p for q in points)]
        if not shown:
            # a draw of the uncertainty run which the integrator could not
            # follow in any arm, see `_finite`
            return {}
        rows = (len(shown) + 1) // 2
        chart = Chart(
            1080,
            300 * rows,
            rows=rows,
            columns=2,
            fonts=FONTS,
            legend_position="bottom",
            legend_columns=5,
            legend_title="study",
        )
        for index, parameter in enumerate(shown):
            # the clearance of a table is `clearance` or `oral clearance`,
            # one panel of the oral clearance of the model
            same = {parameter}
            if parameter == "oral clearance":
                same.add("clearance")
            name, unit = TITLES[parameter]

            def label(text: str, unit: str = unit) -> str:
                """Get the label of an axis, with the unit of the parameter."""
                return f"{text} [{unit}]" if unit else text

            group = [q for q in points if q.parameter in same]
            values = [q.observed for q in group] + [q.predicted for q in group]
            low = min(v for v in values if v > 0) / 3
            high = max(values) * 3
            plot = chart.plot(
                index // 2,
                index % 2,
                title=f"{name} [{unit}]" if unit else name,
                x=ChartAxis(label=label("observed"), scale="log", min=low, max=high),
                y=ChartAxis(label=label("predicted"), scale="log", min=low, max=high),
                legend=True,
            )
            line = np.array([low, high])
            plot.area(line, line / 2, line * 2, color="black", fill_opacity=0.1)
            plot.curve(line, line, color="black", width=1.5)
            if index == 0:
                # the legend of the figure, which the renderer collects below
                # the grid: the entries are declared once, in the first panel,
                # and the curves of the points carry no label
                for study, color in COLORS.items():
                    plot.curve(
                        [],
                        [],
                        line="none",
                        marker="circle",
                        size=5,
                        color=color,
                        label=study,
                    )
                plot.curve(
                    [],
                    [],
                    line="none",
                    marker="square",
                    size=5,
                    color="black",
                    marker_fill="white",
                    marker_edge="black",
                    label="unbound lenvatinib",
                )
            for study, color in COLORS.items():
                for free, marker in ((False, "circle"), (True, "square")):
                    arms = [q for q in group if q.study == study and q.free == free]
                    if not arms:
                        continue
                    plot.curve(
                        [q.observed for q in arms],
                        [q.predicted for q in arms],
                        line="none",
                        marker=marker,
                        size=5,
                        color=color,
                        marker_fill="white" if free else color,
                        marker_edge=color,
                    )
        return {"pk_parameters": chart}


if __name__ == "__main__":
    MODEL.run_experiments(
        PKParametersExperiment, output_dir=PKParametersExperiment.__name__
    )
