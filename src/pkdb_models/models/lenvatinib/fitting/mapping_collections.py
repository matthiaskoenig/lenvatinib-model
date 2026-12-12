"""Parameter fit problems for lenvatinib.

The data of a fit is selected from the fit mappings of the studies in three
steps, see `sbmlsim.fit.helpers`: the filters on the metadata of the mappings
select the training data of the fit and exclude the rest, the outliers are
named once for all mappings and are the training data which is not usable, and
the validation data is the part of the training data a fit is evaluated on but
not fitted to. The metadata of a mapping describes its curve, what a fit does
with the curve is decided here.

The training data are the healthy subjects without an interacting drug
(Shao2024, Shumaker2014a, Shumaker2015, Shumaker2015a) and the mass balance
study of cancer patients (Dubbelman2015, `PATIENT_TRAINING`), the only data of
the excretion, of M2 and of the total radioactivity. The validation data has
five parts, each a different question: the interactions
(`INTERACTION_VALIDATION`, the arms with a coadministered drug whose
interaction the model describes with factors of CYP3A4 which are not fitted),
the doses (`DOSE_VALIDATION`, the dose levels of the escalation and the
accumulation under repeated doses, which the single doses of the training
predict), the populations (`POPULATION_VALIDATION`, the patients of the other
studies and healthy Chinese subjects, with assumed body weights and partly
with comedications without a known interaction) and the limitations
(`LIMITATION_VALIDATION`, data of a population or a process the model does not
describe) and the renal impairment (`RENAL_VALIDATION`, the groups of
PMDA2015, the evidence of the context of use `renal`). The summaries of data which
is fitted one by one are excluded (`AGGREGATE_MAPPINGS`). The serum biomarkers are the data of the PD fit
alone (`filter_pk`, `f_collections_pd`): the changes of Finn2021 are its
training data, the serum concentrations of Kitano2022 and the plasma VEGF of
Nakamichi2015 its validation (`PD_VALIDATION`).
"""

from pkpdsim.fit import mapping_metadata
from pkpdsim.metadata import Coadministration, Health, PKPDData
from sbmlsim.console import console
from sbmlsim.experiment import SimulationExperiment
from sbmlsim.fit import FitMapping, FitMappingCollection, MappingKind
from sbmlsim.fit.filters import NamedMappings, named, observable_id
from sbmlsim.fit.helpers import FitMappings, MappingFilter

from pkdb_models.models.lenvatinib import DATA_PATHS, LENVATINIB_PATH
from pkdb_models.models.lenvatinib.experiments.studies import (
    PMDA2015,
    Backes2021,
    Dubbelman2015,
    Finn2021,
    Hong2015a,
    Ikeda2016,
    Kitano2022,
    Li2020a,
    Nakamichi2015,
    Robinson2016,
    Shao2024,
    Shumaker2014a,
    Shumaker2015,
    Shumaker2015a,
    Tahara2017,
    Yamada2011,
)

EXPERIMENT_CLASSES: list[type[SimulationExperiment]] = [
    Backes2021,
    Dubbelman2015,
    Finn2021,
    Hong2015a,
    Ikeda2016,
    Kitano2022,
    Li2020a,
    Nakamichi2015,
    PMDA2015,
    Shao2024,
    Shumaker2014a,
    Shumaker2015,
    Shumaker2015a,
    Robinson2016,
    Tahara2017,
    Yamada2011,
]

#: the coadministrations of the training data: only the arms without a
#: coadministered drug; the arms with a drug which does not interact with the
#: PK of lenvatinib (paclitaxel of Backes2021, pembrolizumab of Kitano2022)
#: are validation data (`VALIDATION_MAPPINGS`)
NO_INTERACTION: frozenset[Coadministration] = frozenset({Coadministration.NONE})

