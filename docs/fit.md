# Fit

The adopted fits with their parameters and the figures of their reports. Every figure is interactive: a click on a legend entry hides its curves, a click on a curve selects it and the pointer reads out the point under it.

## PK_20261212_052405__8a168

[Fit report](https://matthiaskoenig.github.io/lenvatinib-model/fit/PK_20261212_052405__8a168/index.html) · [Methods report (PDF)](https://matthiaskoenig.github.io/lenvatinib-model/fit/PK_20261212_052405__8a168/report.pdf)

| Parameter | Value | Unit | Confidence interval | Identifiability |
| --- | --- | --- | --- | --- |
| `Kp_lvn` | 0.3174 | dimensionless | 0.2651 - 0.3835 | identifiable |
| `LI__LVN2M2_k` | 0.2322 | 1/min | 0.169 - 0.3389 | identifiable |
| `LI__LVN2MX_k` | 2.058 | 1/min | 1.89 - 2.439 | identifiable |
| `LI__M2EXBI_k` | 1.78 | 1/min | 0.8477 - 3.039 | identifiable |
| `LI__MXEXBI_k` | 0.02085 | 1/min | 0.01144 - 0.05035 | identifiable |
| `f_lag_fed_lvn` | 3.205 | dimensionless | 2.344 - 4.05 | identifiable |
| `f_reabsorbed_lvn` | 0.6159 | dimensionless | 0.4394 - 0.7365 | identifiable |
| `f_reabsorbed_lvn_m2` | 0.1011 | dimensionless | open - 0.5942 | non_identifiable_lower |
| `f_reabsorbed_lvn_mx` | 0.8549 | dimensionless | 0.6389 - 0.922 | identifiable |
| `ftissue_lvn` | 1.33e+04 | l/min | 1229 - open | non_identifiable_upper |
| `lag_ref_lvn` | 17.1 | min | 13.47 - 18.58 | identifiable |
| `shape_dis_lvn` | 0.8611 | dimensionless | 0.7298 - 1.028 | identifiable |
| `t50_dis_lvn` | 91.22 | min | 70.96 - 114.4 | identifiable |

### Goodness of fit

<figure class="release-figure" data-figure="fit/PK_20261212_052405__8a168/plots/goodness_of_fit" data-figure-spec-src="fit/PK_20261212_052405__8a168/plots/goodness_of_fit.spec.js"><img src="fit/PK_20261212_052405__8a168/plots/goodness_of_fit.svg" alt="Goodness of fit" loading="lazy"><figcaption>Prediction against the measured data points, per kind of fit mapping, with the agreement of the training data, the lines of twofold and the metrics of the panel.</figcaption></figure>

### Bland-Altman

<figure class="release-figure" data-figure="fit/PK_20261212_052405__8a168/plots/bland_altman" data-figure-spec-src="fit/PK_20261212_052405__8a168/plots/bland_altman.spec.js"><img src="fit/PK_20261212_052405__8a168/plots/bland_altman.svg" alt="Bland-Altman" loading="lazy"><figcaption>Agreement of prediction and measurement as a ratio, per kind of fit mapping, with the agreement of the training data and the agreement of the panel.</figcaption></figure>

### Profile likelihood, page 1 of 2

<figure class="release-figure" data-figure="fit/PK_20261212_052405__8a168/plots/profiles" data-figure-spec-src="fit/PK_20261212_052405__8a168/plots/profiles.spec.js"><img src="fit/PK_20261212_052405__8a168/plots/profiles.svg" alt="Profile likelihood, page 1 of 2" loading="lazy"><figcaption>Profile likelihood of every parameter: the cost with the parameter fixed and the other parameters optimized, the threshold of the confidence level and the confidence interval.</figcaption></figure>

### Profile likelihood, page 2 of 2

<figure class="release-figure" data-figure="fit/PK_20261212_052405__8a168/plots/profiles_2" data-figure-spec-src="fit/PK_20261212_052405__8a168/plots/profiles_2.spec.js"><img src="fit/PK_20261212_052405__8a168/plots/profiles_2.svg" alt="Profile likelihood, page 2 of 2" loading="lazy"><figcaption>Profile likelihood of every parameter: the cost with the parameter fixed and the other parameters optimized, the threshold of the confidence level and the confidence interval.</figcaption></figure>

## PD_20261212_160353__c7ab1

[Fit report](https://matthiaskoenig.github.io/lenvatinib-model/fit/PD_20261212_160353__c7ab1/index.html) · [Methods report (PDF)](https://matthiaskoenig.github.io/lenvatinib-model/fit/PD_20261212_160353__c7ab1/report.pdf)

| Parameter | Value | Unit | Confidence interval | Identifiability |
| --- | --- | --- | --- | --- |
| `PD__Emax_ANG2` | 0.8028 | dimensionless | 0.4925 - open | non_identifiable_upper |
| `PD__Emax_FGF19` | 0.8935 | dimensionless | open - 18.92 | non_identifiable_lower |
| `PD__Emax_FGF23` | 0.6791 | dimensionless | open - 9.473 | non_identifiable_lower |
| `PD__Emax_VEGF` | 0.7323 | dimensionless | open - open | non_identifiable |
| `PD__kout_FGF19` | 2.823e-05 | 1/min | open - open | structural |
| `PD__kout_FGF23` | 3.489e-05 | 1/min | open - open | structural |

### Goodness of fit

<figure class="release-figure" data-figure="fit/PD_20261212_160353__c7ab1/plots/goodness_of_fit" data-figure-spec-src="fit/PD_20261212_160353__c7ab1/plots/goodness_of_fit.spec.js"><img src="fit/PD_20261212_160353__c7ab1/plots/goodness_of_fit.svg" alt="Goodness of fit" loading="lazy"><figcaption>Prediction against the measured data points, per kind of fit mapping, with the agreement of the training data, the lines of twofold and the metrics of the panel.</figcaption></figure>

### Bland-Altman

<figure class="release-figure" data-figure="fit/PD_20261212_160353__c7ab1/plots/bland_altman" data-figure-spec-src="fit/PD_20261212_160353__c7ab1/plots/bland_altman.spec.js"><img src="fit/PD_20261212_160353__c7ab1/plots/bland_altman.svg" alt="Bland-Altman" loading="lazy"><figcaption>Agreement of prediction and measurement as a ratio, per kind of fit mapping, with the agreement of the training data and the agreement of the panel.</figcaption></figure>

### Profile likelihood

<figure class="release-figure" data-figure="fit/PD_20261212_160353__c7ab1/plots/profiles" data-figure-spec-src="fit/PD_20261212_160353__c7ab1/plots/profiles.spec.js"><img src="fit/PD_20261212_160353__c7ab1/plots/profiles.svg" alt="Profile likelihood" loading="lazy"><figcaption>Profile likelihood of every parameter: the cost with the parameter fixed and the other parameters optimized, the threshold of the confidence level and the confidence interval.</figcaption></figure>

## TUMOR_20261212_054625__c7ce7

[Fit report](https://matthiaskoenig.github.io/lenvatinib-model/fit/TUMOR_20261212_054625__c7ce7/index.html) · [Methods report (PDF)](https://matthiaskoenig.github.io/lenvatinib-model/fit/TUMOR_20261212_054625__c7ce7/report.pdf)

| Parameter | Value | Unit | Confidence interval | Identifiability |
| --- | --- | --- | --- | --- |
| `PD__Emax_growth_tumor` | 3.34 | dimensionless | 2.833 - 4.777 | identifiable |
| `PD__f_res_tumor` | 0.3532 | dimensionless | 0.3055 - 0.3846 | identifiable |
| `PD__k_clear_tumor` | 2.264e-05 | 1/min | 1.7e-05 - 3.063e-05 | identifiable |
| `PD__kd_tumor` | 0.0002865 | 1/min | 0.0001212 - open | non_identifiable_upper |
| `PD__kg_tumor` | 1.996e-06 | 1/min | 1.048e-06 - 2.942e-06 | identifiable |

### Waterfall

<figure class="release-figure" data-figure="fit/TUMOR_20261212_054625__c7ce7/plots/waterfall" data-figure-spec-src="fit/TUMOR_20261212_054625__c7ce7/plots/waterfall.spec.js"><img src="fit/TUMOR_20261212_054625__c7ce7/plots/waterfall.svg" alt="Waterfall" loading="lazy"><figcaption>Cost of the optimization runs, ordered.</figcaption></figure>

### Goodness of fit

<figure class="release-figure" data-figure="fit/TUMOR_20261212_054625__c7ce7/plots/goodness_of_fit" data-figure-spec-src="fit/TUMOR_20261212_054625__c7ce7/plots/goodness_of_fit.spec.js"><img src="fit/TUMOR_20261212_054625__c7ce7/plots/goodness_of_fit.svg" alt="Goodness of fit" loading="lazy"><figcaption>Prediction against the measured data points, per kind of fit mapping, with the agreement of the training data, the lines of twofold and the metrics of the panel.</figcaption></figure>

### Bland-Altman

<figure class="release-figure" data-figure="fit/TUMOR_20261212_054625__c7ce7/plots/bland_altman" data-figure-spec-src="fit/TUMOR_20261212_054625__c7ce7/plots/bland_altman.spec.js"><img src="fit/TUMOR_20261212_054625__c7ce7/plots/bland_altman.svg" alt="Bland-Altman" loading="lazy"><figcaption>Agreement of prediction and measurement as a ratio, per kind of fit mapping, with the agreement of the training data and the agreement of the panel.</figcaption></figure>

### Profile likelihood

<figure class="release-figure" data-figure="fit/TUMOR_20261212_054625__c7ce7/plots/profiles" data-figure-spec-src="fit/TUMOR_20261212_054625__c7ce7/plots/profiles.spec.js"><img src="fit/TUMOR_20261212_054625__c7ce7/plots/profiles.svg" alt="Profile likelihood" loading="lazy"><figcaption>Profile likelihood of every parameter: the cost with the parameter fixed and the other parameters optimized, the threshold of the confidence level and the confidence interval.</figcaption></figure>

<script src="figures.js" defer></script>
