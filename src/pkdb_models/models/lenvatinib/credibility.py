"""The contexts of use of the lenvatinib model and the evidence of its credibility.

Every context of use (COU) answers one question with the adopted fit `PK`, the
COU `pd` with the adopted fit `PD` (`MODEL.adopted_fits()`), and draws its
evidence from the validation data of
`fitting/mapping_collections.py`, which is split by the question it answers:
the interactions (`INTERACTION_VALIDATION`, the arms with a coadministered
inhibitor or inducer of CYP3A4, simulated with activity factors which are not
fitted), the doses (`DOSE_VALIDATION`, the dose levels of the escalation
studies and the accumulation under repeated doses), the populations
(`POPULATION_VALIDATION`, the cancer patients of the other studies and the
healthy Chinese subjects of Li2020a), the renal impairment
(`RENAL_VALIDATION`, the four groups of PMDA2015), the biomarkers
(`PD_VALIDATION`, Kitano2022 and the plasma VEGF of Nakamichi2015) and the
limitations
(`LIMITATION_VALIDATION`, data of a population or a process the model does not
describe, subtracted from every COU). Every validation mapping is named by one
of these parts, so the model has no held-out data for `Unclaimed`. See
`docs/credibility.md` of pkpdsim for the vocabulary.

No study of the model gives lenvatinib intravenously, so the clearance and the
bioavailability are not separated: the fraction absorbed (`fabs_lvn` 0.98, the
unchanged lenvatinib of the feces) and the absorption from the lumen
(`ka_lvn`) are fixed and the fit adjusts the dissolution of the capsule and the
hepatic metabolism (P2 of `TODO.md`). Every COU rests on that split, which its
domain states instead of hiding it. The terminal phase rests on the slow pool
of the tissues (`Kpslow_lvn`, `kslow_lvn`), which is fixed outside the fit
record for the same reason the normalized residuals give it almost no weight
(P1 of `TODO.md`).

Renal impairment is claimed for a single dose (`renal`, the groups of
PMDA2015, which were not fitted). Hepatic impairment is not claimed: its arms are limitations, the shared Child-Pugh severity of the
library gives AUC ratios of about 1.1 where Shumaker2015 measured 1.2, 1.1 and
1.8 (P1 of `TODO.md`). The food effect has no validation data - the fed arm of
Shao2024 is training data of `f_lag_fed_lvn` - so it is part of `describe` and
no COU of its own.

The questions, levels and domains follow the data. The influence, the
consequence and the rationale of every COU are a draft for the review of the
modeller.
"""

from pkpdsim.fit import metadata_filter
from pkpdsim.metadata import Coadministration, Dosing, Health, PKPDData, Route
from sbmlsim.credibility import (
    ContextOfUse,
    CouLevel,
    Credibility,
    Domain,
    Evidence,
    EvidenceRole,
    Level,
    QuantityOfInterest,
)
from sbmlsim.fit.filters import named_filter
from sbmlsim.fit.variability import Variability
from sbmlsim.simulation.sampling import LogNormal

from pkdb_models.models.lenvatinib.fitting.mapping_collections import (
    DOSE_VALIDATION,
    INTERACTION_VALIDATION,
    LIMITATION_VALIDATION,
    PD_VALIDATION,
    POPULATION_VALIDATION,
    RENAL_VALIDATION,
)

#: the plasma concentration of lenvatinib, the observable of every COU: the
#: arm vein the studies sample
_PLASMA = QuantityOfInterest("Carm_lvn", "the plasma concentration of lenvatinib")
#: the unbound plasma concentration of Shumaker2014a
_FREE = QuantityOfInterest(
    "Carm_free_lvn", "the unbound plasma concentration of lenvatinib"
)
#: the unbound plasma concentration of the centrifugal filtration of
#: Shumaker2015 and PMDA2015
_FREE_UC = QuantityOfInterest(
    "Carm_free_uc_lvn",
    "the unbound plasma concentration of lenvatinib by centrifugal filtration",
)
#: the observables of the PK fit with training data: lenvatinib and its
#: unbound fraction in plasma, M2 in plasma, and lenvatinib, M2 and the total
#: radioactivity (lenvatinib equivalents) in urine and feces. The other
#: metabolites alone (`*_lvn_mx`) have no data of their own, the studies
#: measure them in the total radioactivity
_PK = (
    _PLASMA,
    _FREE,
    _FREE_UC,
    QuantityOfInterest("Carm_lvn_m2", "the plasma concentration of M2"),
    QuantityOfInterest(
        "Carm_lvntot",
        "the plasma concentration of lenvatinib and its metabolites in "
        "lenvatinib equivalents, the total radioactivity",
    ),
    QuantityOfInterest(
        "Aurine_lvn", "the cumulative amount of unchanged lenvatinib in urine"
    ),
    QuantityOfInterest("Aurine_lvn_m2", "the cumulative amount of M2 in urine"),
    QuantityOfInterest(
        "Aurine_lvntot",
        "the cumulative amount of lenvatinib and its metabolites in urine, the "
        "total radioactivity",
    ),
    QuantityOfInterest(
        "Afeces_lvn", "the cumulative amount of unchanged lenvatinib in feces"
    ),
    QuantityOfInterest("Afeces_lvn_m2", "the cumulative amount of M2 in feces"),
    QuantityOfInterest(
        "Afeces_lvntot",
        "the cumulative amount of lenvatinib and its metabolites in feces, the "
        "total radioactivity",
    ),
)

