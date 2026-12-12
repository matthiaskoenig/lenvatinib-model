# Credibility

[Credibility report](https://matthiaskoenig.github.io/lenvatinib-model/credibility/index.html)

The assessment of the contexts of use of the model against its adopted fits. A context of use is decided on its validation evidence; a description (C1) is decided on its calibration evidence, the data the model was fitted to.

| Context of use | Title | Level | Risk | Verdict | Decided on |
| --- | --- | --- | --- | --- | --- |
| `describe` | Describe the data of the fit | C1 | low | not verified | calibration |
| `dose` | The dose levels and repeated oral doses in cancer patients | C2 | low | not verified | validation |
| `population` | Cancer patients of other studies and healthy Chinese subjects | C3 | medium | not verified | validation |
| `interaction` | Inhibition and induction of CYP3A4 | C3 | medium | not verified | validation |
| `renal` | Renal impairment | C3 | medium | not verified | validation |
| `pd_describe` | Describe the serum biomarkers of the fit PD | C1 | low | not verified | calibration |
| `pd` | Serum biomarkers of the VEGFR and FGFR inhibition | C2 | low | not verified | validation |
| `thyroid` | Describe the thyroid tumour and thyroglobulin of the fit TUMOR | C1 | low | not verified | calibration |

## describe: Describe the data of the fit

**Question:** Does the model describe the plasma concentrations of lenvatinib, its unbound fraction, M2 and the total radioactivity and the excretion of lenvatinib, M2 and the total radioactivity into urine and feces which it was fitted to?

**Verdict:** not verified, decided on the calibration evidence, level C1, model risk low (influence low, consequence low), 198 of 198 decisive points evaluable (minimum 5).

| Quantity of interest | Description | Kind | Coverage | Points |
| --- | --- | --- | --- | --- |
| `Carm_lvn` | the plasma concentration of lenvatinib | absolute | covered | 96 |
| `Carm_free_lvn` | the unbound plasma concentration of lenvatinib | absolute | covered | 11 |
| `Carm_free_uc_lvn` | the unbound plasma concentration of lenvatinib by centrifugal filtration | absolute | covered | 11 |
| `Carm_lvn_m2` | the plasma concentration of M2 | absolute | covered | 6 |
| `Carm_lvntot` | the plasma concentration of lenvatinib and its metabolites in lenvatinib equivalents, the total radioactivity | absolute | covered | 11 |
| `Aurine_lvn` | the cumulative amount of unchanged lenvatinib in urine | absolute | covered | 13 |
| `Aurine_lvn_m2` | the cumulative amount of M2 in urine | absolute | covered | 13 |
| `Aurine_lvntot` | the cumulative amount of lenvatinib and its metabolites in urine, the total radioactivity | absolute | covered | 7 |
| `Afeces_lvn` | the cumulative amount of unchanged lenvatinib in feces | absolute | covered | 10 |
| `Afeces_lvn_m2` | the cumulative amount of M2 in feces | absolute | covered | 10 |
| `Afeces_lvntot` | the cumulative amount of lenvatinib and its metabolites in feces, the total radioactivity | absolute | covered | 10 |

**Claimed domain:**

| Field | Value | Coverage | Points |
| --- | --- | --- | --- |
| `route` | `PO` | calibrated | 198 |
| `health` | `HEALTHY` | calibrated | 103 |
| `health` | `CANCER` | calibrated | 95 |

Beyond the metadata: the training data of the fit PK: single oral doses of 4, 5, 10, 24 and 32 mg of the capsule in healthy adults, fasted (Shao2024, Shumaker2014a, Shumaker2015, Shumaker2015a and the thorough QT study of PMDA2015) and after a high fat meal (the fed cohort of Shao2024, 4 mg), and a single oral dose of 24 mg 14C-lenvatinib as a solution in 6 patients with advanced solid tumors (Dubbelman2015, the only data of the excretion, of M2 and of the total radioactivity, food not reported); the unbound concentration is the one of Shumaker2014a (free/total AUC 2.5 %, the equilibrium binding of the model) and the centrifugal filtration of the normal group of Shumaker2015 (6.3 %, `Carm_free_uc_lvn`) (statement, not assessed)

| Acceptance criterion | Value | Limit | Met |
| --- | --- | --- | --- |
| `within_2fold` | 88.38 | >= 70 | yes |

Inputs, the simulated covariates of the subjects and the doses of 17 of the 17 decisive mappings against the ones their studies report:

| Input | Mappings | Simulated | Equivalent | In range | Differ | Not reported |
| --- | --- | --- | --- | --- | --- | --- |
| `BW` | 17 | 63.6 to 95.7 kg | 13 | 0 | 0 | 4 |
| `HEIGHT` | 17 | 169 to 180 cm | 12 | 0 | 0 | 5 |
| `PODOSE_lvn` (dose) | 8 | 4 to 32 mg | 8 | 0 | 0 | 0 |
| `SOLDOSE_lvn` (dose) | 9 | 24 mg | 9 | 0 | 0 | 0 |

| Verification | Factor | Points | Largest difference | Result |
| --- | --- | --- | --- | --- |
| tolerances | `discretization_error` | 198 | 1e-05 | passed |
| second integration method | `numerical_solver_error` | 198 | 9.2e-06 | passed |
| setup of the simulations | `use_error` | 198 |  | passed |

## dose: The dose levels and repeated oral doses in cancer patients

**Question:** Which plasma concentration of lenvatinib follows from a dose level of the escalation studies and from repeated once or twice daily oral doses in patients with advanced solid tumors?

**Verdict:** not verified, decided on the validation evidence, level C2, model risk low (influence medium, consequence low), 186 of 186 decisive points evaluable (minimum 5).

| Quantity of interest | Description | Kind | Coverage | Points |
| --- | --- | --- | --- | --- |
| `Carm_lvn` | the plasma concentration of lenvatinib | absolute | covered | 186 |

**Claimed domain:**

| Field | Value | Coverage | Points |
| --- | --- | --- | --- |
| `route` | `PO` | validated | 186 |
| `health` | `CANCER` | validated | 186 |
| `dosing` | `SINGLE` | validated | 83 |
| `dosing` | `MULTIPLE` | validated | 103 |

Beyond the metadata: 0.5 to 20 mg as a single dose and twice daily for 14 days (Yamada2011, the profile of day 14, formulation and food not reported), 8 to 20 mg once daily with weekly paclitaxel on day 15 (the capsules of Backes2021, a comedication without a known interaction) and 8 and 10 mg twice daily on cycle 2 day 1 (the tablets of Hong2015a); the body weight of the patients of Yamada2011 and Hong2015a is not reported and assumed. The fitted doses are 4 to 24 mg as single doses, so the 0.5, 1 and 2 mg levels lie below the training (statement, not assessed)

| Acceptance criterion | Value | Limit | Met |
| --- | --- | --- | --- |
| `within_2fold` | 69.89 | >= 70 | no |

Temporal validation: no decisive study was collected after its fit (3 collected before).

Inputs, the simulated covariates of the subjects and the doses of 24 of the 24 decisive mappings against the ones their studies report:

| Input | Mappings | Simulated | Equivalent | In range | Differ | Not reported |
| --- | --- | --- | --- | --- | --- | --- |
| `BW` | 24 | 60 to 75 kg | 0 | 0 | 0 | 24 |
| `HEIGHT` | 24 | 163 to 176 cm | 0 | 0 | 0 | 24 |
| `PODOSE_lvn` (dose) | 24 | 0.5 to 20 mg | 24 | 0 | 0 | 0 |

| Verification | Factor | Points | Largest difference | Result |
| --- | --- | --- | --- | --- |
| tolerances | `discretization_error` | 186 | 1.1e-06 | passed |
| second integration method | `numerical_solver_error` | 186 | 1.7e-06 | passed |
| setup of the simulations | `use_error` | 186 |  | passed |

## population: Cancer patients of other studies and healthy Chinese subjects

**Question:** Which plasma concentration of lenvatinib follows from an oral dose in patients with advanced solid tumors of the other studies, partly on a comedication without a known interaction, and in healthy Chinese subjects?

**Verdict:** not verified, decided on the validation evidence, level C3, model risk medium (influence medium, consequence medium), 152 of 159 decisive points evaluable (minimum 10).

| Quantity of interest | Description | Kind | Coverage | Points |
| --- | --- | --- | --- | --- |
| `Carm_lvn` | the plasma concentration of lenvatinib | absolute | covered | 152 |

**Claimed domain:**

| Field | Value | Coverage | Points |
| --- | --- | --- | --- |
| `route` | `PO` | validated | 152 |
| `health` | `HEALTHY` | validated | 38 |
| `health` | `CANCER` | validated | 114 |
| `dosing` | `SINGLE` | validated | 114 |
| `dosing` | `MULTIPLE` | validated | 38 |

Beyond the metadata: healthy Chinese subjects after 8 mg (Li2020a, the groups of the ABCB1 genotype, which the model has no effect of), cancer patients on weekly paclitaxel on day 1 (Backes2021, 8 to 20 mg), patients with advanced solid tumors on cycle 1 day 1 (Hong2015a, 8 to 12 mg), European patients with solid tumors on day 1 and day 15 (Ikeda2016/Boss2012, 12 and 25 mg, above the fitted doses), Japanese patients on pembrolizumab on day 1 and day 15 (Kitano2022, 20 mg) and Japanese patients of a low body weight on day 1 and day 15 (Nakamichi2015, 20 and 24 mg, median body weight 48 and 60 kg); the body weight and the height of a group which does not report them are assumed, the Child-Pugh arms of Ikeda2016 are a limitation (statement, not assessed)

| Acceptance criterion | Value | Limit | Met |
| --- | --- | --- | --- |
| `within_2fold` | 68.42 | >= 80 | no |
| `GMFE` | 1.845 | <= 1.5 | no |

Temporal validation: no decisive study was collected after its fit (6 collected before).

Inputs, the simulated covariates of the subjects and the doses of 19 of the 19 decisive mappings against the ones their studies report:

| Input | Mappings | Simulated | Equivalent | In range | Differ | Not reported |
| --- | --- | --- | --- | --- | --- | --- |
| `BW` | 19 | 48 to 75 kg | 8 | 0 | 0 | 11 |
| `HEIGHT` | 19 | 163 to 176 cm | 2 | 0 | 0 | 17 |
| `PODOSE_lvn` (dose) | 19 | 8 to 25 mg | 19 | 0 | 0 | 0 |

| Verification | Factor | Points | Largest difference | Result |
| --- | --- | --- | --- | --- |
| tolerances | `discretization_error` | 159 | 9.9e-07 | passed |
| second integration method | `numerical_solver_error` | 159 | 6.3e-07 | passed |
| setup of the simulations | `use_error` | 159 |  | passed |

## interaction: Inhibition and induction of CYP3A4

**Question:** How does a coadministered strong inhibitor or inducer of CYP3A4 change the total and the unbound plasma concentration of lenvatinib in healthy adults?

**Verdict:** not verified, decided on the validation evidence, level C3, model risk medium (influence medium, consequence medium), 35 of 35 decisive points evaluable (minimum 10).

| Quantity of interest | Description | Kind | Coverage | Points |
| --- | --- | --- | --- | --- |
| `Carm_lvn` | the plasma concentration of lenvatinib | absolute | covered | 24 |
| `Carm_free_lvn` | the unbound plasma concentration of lenvatinib | absolute | covered | 11 |

**Claimed domain:**

| Field | Value | Coverage | Points |
| --- | --- | --- | --- |
| `route` | `PO` | validated | 35 |
| `health` | `HEALTHY` | validated | 35 |
| `dosing` | `SINGLE` | validated | 35 |
| `coadministration` | `KETOCONAZOLE` | validated | 13 |
| `coadministration` | `RIFAMPICIN` | validated | 22 |

Beyond the metadata: a single oral dose of 5 mg with ketoconazole 400 mg daily for 18 days (Shumaker2015a, AUC x1.15) and of 24 mg after 14 days of rifampicin 600 mg daily (Shumaker2014a, AUC x0.82 with the unbound concentration), simulated with the hepatic CYP3A4 activity of the experiments (`cyp3a4_interaction`, `LI__f_cyp3a4`, 0.05 and 2.5, literature factors which are not fitted); the single dose of rifampicin, which inhibits P-glycoprotein and OATP, is a limitation, and the interaction of lenvatinib with midazolam (Shumaker2020) is not claimed, the model has no midazolam (statement, not assessed)

| Acceptance criterion | Value | Limit | Met |
| --- | --- | --- | --- |
| `within_2fold` | 97.14 | >= 80 | yes |
| `GMFE` | 1.23 | <= 1.5 | yes |

Temporal validation: no decisive study was collected after its fit (2 collected before).

Inputs, the simulated covariates of the subjects and the doses of 3 of the 3 decisive mappings against the ones their studies report:

| Input | Mappings | Simulated | Equivalent | In range | Differ | Not reported |
| --- | --- | --- | --- | --- | --- | --- |
| `BW` | 3 | 75 to 78.5 kg | 1 | 0 | 0 | 2 |
| `HEIGHT` | 3 | 176 cm | 0 | 0 | 0 | 3 |
| `PODOSE_lvn` (dose) | 3 | 5 to 24 mg | 3 | 0 | 0 | 0 |

| Verification | Factor | Points | Largest difference | Result |
| --- | --- | --- | --- | --- |
| tolerances | `discretization_error` | 35 | 2.1e-07 | passed |
| second integration method | `numerical_solver_error` | 35 | 3.4e-07 | passed |
| setup of the simulations | `use_error` | 35 |  | passed |

## renal: Renal impairment

**Question:** Does the model predict the total and the unbound plasma concentrations of lenvatinib after a single oral dose in subjects with mild, moderate and severe renal impairment?

**Verdict:** not verified, decided on the validation evidence, level C3, model risk medium (influence medium, consequence medium), 87 of 87 decisive points evaluable (minimum 10).

| Quantity of interest | Description | Kind | Coverage | Points |
| --- | --- | --- | --- | --- |
| `Carm_lvn` | the plasma concentration of lenvatinib | absolute | covered | 44 |
| `Carm_free_uc_lvn` | the unbound plasma concentration of lenvatinib by centrifugal filtration | absolute | covered | 43 |

**Claimed domain:**

| Field | Value | Coverage | Points |
| --- | --- | --- | --- |
| `route` | `PO` | validated | 87 |
| `health` | `HEALTHY` | validated | 22 |
| `health` | `RENAL_IMPAIRMENT` | validated | 65 |
| `dosing` | `SINGLE` | validated | 87 |

Beyond the metadata: a single oral dose of 24 mg (capsules, fasted) in subjects with normal renal function and with mild, moderate and severe renal impairment (PMDA2015, 6 to 8 per group), simulated at the middle of the creatinine clearance of each group relative to the healthy rate of its body weight and height; the unbound concentration is the centrifugal filtration of the review (`Carm_free_uc_lvn`). End stage renal disease and dialysis are not covered (statement, not assessed)

| Acceptance criterion | Value | Limit | Met |
| --- | --- | --- | --- |
| `within_2fold` | 91.95 | >= 80 | yes |
| `GMFE` | 1.335 | <= 1.5 | yes |

Temporal validation: no decisive study was collected after its fit (1 collected before).

Inputs, the simulated covariates of the subjects and the doses of 8 of the 8 decisive mappings against the ones their studies report:

| Input | Mappings | Simulated | Equivalent | In range | Differ | Not reported |
| --- | --- | --- | --- | --- | --- | --- |
| `BW` | 8 | 71.2 to 82.6 kg | 8 | 0 | 0 | 0 |
| `HEIGHT` | 8 | 157 to 169 cm | 8 | 0 | 0 | 0 |
| `PODOSE_lvn` (dose) | 8 | 24 mg | 8 | 0 | 0 | 0 |

| Verification | Factor | Points | Largest difference | Result |
| --- | --- | --- | --- | --- |
| tolerances | `discretization_error` | 87 | 2.8e-07 | passed |
| second integration method | `numerical_solver_error` | 87 | 2.7e-07 | passed |
| setup of the simulations | `use_error` | 87 |  | passed |

## pd_describe: Describe the serum biomarkers of the fit PD

**Question:** Does the model describe the change of the serum biomarkers VEGF, ANG2, FGF19 and FGF23 from baseline under 8 and 12 mg of lenvatinib once daily in hepatocellular carcinoma, which it was fitted to?

**Verdict:** not verified, decided on the calibration evidence, level C1, model risk low (influence low, consequence low), 32 of 32 decisive points evaluable (minimum 5).

| Quantity of interest | Description | Kind | Coverage | Points |
| --- | --- | --- | --- | --- |
| `PD__VEGF_ratio` | the ratio of VEGF to its baseline | absolute | covered | 8 |
| `PD__ANG2_ratio` | the ratio of ANG2 to its baseline | absolute | covered | 8 |
| `PD__FGF19_ratio` | the ratio of FGF19 to its baseline | absolute | covered | 8 |
| `PD__FGF23_ratio` | the ratio of FGF23 to its baseline | absolute | covered | 8 |

**Claimed domain:**

| Field | Value | Coverage | Points |
| --- | --- | --- | --- |
| `route` | `PO` | calibrated | 32 |
| `health` | `HCC` | calibrated | 32 |
| `dosing` | `MULTIPLE` | calibrated | 32 |

Beyond the metadata: 8 and 12 mg once daily for 12 weeks in unresectable hepatocellular carcinoma of Child-Pugh class A (Finn2021, the medians of the change from baseline of the serum analysis set with their quartiles, the arms weighted by their shares 86 and 193 of 279) (statement, not assessed)

| Acceptance criterion | Value | Limit | Met |
| --- | --- | --- | --- |
| `within_2fold` | 100 | >= 70 | yes |

Inputs, the simulated covariates of the subjects and the doses of 8 of the 8 decisive mappings against the ones their studies report:

| Input | Mappings | Simulated | Equivalent | In range | Differ | Not reported |
| --- | --- | --- | --- | --- | --- | --- |
| `BW` | 8 | 60 to 75 kg | 0 | 0 | 0 | 8 |
| `HEIGHT` | 8 | 176 cm | 0 | 0 | 0 | 8 |
| `PODOSE_lvn` (dose) | 8 | 8 to 12 mg | 8 | 0 | 0 | 0 |

| Verification | Factor | Points | Largest difference | Result |
| --- | --- | --- | --- | --- |
| tolerances | `discretization_error` | 32 | 4.7e-08 | passed |
| second integration method | `numerical_solver_error` | 32 | 6.4e-08 | passed |
| setup of the simulations | `use_error` | 32 |  | passed |

## pd: Serum biomarkers of the VEGFR and FGFR inhibition

**Question:** Does the model, fitted to the change of the serum biomarkers VEGF, ANG2, FGF19 and FGF23 in hepatocellular carcinoma (`pd_describe`), predict their concentrations under daily doses of lenvatinib in patients with other solid tumors?

**Verdict:** not verified, decided on the validation evidence, level C2, model risk low (influence medium, consequence low), 10 of 10 decisive points evaluable (minimum 5).

| Quantity of interest | Description | Kind | Coverage | Points |
| --- | --- | --- | --- | --- |
| `PD__VEGF` | the concentration of VEGF | absolute | covered | 4 |
| `PD__ANG2` | the concentration of ANG2 | absolute | covered | 2 |
| `PD__FGF19` | the concentration of FGF19 | absolute | covered | 2 |
| `PD__FGF23` | the concentration of FGF23 | absolute | covered | 2 |

**Claimed domain:**

| Field | Value | Coverage | Points |
| --- | --- | --- | --- |
| `route` | `PO` | validated | 10 |
| `health` | `CANCER` | validated | 10 |
| `health` | `DTC` | uncovered | 0 |
| `dosing` | `MULTIPLE` | validated | 10 |

Beyond the metadata: the fit on 8 and 12 mg once daily in hepatocellular carcinoma (`pd_describe`) predicts 20 mg once daily for 21 days with pembrolizumab (Kitano2022, the serum concentrations before and after) and 20 to 24 mg for 14 days (Nakamichi2015, the plasma VEGF) in other solid tumors; the biomarkers are driven by the unbound lenvatinib through the IC50 of VEGFR2 in the kinase assay, one potency for all receptors, so the claim covers the biomarkers, not the tumor response (statement, not assessed)

| Acceptance criterion | Value | Limit | Met |
| --- | --- | --- | --- |
| `within_2fold` | 100 | >= 70 | yes |

Temporal validation: no decisive study was collected after its fit (2 collected before).

Inputs, the simulated covariates of the subjects and the doses of 5 of the 5 decisive mappings against the ones their studies report:

| Input | Mappings | Simulated | Equivalent | In range | Differ | Not reported |
| --- | --- | --- | --- | --- | --- | --- |
| `BW` | 5 | 56 to 62.5 kg | 4 | 0 | 0 | 1 |
| `HEIGHT` | 5 | 163 to 176 cm | 0 | 0 | 0 | 5 |
| `PODOSE_lvn` (dose) | 5 | 20 to 22.7 mg | 4 | 0 | 0 | 1 |

| Verification | Factor | Points | Largest difference | Result |
| --- | --- | --- | --- | --- |
| tolerances | `discretization_error` | 10 | 8.9e-08 | passed |
| second integration method | `numerical_solver_error` | 10 | 1.1e-07 | passed |
| setup of the simulations | `use_error` | 10 |  | passed |

## thyroid: Describe the thyroid tumour and thyroglobulin of the fit TUMOR

**Question:** Does the model describe the change of the size of the tumour and of serum thyroglobulin under 24 mg of lenvatinib once daily and under placebo in radioiodine-refractory differentiated thyroid cancer, which it was fitted to?

**Verdict:** not verified, decided on the calibration evidence, level C1, model risk low (influence low, consequence low), 46 of 46 decisive points evaluable (minimum 5).

| Quantity of interest | Description | Kind | Coverage | Points |
| --- | --- | --- | --- | --- |
| `PD__SLD_ratio` | the ratio of the sum of the target lesion diameters to its baseline | absolute | covered | 12 |
| `PD__Tg_ratio` | the ratio of serum thyroglobulin to its baseline | absolute | covered | 34 |

**Claimed domain:**

| Field | Value | Coverage | Points |
| --- | --- | --- | --- |
| `route` | `PO` | calibrated | 46 |
| `health` | `DTC` | calibrated | 46 |
| `dosing` | `MULTIPLE` | calibrated | 46 |

Beyond the metadata: 24 mg once daily and placebo for up to 96 weeks in radioiodine-refractory differentiated thyroid cancer (the SELECT trial: Robinson2016, the medians of the change of the sum of the target lesion diameters and of thyroglobulin of the lenvatinib arm; Tahara2017, the means of the change of thyroglobulin of both arms); the typical patient of the arms, without the dose reductions of the trial and without the patients by their response (statement, not assessed)

| Acceptance criterion | Value | Limit | Met |
| --- | --- | --- | --- |
| `within_2fold` | 97.83 | >= 70 | yes |

Inputs, the simulated covariates of the subjects and the doses of 4 of the 4 decisive mappings against the ones their studies report:

| Input | Mappings | Simulated | Equivalent | In range | Differ | Not reported |
| --- | --- | --- | --- | --- | --- | --- |
| `BW` | 4 | 73 kg | 0 | 0 | 0 | 4 |
| `HEIGHT` | 4 | 176 cm | 0 | 0 | 0 | 4 |
| `PODOSE_lvn` (dose) | 3 | 24 mg | 3 | 0 | 0 | 0 |

| Verification | Factor | Points | Largest difference | Result |
| --- | --- | --- | --- | --- |
| tolerances | `discretization_error` | 46 | 1.3e-05 | passed |
| second integration method | `numerical_solver_error` | 46 | 7.5e-06 | passed |
| setup of the simulations | `use_error` | 46 |  | passed |

## Study data

The data of every study with points in the adopted fits, as the simulations read it, and the record of its collection from pkdb_data.

| Study | Points | First collected | Latest collection | Released | pkdb_data | Tables |
| --- | --- | --- | --- | --- | --- | --- |
| Backes2021 | 36 | 2026-07-31 (git) | 2026-12-09 | 2026-07-31 `PKDB01197` | `8f30d64b3b41` | 6 as collected |
| Dubbelman2015 | 95 | 2026-07-03 (git) | 2026-12-09 | 2026-07-31 `PKDB01198` | `8f30d64b3b41` | 7 as collected |
| Finn2021 | 32 | 2026-12-12 | 2026-12-12 | not released | unknown | 9 as collected |
| Hong2015a | 50 | 2026-08-30 (git) | 2026-12-09 | 2026-09-14 `PKDB01233` | `8f30d64b3b41` | 5 as collected |
| Ikeda2016 | 70 | 2026-12-12 | 2026-12-12 | 2026-08-21 `PKDB01229` | unknown | 7 as collected |
| Kitano2022 | 19 | 2026-08-14 (git) | 2026-12-09 | 2026-08-14 `PKDB01212` | `8f30d64b3b41` | 6 as collected |
| Li2020a | 40 | 2026-06-28 (git) | 2026-12-09 | 2026-06-05 `PKDB01179` | `8f30d64b3b41` | 8 as collected |
| Nakamichi2015 | 24 | 2026-06-22 (git) | 2026-12-09 | 2026-06-05 `PKDB01180` | `8f30d64b3b41` | 6 as collected |
| PMDA2015 | 100 | 2026-12-09 | 2026-12-09 | not released | `8f30d64b3b41` | 13 as collected |
| Robinson2016 | 26 | 2026-12-12 | 2026-12-12 | not released | unknown | 16 as collected |
| Shao2024 | 35 | 2026-07-10 (git) | 2026-12-09 | 2026-07-10 `PKDB01191` | `8f30d64b3b41` | 5 as collected |
| Shumaker2014a | 64 | 2026-09-07 (git) | 2026-12-09 | 2026-09-14 `PKDB01234` | `8f30d64b3b41` | 6 as collected |
| Shumaker2015 | 94 | 2026-07-24 (git) | 2026-12-09 | 2026-07-24 `PKDB01195` | `8f30d64b3b41` | 8 as collected |
| Shumaker2015a | 26 | 2026-08-21 (git) | 2026-12-09 | 2026-08-21 `PKDB01230` | `8f30d64b3b41` | 5 as collected |
| Tahara2017 | 60 | 2026-12-12 | 2026-12-12 | not released | unknown | 8 as collected |
| Yamada2011 | 146 | 2026-07-01 (git) | 2026-12-09 | 2026-06-05 `PKDB01181` | `8f30d64b3b41` | 7 as collected |

## Battery of the variants

The variants of the model are checked without data, the same for every context of use; a failed check makes every context not verified.

| Check | Factor | Cases | Largest deviation | Result |
| --- | --- | --- | --- | --- |
| dose states of the model | `use_error` | 2 |  | passed |
| mass balance | `numerical_code_verification` | 10 | 2.8e-15 | passed |
| non-negativity | `numerical_code_verification` | 264 | 1.8e-38 | passed |
| zero dose | `numerical_code_verification` | 264 | 0 | passed |
| steady state | `numerical_code_verification` | 276 | 0.0058 | failed: male: 'PD__Vs_tumor' changes by 0.00373 from 0.647 without a change; male: 'PD__Vr_tumor' changes by 0.00204 from 0.353 without a change; male: 'PD__Tg_ratio' changes by 0.00125 from 1 without a change; female: 'PD__Vs_tumor' changes by 0.00373 from 0.647 without a change; female: 'PD__Vr_tumor' changes by 0.00204 from 0.353 without a change; and 1 more |
| superposition | `numerical_code_verification` | 8 | 0.75 | failed: male PODOSE_lvn: the response of 'GU__Clumen_st_lvn' to two doses differs from the sum of the single responses by 0.75 of its largest response; female PODOSE_lvn: the response of 'GU__Clumen_st_lvn' to two doses differs from the sum of the single responses by 0.75 of its largest response; known failure: the Weibull dissolution of the capsule reads the time since the start of the simulation, so two doses 720 min apart give a stomach lumen which differs from the sum of their single doses by 0.362 of the largest response, see TODO.md |
| plausibility of the values | `use_error` | 1360 |  | passed |
| rebuild | `software_quality_assurance` | 13 |  | passed |
