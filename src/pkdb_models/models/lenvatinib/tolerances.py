"""The tolerances of the integrator for the lenvatinib model."""

from sbmlsim.model.tolerances import AbsoluteTolerance

#: the states of the PD component of the body model, the ratios of the serum
#: biomarkers to their baseline and the pools of the tumour and thyroglobulin
#: relative to their baseline (`models/model_pd.py`), which are about 1; at
#: the 1e-10 of the other states the error test of the integrator fails after
#: 601 days of 8 mg daily at 60 kg in a mild cirrhosis (Finn2024)
PD_STATES: tuple[str, ...] = (
    "PD__VEGF_ratio",
    "PD__ANG2_ratio",
    "PD__FGF19_ratio",
    "PD__FGF23_ratio",
    "PD__Vs_tumor",
    "PD__Vr_tumor",
    "PD__D_tumor",
    "PD__Tg_ratio",
)

#: the absolute tolerance of a state of the PD component, 1e-6 of a ratio of
#: about 1: at the 1e-10 of the other states the error test of the integrator
#: fails on a draw of the fitted parameters whose tissue binding is extreme,
#: and at 1e-8 16 minutes after a dose of 24 mg daily in week 34 for a tumour
#: of 0.02 to 0.06 of the fitted drug sensitivity (the grid of the
#: distribution of the sensitivity, `experiments/sensitivity.py`)
PD_TOLERANCE: float = 1e-6


def absolute_tolerance(value: float, drug: float) -> AbsoluteTolerance:
    """Get the absolute tolerance of the integrator for the lenvatinib model.

    The species of lenvatinib have plasma concentrations of about 1e-6 mM
    (0.5 ng/ml) at the end of the sampling of the studies (168-336 hr), the
    metabolite M2 is 700-fold lower (about 1e-9 mM); the doses (the targets
    of the rate rules) are milligrams.

    The tolerance of a species is 1e-12 mM and not 1e-14 mM, which the
    hand-written model had: the dissolution of the capsules of the library
    model is a Weibull profile, whose age is a piecewise of the solid which
    is left (`GU__age_dis_lvn`, 0 below 1e-18 mmole of it), and CVODE stalls
    at that discontinuity at 1e-14 mM, so that one point of the food scan
    (`FED` 0.8) does not reach the end of its 21 days. 1e-12 mM is two
    decades of margin to the stall and still 1e-3 of the lowest concentration
    the experiments draw.

    Args:
        value: tolerance of the targets of the rate rules, i.e. the doses.
        drug: tolerance of the species, of the amount and of the concentration
            [mmole, mM]; the tolerance of a concentration is multiplied by the
            volume of its compartment.

    Returns:
        The absolute tolerance per state.
    """
    return AbsoluteTolerance(
        amount=drug,
        concentration=drug,
        other=value,
        ids=dict.fromkeys(PD_STATES, PD_TOLERANCE),
    )


#: the absolute tolerance of the simulation experiments
ABSOLUTE_TOLERANCE = absolute_tolerance(1e-10, drug=1e-12)