#: the serum biomarkers of the PD component, the concentrations which the
#: validation data of Kitano2022 and Nakamichi2015 measure; their ratio to the
#: baseline (`PD__<marker>_ratio`, Finn2021) is the calibration and, in
#: differentiated thyroid cancer, the validation (Tahara2017)
_MARKERS = ("VEGF", "ANG2", "FGF19", "FGF23")
_PD = tuple(
    QuantityOfInterest(f"PD__{marker}", f"the concentration of {marker}")
    for marker in _MARKERS
)
_PD_RATIO = tuple(
    QuantityOfInterest(f"PD__{marker}_ratio", f"the ratio of {marker} to its baseline")
    for marker in _MARKERS
)

#: the thyroid tumour: the sum of the target lesion diameters and
#: thyroglobulin, as their ratios to the baseline
_TUMOR = (
    QuantityOfInterest(
        "PD__SLD_ratio",
        "the ratio of the sum of the target lesion diameters to its baseline",
    ),
    QuantityOfInterest(
        "PD__Tg_ratio", "the ratio of serum thyroglobulin to its baseline"
    ),
)

#: the coadministered perpetrators of the COU `interaction`: the strong
#: inhibitor and the strong inducer of CYP3A4 whose factors the experiments set
_PERPETRATORS = (Coadministration.KETOCONAZOLE, Coadministration.RIFAMPICIN)

#: the variability between the subjects and between the studies, the input of
#: the visual predictive check (`run_credibility --variability`). The
#: coefficients of variation are a draft for the review of the modeller,
#: typical values of the between-subject variability of population PK analyses,
#: not estimated: the formation of the other metabolites by aldehyde oxidase
#: and the non-enzymatic pathways (most of the clearance of lenvatinib), the
#: time of half dissolution of the capsule, the tissue to plasma coefficient
#: and the body weight of a subject, and the metabolism and the dissolution of
#: a study (its population, its formulation and its assay)
VARIABILITY = Variability(
    {
        "LI__LVN2MX_k": LogNormal(cv=0.3),
        "t50_dis_lvn": LogNormal(cv=0.4),
        "Kp_lvn": LogNormal(cv=0.25),
        "BW": LogNormal(cv=0.15),
    },
    between=Variability(
        {"LI__LVN2MX_k": LogNormal(cv=0.3), "t50_dis_lvn": LogNormal(cv=0.3)}
    ),
)

