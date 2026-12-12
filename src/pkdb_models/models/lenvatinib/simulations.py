"""The simulation experiments of the lenvatinib model and their groups.

They are the registry of `MODEL`, the experiments its commands simulate.
"""

from sbmlsim.experiment import SimulationExperiment

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.manuscript import (
    Fig2DoseDependency,
    Fig3BodyWeight,
    Fig4FoodEffect,
    Fig5Impairment,
    Fig6Interactions,
    Fig7Thyroid,
    Fig8Hcc,
)
from pkdb_models.models.lenvatinib.experiments.misc import (
    DoseDependencyExperiment,
    PKParametersExperiment,
)
from pkdb_models.models.lenvatinib.experiments.scans import LenvatinibParameterScan
from pkdb_models.models.lenvatinib.experiments.studies import (
    NCT00784303,
    NCT02702388,
    PMDA2015,
    Backes2021,
    Dubbelman2015,
    Finn2021,
    Finn2024,
    Hayato2018,
    Hong2015a,
    Ikeda2016,
    Ikeda2017,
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
    Yamashita2020,
)

EXPERIMENTS: dict[str, list[type[SimulationExperiment]]] = {
    "studies": [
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
        Finn2024,
        Hayato2018,
        Ikeda2017,
        NCT00784303,
        NCT02702388,
        Yamashita2020,
    ],
    "genotype": [
        Li2020a,
    ],
    "ddi": [
        Shumaker2015a,
    ],
    "pd": [
        Finn2021,
        Robinson2016,
        Tahara2017,
    ],
    # the tumour: thyroid cancer and hepatocellular carcinoma
    "tumor": [
        Robinson2016,
        Tahara2017,
        Hayato2018,
        NCT00784303,
        NCT02702388,
        Finn2024,
        Ikeda2017,
        Yamashita2020,
    ],
    "misc": [
        DoseDependencyExperiment,
        PKParametersExperiment,
    ],
    "scans": [
        LenvatinibParameterScan,
    ],
    # the figures of the results of the manuscript
    "manuscript": [
        Fig2DoseDependency,
        Fig3BodyWeight,
        Fig4FoodEffect,
        Fig5Impairment,
        Fig6Interactions,
        Fig7Thyroid,
        Fig8Hcc,
    ],
}
EXPERIMENTS["all"] = (
    EXPERIMENTS["studies"]
    + EXPERIMENTS["misc"]
    + EXPERIMENTS["scans"]
    + EXPERIMENTS["manuscript"]
)


if __name__ == "__main__":
    MODEL.run_simulation_experiments(EXPERIMENTS["all"], MODEL.simulation_dir / "all")
