"""The fit parameters of the lenvatinib model.

The pharmacokinetics are fitted on the plasma concentrations after oral doses
and on the excretion of the mass balance study (Dubbelman2015). No study has
intravenous data, so the clearance and the bioavailability cannot be
separated: the fraction absorbed (`fabs_lvn`, 0.98 from the unchanged
lenvatinib in the feces) and the absorption rate (`ka_lvn`) are fixed, the fit
adjusts the dissolution of the capsule with its lag time and the effect of
food on the lag, the hepatic metabolism, the fast tissue distribution and the
excretion of lenvatinib and its metabolites. The slow binding in the tissue
(`Kpslow_lvn`, `kslow_lvn`), the terminal phase, is fixed: the normalized
residuals of the fits hardly weigh the late points, its values are a least
squares of the log concentrations.

The start values and the bounds are the bootstrap of the adopted fit of the
hand-written model converted to the library (`OLD` and the conversions of
`models/definition.py`); the values of the model come from the record of its
own adopted fit (`models/fits.py`, `fits` of the model object), so the start
values are the point the first fit of the library model started from and are
not changed after an adoption. The oral solution and the transit of the
metabolites of the bile into the feces are no longer fitted: the solution is
the route `SOLDOSE_lvn` of the library and the transit is the one of its lumen.
"""

import numpy as np
from sbmlsim.fit import FitParameter

from pkdb_models.models.lenvatinib.models.definition import (
    FU_LVN,
    OLD,
    ftissue_unbound,
    per_volume,
    reabsorbed,
)

#: the pharmacokinetics
parameters_pk: list[FitParameter] = [
    # the dissolution of the capsule, tmax 2-3 hr fasted: the Weibull
    # dissolution of the library with its lag time of the fasted state
    # (`lag_dis_lvn` is a formula over `FED`, see `models/definition.py`)
    FitParameter(
        pid="lag_ref_lvn",
        start_value=20.0,
        lower_bound=1.0,
        upper_bound=60.0,
        unit="min",
    ),
    FitParameter(
        pid="t50_dis_lvn",
        start_value=60 * 0.693147 / OLD["GU__Ka_dis_lvn"],
        lower_bound=60 * 0.693147 / 5,
        upper_bound=60 * 0.693147 / 0.05,
        unit="min",
    ),
    FitParameter(
        pid="shape_dis_lvn",
        start_value=1.5,
        lower_bound=0.5,
        upper_bound=4.0,
        unit="dimensionless",
    ),
    # food delays tmax from 2.5 to 5.4-6.1 hr and lowers Cmax to 0.91
    # (Shao2024): the lag time of the dissolution in the fed state, relative to
    # the fasted one
    FitParameter(
        pid="f_lag_fed_lvn",
        start_value=6.0,
        lower_bound=1.0,
        upper_bound=20.0,
        unit="dimensionless",
    ),
    # hepatic metabolism to the other metabolites: the clearance, CL/F about
    # 9-10 l/hr in healthy subjects. The CYP3A4 share of this pathway (the
    # N-oxide M3, `LI__LVN2M3_k_ratio`) is fixed by the interaction studies.
    FitParameter(
        pid="LI__LVN2MX_k",
        start_value=per_volume(OLD["LI__LVN2MX_k"]),
        lower_bound=per_volume(0.5),
        upper_bound=per_volume(50),
        unit="1/min",
    ),
    # hepatic metabolism to M2, about 5 % of the dose (Dubbelman2015)
    FitParameter(
        pid="LI__LVN2M2_k",
        start_value=per_volume(OLD["LI__LVN2M2_k"]),
        lower_bound=per_volume(0.01),
        upper_bound=per_volume(3),
        unit="1/min",
    ),
    # tissue distribution: the fast distribution volume (about 35 l/F)
    FitParameter(
        pid="ftissue_lvn",
        start_value=ftissue_unbound(OLD["ftissue_lvn"], OLD["Kp_lvn"], FU_LVN),
        lower_bound=ftissue_unbound(0.1, OLD["Kp_lvn"], FU_LVN),
        upper_bound=ftissue_unbound(500, OLD["Kp_lvn"], FU_LVN),
        unit="l/min",
    ),
    FitParameter(
        pid="Kp_lvn",
        start_value=OLD["Kp_lvn"],
        lower_bound=0.05,
        upper_bound=5.0,
        unit="dimensionless",
    ),
    # renal excretion relative to the GFR: lenvatinib 0.64 %, M2 0.13 %, the
    # other metabolites about 24 % of the dose (Dubbelman2015). The library
    # filters `fu*GFR*(1 - f_reabsorbed)`, so a reabsorbed fraction of 0 is a
    # clearance of the whole filtration of the unbound substance and the
    # clearance of the hand-written model above it is out of reach (the
    # transporters of the kidney are the open item of TODO.md). The lower bound
    # is 1e-3 and not 0: the fit optimizes in the log10 space of the
    # parameters, which needs a positive bound.
    FitParameter(
        pid="f_reabsorbed_lvn",
        start_value=reabsorbed(OLD["KI__LVNEX_f"]),
        lower_bound=1e-3,
        upper_bound=reabsorbed(0.05),
        unit="dimensionless",
    ),
    FitParameter(
        pid="f_reabsorbed_lvn_m2",
        start_value=reabsorbed(OLD["KI__M2EX_f"]),
        lower_bound=1e-3,
        upper_bound=reabsorbed(0.05),
        unit="dimensionless",
    ),
    FitParameter(
        pid="f_reabsorbed_lvn_mx",
        start_value=reabsorbed(OLD["KI__MXEX_f"]),
        lower_bound=1e-3,
        upper_bound=reabsorbed(0.05),
        unit="dimensionless",
    ),
    # biliary excretion: M2 4.76 %, the other metabolites about 57 % of the
    # dose in the feces (Dubbelman2015)
    FitParameter(
        pid="LI__M2EXBI_k",
        start_value=per_volume(OLD["LI__M2EXBI_k"]),
        lower_bound=per_volume(0.01),
        upper_bound=per_volume(50),
        unit="1/min",
    ),
    FitParameter(
        pid="LI__MXEXBI_k",
        start_value=per_volume(OLD["LI__MXEXBI_k"]),
        lower_bound=per_volume(1e-3),
        upper_bound=per_volume(1),
        unit="1/min",
    ),
]