#: training data of patients: the mass balance study, a single oral dose of
#: 24 mg [14C]-lenvatinib in cancer patients without comedication, the only
#: data of the excretion into urine and feces, of M2 and of the total
#: radioactivity
PATIENT_TRAINING: NamedMappings = {
    "Dubbelman2015": {
        "fm_lenvatinib_plasma",
        "fm_m2_plasma",
        "fm_lenvatinib_metabolites_plasma",
        "fm_lenvatinib_urine",
        "fm_m2_urine",
        "fm_lenvatinib_metabolites_urine",
        "fm_lenvatinib_feces",
        "fm_m2_feces",
        "fm_lenvatinib_metabolites_feces",
    },
}

#: mappings which are not fitted, the data is not usable
OUTLIER_MAPPINGS: NamedMappings = {}

#: the validation of the interactions: the arms with a coadministered drug
#: which interacts with lenvatinib, simulated with factors of CYP3A4 which are
#: not fitted (`cyp3a4_interaction` of the experiments). `filter_coadministration`
#: lets the validation data through for this reason, every other interaction
#: stays out of the selection altogether
INTERACTION_VALIDATION: NamedMappings = {
    # rifampicin for 14 days, induction of CYP3A4 (AUC x0.82)
    "Shumaker2014a": {"fm_lenvatinib_multi", "fm_free_lenvatinib_multi"},
    # ketoconazole, inhibition of CYP3A4 (AUC x1.15)
    "Shumaker2015a": {"fm_KTZ400_LVN5_lenvatinib"},
}

#: the validation of the doses: the dose levels of the escalation and the
#: accumulation under repeated doses, which the single doses of the training
#: predict (patients, the body weight assumed)
DOSE_VALIDATION: NamedMappings = {
    # 0.5 to 20 mg, single doses and twice daily on day 14, Japanese patients
    "Yamada2011": {
        f"fm_{dosing}_LVN{dose}_lenvatinib"
        for dosing in ["single", "multiple"]
        for dose in ["0_5", "1", "2", "4", "6", "9", "13", "16", "20"]
    },
    # day 15 of daily doses with paclitaxel (no known interaction)
    "Backes2021": {f"fm_LVN_{dose}_D15_lenvatinib" for dose in [8, 12, 16, 20]},
    # twice daily doses, cycle 2 day 1
    "Hong2015a": {
        "fm_LVN8M_sched2_multi_lenvatinib",
        "fm_LVN10M_melanoma_multi_lenvatinib",
    },
}

#: the validation of the populations: patients and healthy subjects of other
#: populations than the training, with assumed body weights and partly with
#: comedications without a known interaction
POPULATION_VALIDATION: NamedMappings = {
    # healthy Chinese subjects, mixed fasted and fed groups, the exposure is
    # 2-3 times lower than in all other studies
    "Li2020a": {"fm_lenvatinib_CC", "fm_lenvatinib_CT_TT"},
    # cancer patients on weekly paclitaxel, day 1
    "Backes2021": {f"fm_LVN_{dose}_D1_lenvatinib" for dose in [8, 12, 16, 20]},
    # cancer patients, tablets, cycle 1 day 1
    "Hong2015a": {
        "fm_LVN8_sched2_single_lenvatinib",
        "fm_LVN10_melanoma_single_lenvatinib",
        "fm_LVN12_sched2_single_lenvatinib",
    },
    # solid tumors (Boss2012), day 1 and day 15
    "Ikeda2016": {
        "fm_LVN12_TUMOR_single_lenvatinib",
        "fm_LVN25_TUMOR_single_lenvatinib",
        "fm_LVN12M_TUMOR_multi_lenvatinib",
        "fm_LVN25M_TUMOR_multi_lenvatinib",
    },
    # Japanese cancer patients on pembrolizumab, day 1 and day 15
    "Kitano2022": {"fm_LVN20_D1_lenvatinib", "fm_LVN20M_D15_lenvatinib"},
    # Japanese cancer patients of a low body weight, day 1 and day 15
    "Nakamichi2015": {
        f"fm_LVN_{dose}_{day}_lenvatinib" for dose in [20, 24] for day in ["D1", "D15"]
    },
}

