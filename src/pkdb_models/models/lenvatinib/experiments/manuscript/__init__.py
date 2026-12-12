"""The figures of the results of the manuscript, one experiment per figure.

Figure 1 of the manuscript is the overview of the model; the figures 2 to 9
are the experiments of this package (`run_simulation
pkdb_models.models.lenvatinib --action simulate --experiments manuscript`),
see `base.py`.
"""

from .fig2_dose_dependency import Fig2DoseDependency
from .fig3_bodyweight import Fig3BodyWeight
from .fig4_food_effect import Fig4FoodEffect
from .fig5_impairment import Fig5Impairment
from .fig6_interactions import Fig6Interactions
from .fig7_thyroid import Fig7Thyroid
from .fig8_hcc import Fig8Hcc

__all__ = [
    "Fig2DoseDependency",
    "Fig3BodyWeight",
    "Fig4FoodEffect",
    "Fig5Impairment",
    "Fig6Interactions",
    "Fig7Thyroid",
    "Fig8Hcc",
]