def _kout(half_life: float) -> float:
    """Get the response rate constant of a half-life [hr] in 1/min."""
    return float(np.log(2) / (half_life * 60))


#: the pharmacodynamics: the maximal effects of the inhibition on the four
#: serum biomarkers and the response half-lives of FGF19 and FGF23, whose
#: rise over the 12 weeks of Finn2021 the data resolve; the response of VEGF
#: and ANG2 is complete at the first measurement (day 15), so their
#: half-lives (24 hr) stay fixed, and the one potency of all receptors is
#: the IC50 of VEGFR2 in the kinase assay (Matsui2008). The start values are the
#: literature values of `models/model_pd.py`. The inhibited elimination of
#: VEGF and the inhibited production of ANG2 remove at most the whole
#: process, so their maximal effects are below 1.
parameters_pd: list[FitParameter] = [
    FitParameter(
        pid="PD__Emax_VEGF",
        start_value=0.9,
        lower_bound=0.01,
        upper_bound=0.99,
        unit="dimensionless",
    ),
    FitParameter(
        pid="PD__Emax_ANG2",
        start_value=0.6,
        lower_bound=0.01,
        upper_bound=0.99,
        unit="dimensionless",
    ),
    FitParameter(
        pid="PD__Emax_FGF19",
        start_value=1.0,
        lower_bound=0.01,
        upper_bound=50.0,
        unit="dimensionless",
    ),
    FitParameter(
        pid="PD__Emax_FGF23",
        start_value=1.0,
        lower_bound=0.01,
        upper_bound=50.0,
        unit="dimensionless",
    ),
    FitParameter(
        pid="PD__kout_FGF19",
        start_value=_kout(500.0),
        lower_bound=_kout(5000.0),
        upper_bound=_kout(24.0),
        unit="1/min",
    ),
    FitParameter(
        pid="PD__kout_FGF23",
        start_value=_kout(400.0),
        lower_bound=_kout(5000.0),
        upper_bound=_kout(24.0),
        unit="1/min",
    ),
]


_MIN_PER_DAY = 24 * 60


def _per_day(rate: float) -> float:
    """Get a rate constant per day in 1/min."""
    return rate / _MIN_PER_DAY


#: the thyroid tumour (fit TUMOR, on the adopted PK and PD): the growth of the
#: tumour, which the placebo arm of Tahara2017 shows in its thyroglobulin, the
#: kill of the sensitive tumour, the resistant fraction, the inhibition of the
#: growth of the resistant tumour and the clearance of the dead tissue, which
#: the thyroglobulin and the tumour size of Robinson2016 and Tahara2017 show.
#: The maximal inhibition of the growth of the resistant tumour may exceed 1:
#: above `1/I_lvn` the resistant tumour shrinks slowly, which the tumour
#: size after week 24 shows. The half-life of thyroglobulin is fixed (65 hr,
#: Hocevar1997). The start values are those of `models/model_pd.py`.
parameters_tumor: list[FitParameter] = [
    FitParameter(
        pid="PD__kg_tumor",
        start_value=_per_day(0.003),
        lower_bound=_per_day(1e-4),
        upper_bound=_per_day(0.05),
        unit="1/min",
    ),
    FitParameter(
        pid="PD__kd_tumor",
        start_value=_per_day(0.16),
        lower_bound=_per_day(0.005),
        upper_bound=_per_day(5.0),
        unit="1/min",
    ),
    FitParameter(
        pid="PD__f_res_tumor",
        start_value=0.12,
        lower_bound=0.01,
        upper_bound=0.9,
        unit="dimensionless",
    ),
    FitParameter(
        pid="PD__Emax_growth_tumor",
        start_value=1.0,
        lower_bound=0.1,
        upper_bound=10.0,
        unit="dimensionless",
    ),
    FitParameter(
        pid="PD__k_clear_tumor",
        start_value=_per_day(np.log(2) / 35),
        lower_bound=_per_day(np.log(2) / 365),
        upper_bound=_per_day(np.log(2) / 2),
        unit="1/min",
    ),
]