#: the validation of the limitations of the model: valid data of a population
#: or a process the model does not describe, which would distort the fitted
#: parameters of the processes it does describe
LIMITATION_VALIDATION: NamedMappings = {
    # hepatocellular carcinoma of Child-Pugh A and B: the cirrhosis of the
    # model overpredicts the exposure of hepatic impairment
    "Ikeda2016": {
        "fm_LVN12_CPA_single_lenvatinib",
        "fm_LVN8_CPB_single_lenvatinib",
        "fm_LVN12M_CPA_multi_lenvatinib",
        "fm_LVN8M_CPB_multi_lenvatinib",
    },
    # a single dose of rifampicin inhibits P-glycoprotein and OATP, which the
    # model does not have (AUC x1.31)
    "Shumaker2014a": {"fm_lenvatinib_single", "fm_free_lenvatinib_single"},
    # hepatic impairment: the cirrhosis of the model underpredicts the total
    # exposure of severe impairment, and the free fraction of the centrifugal
    # filtration rises less with the albumin (6.3 to 9.4 %) than the one of
    # the model (2.2 to 4.4 %, the observer of the assay 6.3 to 12.6 %)
    "Shumaker2015": {
        "fm_lenvatinib_mild",
        "fm_lenvatinib_moderate",
        "fm_lenvatinib_severe",
        "fm_free_lenvatinib_mild",
        "fm_free_lenvatinib_moderate",
        "fm_free_lenvatinib_severe",
    },
}

#: the validation of the renal impairment: lenvatinib is hardly excreted
#: by the kidney, so the model predicts the same exposure for every renal
#: function; the normal group is held out with the impaired ones, the study
#: is one of renal impairment
RENAL_VALIDATION: NamedMappings = {
    "PMDA2015": {
        f"fm_{kind}_lenvatinib_{group}"
        for kind in ("total", "unbound")
        for group in ("normal", "mild", "moderate", "severe")
    },
}

#: the summaries of data which the fits use one by one, excluded from every
#: fit: a mean of subjects would count the subjects twice
AGGREGATE_MAPPINGS: NamedMappings = {
    # the generic test capsule in the same subjects as the reference product
    # (crossover, bioequivalent)
    "Shao2024": {"fm_lenvatinib_fasted_TEST", "fm_lenvatinib_fed_TEST"},
}

#: the validation of the PD: the serum biomarkers of the patients of
#: Kitano2022 after 21 days of 20 mg, simulated from the baselines of the
#: study; the training data are the changes of Finn2021
PD_VALIDATION: NamedMappings = {
    "Kitano2022": {
        f"fm_pd_{marker}_serum" for marker in ("VEGF", "ANG2", "FGF19", "FGF23")
    },
    # the plasma VEGF, whose relative rise is larger than the one of the
    # serum VEGF the PD component is fitted to
    "Nakamichi2015": {"fm_pd_VEGF_plasma"},
    # the serum VEGF and FGF23 of the SELECT trial, differentiated thyroid
    # cancer, lenvatinib and placebo
    "Tahara2017": {
        f"fm_{marker}_{arm}" for marker in ("VEGF", "FGF23") for arm in ("LEN24", "PBO")
    },
}

#: the validation data by question
VALIDATION_QUESTIONS: dict[str, NamedMappings] = {
    "interactions": INTERACTION_VALIDATION,
    "doses": DOSE_VALIDATION,
    "populations": POPULATION_VALIDATION,
    "limitations": LIMITATION_VALIDATION,
    "renal": RENAL_VALIDATION,
}


def union(*named_mappings: NamedMappings) -> NamedMappings:
    """Unite named mappings study by study."""
    studies: set[str] = set().union(*named_mappings)
    return {
        sid: set().union(*(mappings.get(sid, set()) for mappings in named_mappings))
        for sid in sorted(studies)
    }