CREDIBILITY = Credibility(
    contexts=(
        ContextOfUse(
            id="describe",
            title="Describe the data of the fit",
            question=(
                "Does the model describe the plasma concentrations of "
                "lenvatinib, its unbound fraction, M2 and the total "
                "radioactivity and the excretion of lenvatinib, M2 and the "
                "total radioactivity into urine and feces which it was fitted "
                "to?"
            ),
            level=CouLevel.C1,
            influence=Level.LOW,
            consequence=Level.LOW,
            quantities=_PK,
            domain=Domain(
                metadata={
                    "route": (Route.PO,),
                    "health": (Health.HEALTHY, Health.CANCER),
                },
                statement=(
                    "the training data of the fit PK: single oral doses of 4, "
                    "5, 10, 24 and 32 mg of the capsule in healthy adults, "
                    "fasted (Shao2024, Shumaker2014a, Shumaker2015, "
                    "Shumaker2015a and the thorough QT study of PMDA2015) "
                    "and after a high fat meal (the fed cohort of Shao2024, 4 "
                    "mg), and a single oral dose of 24 mg 14C-lenvatinib as a "
                    "solution in 6 patients with advanced solid tumors "
                    "(Dubbelman2015, the only data of the excretion, of M2 and "
                    "of the total radioactivity, food not reported); the "
                    "unbound concentration is the one of Shumaker2014a "
                    "(free/total AUC 2.5 %, the equilibrium binding of the "
                    "model) and the centrifugal filtration of the normal "
                    "group of Shumaker2015 (6.3 %, `Carm_free_uc_lvn`)"
                ),
            ),
            evidence=(
                Evidence(
                    "pharmacokinetics",
                    EvidenceRole.CALIBRATION,
                    metadata_filter(route={Route.PO}),
                    "the fitted plasma lenvatinib and its unbound fraction, the "
                    "plasma M2 and total radioactivity and the amounts of "
                    "lenvatinib, M2 and the total radioactivity in urine and "
                    "feces",
                    fit="PK",
                ),
            ),
            rationale=(
                "The figures of the studies draw the fitted simulation over the "
                "plasma and the excretion it was fitted to, so a reader judges the "
                "description against its data (influence low); the description sets "
                "no dose, and the dose levels, the populations and the interactions "
                "are judged on studies the fit did not see (consequence low). The "
                "fit describes 88.3 % of its 214 training points within 2-fold (GMFE "
                "1.35, AFE 1.07), 197 of them evaluable against the minimum of 5 of "
                "a low risk, and no quantity of interest is uncovered: the urine and "
                "the feces of Dubbelman2015 90 to 100 % (GMFE 1.08 to 1.38), the "
                "fasted plasma of Shao2024 94 % (GMFE 1.33) and its fed plasma 100 % "
                "(GMFE 1.09), which does not mean the food effect is described: the "
                "model shifts Cmax to 0.778 of the fasted one against the measured "
                "0.91 and tmax to 4.3 hr against 5.4 to 6.1 hr, shifts which a "
                "point-wise 2-fold criterion does not test (`TODO.md` P1, food). The "
                "plasma of Shumaker2014a, Shumaker2015 and Shumaker2015a 77 to 92 % "
                "with an overprediction (AFE 1.36 to 1.42), the 32 mg of the "
                "thorough QT study of PMDA2015 69 % (GMFE 1.60, AFE 1.43, its "
                "terminal half-life of 20.8 hr is shorter than the 33.5 hr of the "
                "model) and the plasma M2 of Dubbelman2015 worst, 67 % of its 7 "
                "points (GMFE 1.86, AFE 0.68, `TODO.md` P2, M2 in plasma). The acceptance of 70 % within 2-fold "
                "is met. The verdict is `not_verified`: the battery fails "
                "`superposition` (the Weibull dissolution of the capsule is not "
                "linear in the time since the dose, 0.362 of the largest response at "
                "the stomach lumen of two doses 720 min apart) and `plausibility` "
                "(`f_lag_fed_lvn` and `ftissue_lvn` sit at their upper bounds and "
                "`f_reabsorbed_lvn_m2` at its lower one), findings of `TODO.md`; "
                "the other 6 "
                "applicable checks pass."
            ),
        ),
        ContextOfUse(
            id="dose",
            title="The dose levels and repeated oral doses in cancer patients",
            question=(
                "Which plasma concentration of lenvatinib follows from a dose "
                "level of the escalation studies and from repeated once or "
                "twice daily oral doses in patients with advanced solid "
                "tumors?"
            ),
            level=CouLevel.C2,
            influence=Level.MEDIUM,
            consequence=Level.LOW,
            quantities=(_PLASMA,),
            domain=Domain(
                metadata={
                    "route": (Route.PO,),
                    "health": (Health.CANCER,),
                    "dosing": (Dosing.SINGLE, Dosing.MULTIPLE),
                },
                statement=(
                    "0.5 to 20 mg as a single dose and twice daily for 14 days "
                    "(Yamada2011, the profile of day 14, formulation and food "
                    "not reported), 8 to 20 mg once daily with weekly "
                    "paclitaxel on day 15 (the capsules of Backes2021, a "
                    "comedication without a known interaction) and 8 and 10 mg "
                    "twice daily on cycle 2 day 1 (the tablets of Hong2015a); "
                    "the body weight of the patients of Yamada2011 and "
                    "Hong2015a is not reported and assumed. The fitted doses "
                    "are 4 to 24 mg as single doses, so the 0.5, 1 and 2 mg "
                    "levels lie below the training"
                ),
            ),
            evidence=(
                Evidence(
                    "doses",
                    EvidenceRole.VALIDATION,
                    named_filter(DOSE_VALIDATION),
                    "the dose levels of Yamada2011 as single and twice daily "
                    "doses, day 15 of the daily doses of Backes2021 and cycle 2 "
                    "day 1 of the twice daily doses of Hong2015a, all held out "
                    "of the fit",
                    fit="PK",
                ),
            ),
            rationale=(
                "C2: the dose levels lie inside and below the fitted 4 to 24 mg and "
                "lenvatinib is linear in the elimination of the model, so a repeated "
                "dose is the accumulation of the fitted single doses over a "
                "half-life of 34 hr; the dissolution of the capsule is the one "
                "process which is not, which the failed `superposition` check "
                "measures. A dose level without data takes its profile from the "
                "model and these three studies are the check (influence medium); "
                "lenvatinib is dosed by the body weight and the tolerability and a "
                "simulated exposure "
                "sets no dose (consequence low). The assessment gives 84.9 % of 195 "
                "points within 2-fold (GMFE 1.48, AFE 1.00), 186 of them evaluable "
                "against the minimum of 5 of a low risk, so the acceptance of 70 % "
                "is met: the twice daily doses of Yamada2011 on day 14 are 86 to 100 "
                "% within 2-fold and its single doses 62 to 100 % except the 0.5 mg "
                "level, 33 % of its points, the lowest dose of the model and a "
                "factor of 8 below the training; day 15 of Backes2021 is 60 to 80 % "
                "and cycle 2 day 1 of Hong2015a 100 %. The verdict is "
                "`not_verified`: the battery fails `superposition` (the Weibull "
                "dissolution of the capsule is not linear in the time since the "
                "dose, 0.362 of the largest response at the stomach lumen of two "
                "doses 720 min apart) and `plausibility` (`f_lag_fed_lvn` and "
                "`ftissue_lvn` sit at their upper bounds and `f_reabsorbed_lvn_m2` "
                "at its lower one), findings of `TODO.md`; the other 6 applicable "
                "checks pass."
            ),
        ),
        ContextOfUse(
            id="population",
            title="Cancer patients of other studies and healthy Chinese subjects",
            question=(
                "Which plasma concentration of lenvatinib follows from an oral "
                "dose in patients with advanced solid tumors of the other "
                "studies, partly on a comedication without a known "
                "interaction, and in healthy Chinese subjects?"
            ),
            level=CouLevel.C3,
            influence=Level.MEDIUM,
            consequence=Level.MEDIUM,
            quantities=(_PLASMA,),
            domain=Domain(
                metadata={
                    "route": (Route.PO,),
                    "health": (Health.HEALTHY, Health.CANCER),
                    "dosing": (Dosing.SINGLE, Dosing.MULTIPLE),
                },
                statement=(
                    "healthy Chinese subjects after 8 mg (Li2020a, the groups "
                    "of the ABCB1 genotype, which the model has no effect of), "
                    "cancer patients on weekly paclitaxel on day 1 "
                    "(Backes2021, 8 to 20 mg), patients with advanced solid "
                    "tumors on cycle 1 day 1 (Hong2015a, 8 to 12 mg), European "
                    "patients with solid tumors on day 1 and day 15 "
                    "(Ikeda2016/Boss2012, 12 and 25 mg, above the fitted "
                    "doses), Japanese patients on pembrolizumab on day 1 and "
                    "day 15 (Kitano2022, 20 mg) and Japanese patients of a low "
                    "body weight on day 1 and day 15 (Nakamichi2015, 20 and 24 "
                    "mg, median body weight 48 and 60 kg); the body weight and "
                    "the height of a group which does not report them are "
                    "assumed, the Child-Pugh arms of Ikeda2016 are a limitation"
                ),
            ),
            evidence=(
                Evidence(
                    "populations",
                    EvidenceRole.VALIDATION,
                    named_filter(POPULATION_VALIDATION),
                    "the healthy Chinese subjects of Li2020a and the cancer "
                    "patients of Backes2021 (day 1), Hong2015a (cycle 1 day 1), "
                    "Ikeda2016 (the solid tumors of Boss2012), Kitano2022 and "
                    "Nakamichi2015, all held out of the fit",
                    fit="PK",
                ),
            ),
            rationale=(
                "C3: the populations are patients and healthy subjects the fit did "
                "not see, and the model carries nothing of their disease beyond "
                "their body weight, their height and their sex, so a claim about "
                "them rests on the physiology of the library (influence medium); the "
                "exposure of a patient group is what a dose recommendation would be "
                "read from (consequence medium). The acceptance is not met: 69.8 % "
                "of 173 points within 2-fold against the 80 % of a medium risk and a "
                "GMFE of 1.88 against 1.5, 159 points evaluable against the minimum "
                "of 10. The AFE of 1.03 is the mean of two opposite misses which "
                "cancel: the healthy Chinese subjects of Li2020a are described 25 "
                "and 55 % within 2-fold with an AFE of 2.28 and 2.45, the lowest "
                "exposure of all studies (which the paper itself shows: its CL/F is "
                "the dose over its AUC), while the single doses of Hong2015a and "
                "Ikeda2016 are 60 to 80 % with an AFE of 0.43 to 0.67, the highest; "
                "Kitano2022 and Nakamichi2015 are 100 % and Backes2021 day 1 50 to "
                "75 %. The finding is kept as it is (`TODO.md` P2, "
                "validation): no minimum was lowered and no claim narrowed. The "
                "verdict is `not_verified`: the battery fails `superposition` (the "
                "Weibull dissolution of the capsule is not linear in the time since "
                "the dose, 0.362 of the largest response at the stomach lumen of two "
                "doses 720 min apart) and `plausibility` (`f_lag_fed_lvn` and "
                "`ftissue_lvn` sit at their upper bounds and `f_reabsorbed_lvn_m2` "
                "at its lower one), findings of `TODO.md`; the other 6 applicable "
                "checks pass."
            ),
        ),
        ContextOfUse(
            id="interaction",
            title="Inhibition and induction of CYP3A4",
            question=(
                "How does a coadministered strong inhibitor or inducer of "
                "CYP3A4 change the total and the unbound plasma concentration "
                "of lenvatinib in healthy adults?"
            ),
            level=CouLevel.C3,
            influence=Level.MEDIUM,
            consequence=Level.MEDIUM,
            quantities=(_PLASMA, _FREE),
            domain=Domain(
                metadata={
                    "route": (Route.PO,),
                    "health": (Health.HEALTHY,),
                    "dosing": (Dosing.SINGLE,),
                    "coadministration": _PERPETRATORS,
                },
                statement=(
                    "a single oral dose of 5 mg with ketoconazole 400 mg daily "
                    "for 18 days (Shumaker2015a, AUC x1.15) and of 24 mg after "
                    "14 days of rifampicin 600 mg daily (Shumaker2014a, AUC "
                    "x0.82 with the unbound concentration), simulated with the "
                    "hepatic CYP3A4 activity of the experiments "
                    "(`cyp3a4_interaction`, `LI__f_cyp3a4`, 0.05 and 2.5, "
                    "literature factors which are not fitted); the single dose "
                    "of rifampicin, which inhibits P-glycoprotein and OATP, is "
                    "a limitation, and the interaction of lenvatinib with "
                    "midazolam (Shumaker2020) is not claimed, the model has no "
                    "midazolam"
                ),
            ),
            evidence=(
                Evidence(
                    "CYP3A4",
                    EvidenceRole.VALIDATION,
                    named_filter(INTERACTION_VALIDATION),
                    "the arm after 14 days of rifampicin of Shumaker2014a "
                    "(total and unbound lenvatinib) and the ketoconazole arm of "
                    "Shumaker2015a, held out of the fit; their reference arms "
                    "are training data",
                    fit="PK",
                ),
            ),
            rationale=(
                "C3: the activity factors of CYP3A4 are literature values which the "
                "fit did not see, so the simulated interaction is a prediction of "
                "the model's metabolism (influence medium); an interaction sets "
                "whether a dose is reduced (consequence medium). The acceptance of a "
                "medium risk is met: 91.4 % of 38 points within 2-fold against 80 % "
                "and a GMFE of 1.37 against 1.5, 35 points evaluable against the "
                "minimum of 10, with an AFE of 1.31, the overprediction the "
                "reference arms of these two studies already carry. The arm after 14 "
                "days of rifampicin of Shumaker2014a is 91 % within 2-fold in the "
                "total (GMFE 1.35) and 91 % in the unbound concentration (GMFE 1.28) "
                "and the ketoconazole arm of Shumaker2015a 92 % (GMFE 1.46); the "
                "simulated AUC ratios are x0.826 and x1.155 against the measured "
                "x0.82 and x1.15. The verdict is `not_verified`: the battery fails "
                "`superposition` (the Weibull dissolution of the capsule is not "
                "linear in the time since the dose, 0.362 of the largest response at "
                "the stomach lumen of two doses 720 min apart) and `plausibility` "
                "(`f_lag_fed_lvn` and `ftissue_lvn` sit at their upper bounds and "
                "`f_reabsorbed_lvn_m2` at its lower one), findings of `TODO.md`; "
                "the other 6 "
                "applicable checks pass."
            ),
        ),
        ContextOfUse(
            id="renal",
            title="Renal impairment",
            question=(
                "Does the model predict the total and the unbound plasma "
                "concentrations of lenvatinib after a single oral dose in "
                "subjects with mild, moderate and severe renal impairment?"
            ),
            level=CouLevel.C3,
            influence=Level.MEDIUM,
            consequence=Level.MEDIUM,
            quantities=(_PLASMA, _FREE_UC),
            domain=Domain(
                metadata={
                    "route": (Route.PO,),
                    "health": (Health.HEALTHY, Health.RENAL_IMPAIRMENT),
                    "dosing": (Dosing.SINGLE,),
                },
                statement=(
                    "a single oral dose of 24 mg (capsules, fasted) in subjects "
                    "with normal renal function and with mild, moderate and "
                    "severe renal impairment (PMDA2015, 6 to 8 per group), "
                    "simulated at the middle of the creatinine clearance of "
                    "each group relative to the healthy rate of its body "
                    "weight and height; the unbound concentration is the "
                    "centrifugal filtration of the review "
                    "(`Carm_free_uc_lvn`). End stage renal disease and "
                    "dialysis are not covered"
                ),
            ),
            evidence=(
                Evidence(
                    "renal impairment",
                    EvidenceRole.VALIDATION,
                    named_filter(RENAL_VALIDATION),
                    "the total and the unbound plasma lenvatinib of the four "
                    "renal groups of PMDA2015, the normal one included, all "
                    "held out of the fit",
                    fit="PK",
                ),
            ),
            rationale=(
                "C3: the renal groups were not fitted and the model carries a "
                "renal impairment only as the glomerular filtration of the "
                "library, which removes about 1 % of the dose, so the "
                "prediction is that the exposure does not change (influence "
                "medium); whether a dose is reduced in renal impairment is "
                "read from such a prediction (consequence medium). The "
                "acceptance of a medium risk is met: 81.6 % of 95 points within "
                "2-fold against 80 % and a GMFE of 1.45 against 1.5 (AFE 1.12), "
                "87 points evaluable against the minimum of 10, and both "
                "quantities are covered. The total lenvatinib is 82 to 91 % "
                "within 2-fold in every group (GMFE 1.32 to 1.47) and its AUC "
                "ratio is about 1.0 against the reported 1.01, 0.90 and 1.22; "
                "the unbound lenvatinib of the centrifugal filtration is 91 % in "
                "the normal and moderate groups, 82 % in the severe group and 50 % "
                "in the mild group (GMFE 1.79), whose measured unbound fraction (4.5 %) "
                "is below the one of the normal group (7.1 %). The verdict is "
                "`not_verified`: the battery fails `superposition` (the Weibull "
                "dissolution of the capsule is not linear in the time since "
                "the dose) and `plausibility` (`f_lag_fed_lvn` and "
                "`ftissue_lvn` sit at their upper bounds and "
                "`f_reabsorbed_lvn_m2` at its lower one), findings of `TODO.md`."
            ),
        ),
        ContextOfUse(
            id="pd_describe",
            title="Describe the serum biomarkers of the fit PD",
            question=(
                "Does the model describe the change of the serum biomarkers "
                "VEGF, ANG2, FGF19 and FGF23 from baseline under 8 and 12 mg "
                "of lenvatinib once daily in hepatocellular carcinoma, which "
                "it was fitted to?"
            ),
            level=CouLevel.C1,
            influence=Level.LOW,
            consequence=Level.LOW,
            quantities=_PD_RATIO,
            domain=Domain(
                metadata={
                    "route": (Route.PO,),
                    "health": (Health.HCC,),
                    "dosing": (Dosing.MULTIPLE,),
                },
                statement=(
                    "8 and 12 mg once daily for 12 weeks in unresectable "
                    "hepatocellular carcinoma of Child-Pugh class A (Finn2021, "
                    "the medians of the change from baseline of the serum "
                    "analysis set with their quartiles, the arms weighted by "
                    "their shares 86 and 193 of 279)"
                ),
            ),
            evidence=(
                Evidence(
                    "biomarkers",
                    EvidenceRole.CALIBRATION,
                    metadata_filter(data={PKPDData.PD}, health={Health.HCC}),
                    "the medians of the change from baseline of VEGF, ANG2, "
                    "FGF19 and FGF23 of Finn2021 over four cycles",
                    fit="PD",
                ),
            ),
            rationale=(
                "The figures of Finn2021 and figure 8 draw the fitted "
                "simulation over the medians it was fitted to (influence low); "
                "the description sets no dose (consequence low). The fit "
                "describes 100 % of its 32 points within 2-fold (GMFE 1.17, AFE "
                "0.97), with one miss of shape: VEGF stays flat at +38 to +47 % "
                "where the data decline from +58 to +34 %, which an inhibited "
                "elimination cannot produce (`TODO.md`). 24 of the 32 points are "
                "evaluable: the change of ANG2 is negative, which a fold error "
                "does not measure, so `PD__ANG2_relchange` is uncovered although "
                "its 8 medians lie within 0.05 of the fit (absolute change); "
                "the ratio to baseline (`PD__ANG2_ratio`) as the observable of "
                "the fit would make them evaluable (`TODO.md`). The verdict is "
                "`not_verified`: the battery fails `superposition` and "
                "`plausibility`, findings of the PK (`TODO.md`)."
            ),
        ),
        ContextOfUse(
            id="pd",
            title="Serum biomarkers of the VEGFR and FGFR inhibition",
            question=(
                "Does the model, fitted to the change of the serum biomarkers "
                "VEGF, ANG2, FGF19 and FGF23 in hepatocellular carcinoma "
                "(`pd_describe`), predict their concentrations under daily "
                "doses of lenvatinib in patients with other solid tumors?"
            ),
            level=CouLevel.C2,
            influence=Level.MEDIUM,
            consequence=Level.LOW,
            quantities=_PD,
            domain=Domain(
                metadata={
                    "route": (Route.PO,),
                    "health": (Health.CANCER, Health.DTC),
                    "dosing": (Dosing.MULTIPLE,),
                },
                statement=(
                    "the fit on 8 and 12 mg once daily in hepatocellular "
                    "carcinoma (`pd_describe`) predicts 20 mg once daily for 21 "
                    "days with pembrolizumab (Kitano2022, the serum "
                    "concentrations before and after) and 20 to 24 mg for 14 "
                    "days (Nakamichi2015, the plasma VEGF) in other solid "
                    "tumors; the biomarkers are driven by the unbound "
                    "lenvatinib through the IC50 of VEGFR2 in the kinase assay, "
                    "one potency for all receptors, so the "
                    "claim covers the biomarkers, not the tumor response"
                ),
            ),
            evidence=(
                Evidence(
                    "biomarker concentrations",
                    EvidenceRole.VALIDATION,
                    named_filter(PD_VALIDATION),
                    "the serum concentrations of the four biomarkers of "
                    "Kitano2022 and the plasma VEGF of Nakamichi2015, held out "
                    "of the fit",
                    fit="PD",
                ),
            ),
            rationale=(
                "C2: the biomarkers are a readout of the inhibition of the "
                "receptors which the model predicts for doses and populations "
                "without data (influence medium); a biomarker sets no dose "
                "(consequence low). The validation is 90 % of 10 points "
                "within 2-fold (GMFE 1.13), 10 evaluable against the minimum of "
                "5 of a low risk, so the acceptance of 70 % is met; 5 of the 10 "
                "points are the baselines, which the simulations start from, "
                "and of the 5 others the serum concentrations of Kitano2022 "
                "after 21 days are within 0.85 to 1.15 of the medians and the "
                "plasma VEGF of Nakamichi2015 after 14 days is half the median "
                "(43.7 against 89.8 ng/l), plasma VEGF rising more than serum "
                "VEGF. The profiles of the six PD parameters are flat over "
                "their bounds, so the uncertainty of the prediction is not "
                "bounded by the data. The verdict is `not_verified`: the "
                "battery fails `superposition` and `plausibility`, both "
                "findings of the PK (`TODO.md`)."
            ),
        ),
        ContextOfUse(
            id="thyroid",
            title="Describe the thyroid tumour and thyroglobulin of the fit TUMOR",
            question=(
                "Does the model describe the change of the size of the tumour "
                "and of serum thyroglobulin under 24 mg of lenvatinib once "
                "daily and under placebo in radioiodine-refractory "
                "differentiated thyroid cancer, which it was fitted to?"
            ),
            level=CouLevel.C1,
            influence=Level.LOW,
            consequence=Level.LOW,
            quantities=_TUMOR,
            domain=Domain(
                metadata={
                    "route": (Route.PO,),
                    "health": (Health.DTC,),
                    "dosing": (Dosing.MULTIPLE,),
                },
                statement=(
                    "24 mg once daily and placebo for up to 96 weeks in "
                    "radioiodine-refractory differentiated thyroid cancer (the "
                    "SELECT trial: Robinson2016, the medians of the change of "
                    "the sum of the target lesion diameters and of "
                    "thyroglobulin of the lenvatinib arm; Tahara2017, the "
                    "means of the change of thyroglobulin of both arms); the "
                    "typical patient of the arms, without the dose reductions "
                    "of the trial and without the patients by their response"
                ),
            ),
            evidence=(
                Evidence(
                    "thyroid tumour",
                    EvidenceRole.CALIBRATION,
                    metadata_filter(data={PKPDData.PD}, health={Health.DTC}),
                    "the change of the sum of the target lesion diameters and "
                    "of thyroglobulin of Robinson2016 and Tahara2017",
                    fit="TUMOR",
                ),
            ),
            rationale=(
                "The figures of Robinson2016 and Tahara2017 and figure 7 draw "
                "the fitted simulation over the medians and means it was "
                "fitted to (influence low); the description sets no dose "
                "(consequence low). One tumour state carries both readouts: "
                "thyroglobulin follows the viable tumour, the size all of "
                "its tissue, so the fast fall and plateau of thyroglobulin "
                "and the slow and continuing shrinkage of the size are one "
                "process and not two fitted curves."
            ),
        ),
    ),
    limitations=(
        Evidence(
            "limitations",
            EvidenceRole.LIMITATION,
            named_filter(LIMITATION_VALIDATION),
            "lenvatinib data of populations and processes which the model "
            "lacks: the single dose of rifampicin of Shumaker2014a, which "
            "inhibits P-glycoprotein and the hepatic uptake by OATP and raises "
            "the AUC 1.31-fold, transporters the model does not have; the "
            "mild, moderate and severe hepatic impairment of Shumaker2015, "
            "whose measured AUC ratios 1.2, 1.1 and 1.8 the shared Child-Pugh "
            "severity of the library does not reproduce, with the unbound "
            "concentrations of its three impaired groups, whose fraction "
            "unbound by centrifugal filtration rises less with the albumin "
            "(6.3 to 9.4 %) than the one of the model; and the hepatocellular "
            "carcinoma of Child-Pugh class A and B of Ikeda2016. The mass "
            "balance study Dubbelman2015 is deliberately not among them, "
            "although its patients are the heaviest cohort of the model (95.7 "
            "kg, where the simulated CL/F is 7.51 l/hr with the solution of "
            "its protocol against the published 6.74, see TODO.md): it is 9 of "
            "the 15 training mappings and the only data of the excretion, of M2 "
            "and of the total radioactivity, so 6 of the 10 quantities of "
            "interest of `describe` rest on it, and data a fit is fitted to "
            "cannot be declared data the model does not describe. The arms of "
            "Shumaker2015 with impairment are a limitation for now, the free "
            "concentrations because of their binding and the total ones with "
            "them; whether the totals become validation data of a "
            "hepatic context of use is the decision of TODO.md",
        ),
    ),
    notes=(
        "Not claimed: end stage renal disease and dialysis, hepatic "
        "impairment (a "
        "limitation), the effect of food (the fed arm of Shao2024 is training "
        "data of `f_lag_fed_lvn`, there is no validation data of it), the "
        "ABCB1 genotype (metadata only, the model has no P-glycoprotein and "
        "the groups of Li2020a are confounded by the food), the oral solution "
        "beyond the description (Dubbelman2015 is training data), M2, the "
        "other metabolites and the excretion into urine and feces beyond the "
        "description (training data of Dubbelman2015 only), doses above 32 mg, "
        "the interaction with midazolam (Shumaker2020, the model has no "
        "midazolam) and intravenous doses (no study of the model gives "
        "lenvatinib intravenously). The open points of lenvatinib are in its "
        "TODO.md."
    ),
    variability=VARIABILITY,
)