#: the validation data
VALIDATION_MAPPINGS: NamedMappings = union(*VALIDATION_QUESTIONS.values())


def check_named(mappings: NamedMappings, fit_mappings: FitMappings) -> None:
    """Check that the named mappings are fit mappings of their studies.

    Raises:
        ValueError: for a study which is no experiment, or a key which is no fit
            mapping of its study.
    """
    for sid, keys in mappings.items():
        experiment = fit_mappings.experiments.get(sid)
        if experiment is None:
            raise ValueError(f"'{sid}' is no experiment of the fits.")
        if unknown := sorted(keys - set(experiment._fit_mappings)):
            raise ValueError(f"'{unknown}' are no fit mappings of '{sid}'.")


def filter_aggregates(fit_mapping_key: str, fit_mapping: FitMapping) -> bool:
    """No summaries of data which is fitted one by one, see `AGGREGATE_MAPPINGS`."""
    return not named(AGGREGATE_MAPPINGS, fit_mapping_key, fit_mapping)


def filter_pk(fit_mapping_key: str, fit_mapping: FitMapping) -> bool:
    """The pharmacokinetic data, not the serum biomarkers of the PD."""
    return mapping_metadata(fit_mapping).data != PKPDData.PD


#: the readouts of the thyroid tumour, the data of the fit TUMOR
TUMOR_OBSERVABLES: frozenset[str] = frozenset({"PD__SLD_ratio", "PD__Tg_ratio"})


def filter_pd(fit_mapping_key: str, fit_mapping: FitMapping) -> bool:
    """The serum biomarkers of the PD, without the thyroid tumour."""
    return mapping_metadata(fit_mapping).data == PKPDData.PD and not filter_tumor(
        fit_mapping_key, fit_mapping
    )


def filter_tumor(fit_mapping_key: str, fit_mapping: FitMapping) -> bool:
    """The thyroid tumour: its size and thyroglobulin."""
    return observable_id(fit_mapping) in TUMOR_OBSERVABLES


def filter_coadministration(fit_mapping_key: str, fit_mapping: FitMapping) -> bool:
    """No interacting drug, besides the validation data."""
    if named(VALIDATION_MAPPINGS, fit_mapping_key, fit_mapping):
        return True
    return mapping_metadata(fit_mapping).coadministration in NO_INTERACTION


def filter_population(fit_mapping_key: str, fit_mapping: FitMapping) -> bool:
    """Healthy subjects and the named patients, besides the validation data."""
    if named(VALIDATION_MAPPINGS, fit_mapping_key, fit_mapping):
        return True
    if named(PATIENT_TRAINING, fit_mapping_key, fit_mapping):
        return True
    return mapping_metadata(fit_mapping).health == Health.HEALTHY


def mapping_collections(
    filters: MappingFilter | list[MappingFilter],
    validation: NamedMappings = VALIDATION_MAPPINGS,
) -> dict[str, list[FitMappingCollection]]:
    """Select the data of a fit from the fit mappings of the studies.

    The filters select the training data, the mappings which fail them are
    excluded, and so are the summaries of data which is fitted one by one
    (`AGGREGATE_MAPPINGS`), the arms with an interacting drug
    (`filter_coadministration`) and the patients which are not named
    (`filter_population`). The outliers are `OUTLIER_MAPPINGS`, the validation
    data is `VALIDATION_MAPPINGS`. Neither kind enters the cost; both are
    simulated and evaluated with the training data, so a report says how the
    fitted parameters describe data they were not fitted on.

    Args:
        filters: filters of the training data.
        validation: the keys of the validation data by study.

    Returns:
        The fit mapping collections of all kinds by experiment id.

    Raises:
        ValueError: if an outlier is a mapping of no study or of several.
    """
    fit_mappings = FitMappings(
        experiment_classes=EXPERIMENT_CLASSES,
        base_path=LENVATINIB_PATH,
        data_path=DATA_PATHS,
    )
    for mappings in [
        PATIENT_TRAINING,
        OUTLIER_MAPPINGS,
        AGGREGATE_MAPPINGS,
        validation,
    ]:
        check_named(mappings, fit_mappings)
    # sbmlsim selects the outliers by their keys alone, which must name one
    # mapping of all studies
    outliers = {key for keys in OUTLIER_MAPPINGS.values() for key in keys}
    for key in outliers:
        studies = [
            sid
            for sid, experiment in fit_mappings.experiments.items()
            if key in experiment._fit_mappings
        ]
        if len(studies) != 1:
            raise ValueError(f"The outlier '{key}' is a mapping of {studies}.")
    selection = fit_mappings.select(
        filters=[
            *(filters if isinstance(filters, list) else [filters]),
            filter_aggregates,
            filter_coadministration,
            filter_population,
        ],
        outliers=outliers,
        validation=lambda key, fit_mapping: named(validation, key, fit_mapping),
        print_info=False,
    )
    # the counts per experiment and kind, not the single mappings
    selection.print(detail=False)
    # the validation mappings by the question they answer
    selected = {
        (sid, key)
        for sid, kinds in selection.kinds.items()
        for key, kind in kinds.items()
        if kind is MappingKind.VALIDATION
    }

    def pairs(mappings: NamedMappings) -> set[tuple[str, str]]:
        return {(sid, key) for sid, keys in mappings.items() for key in keys}

    console.print(
        "validation: "
        + ", ".join(
            f"{len(selected & pairs(mappings))} {question}"
            for question, mappings in VALIDATION_QUESTIONS.items()
        )
    )
    return selection.collections


def f_collections_pk() -> dict[str, list[FitMappingCollection]]:
    """Pharmacokinetic data."""
    return mapping_collections([filter_pk])


def f_collections_pd() -> dict[str, list[FitMappingCollection]]:
    """The serum biomarkers of the PD.

    The changes of the serum biomarkers of Finn2021 are the training data,
    the concentrations of Kitano2022 the validation (`PD_VALIDATION`). The
    pharmacokinetics are the ones of the adopted PK fit, the PD fit adjusts
    only the parameters of the PD component; the patients of both studies
    are the data of the PD, so the population filter of the PK does not
    apply.
    """
    fit_mappings = FitMappings(
        experiment_classes=EXPERIMENT_CLASSES,
        base_path=LENVATINIB_PATH,
        data_path=DATA_PATHS,
    )
    check_named(PD_VALIDATION, fit_mappings)
    selection = fit_mappings.select(
        filters=[filter_pd],
        validation=lambda key, fit_mapping: named(PD_VALIDATION, key, fit_mapping),
        print_info=False,
    )
    selection.print(detail=False)
    return selection.collections


def f_collections_tumor() -> dict[str, list[FitMappingCollection]]:
    """The thyroid tumour: its size and thyroglobulin.

    The median change of the sum of the target lesion diameters and of
    thyroglobulin of the lenvatinib arm of SELECT (Robinson2016) and the mean
    change of thyroglobulin of both arms (Tahara2017) are the training data,
    as ratios to the baseline. The pharmacokinetics and the inhibition of
    VEGFR2 are the ones of the adopted PK and PD fits, the fit adjusts only the
    parameters of the tumour. The changes by the response of the patients
    (Robinson2016 Figure 1, Tahara2017 Figure 3B) have no typical patient and
    are not mapped; the scan of the sensitivity of the tumour shows them.
    """
    fit_mappings = FitMappings(
        experiment_classes=EXPERIMENT_CLASSES,
        base_path=LENVATINIB_PATH,
        data_path=DATA_PATHS,
    )
    selection = fit_mappings.select(filters=[filter_tumor], print_info=False)
    selection.print(detail=False)
    return selection.collections


if __name__ == "__main__":
    console.rule(title=f_collections_pk.__name__, align="left", style="white")
    f_collections_pk()
