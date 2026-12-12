"""Simulation experiment of the study Yamashita2020."""

from typing import ClassVar, override

import numpy as np
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments import tumor_charts
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)
from pkdb_models.models.lenvatinib.experiments.studies.finn2024 import Finn2024


class Yamashita2020(Finn2024):
    """Simulation experiment of Yamashita2020.

    The Japanese patients of the REFLECT trial (unresectable hepatocellular
    carcinoma, lenvatinib 8 mg once daily below 60 kg and 12 mg from 60 kg,
    40 and 41 patients, against sorafenib): the maximal change of the sum of
    the target lesion diameters of every patient of the lenvatinib arm by
    mRECIST, assessed by the investigators (Figure 2A) and by the masked
    independent imaging review (Figure 2C), colored by the best overall
    response of the patient. The sorafenib arm (Figures 2B and 2D) is not a
    treatment of the model. The simulations are those of Finn2024 (8 mg at
    60 kg, 12 mg at 75 kg, Child-Pugh class A as a mild cirrhosis, the male
    build, 81 % men), a prediction of the tumour fitted to differentiated
    thyroid cancer, over 152 weeks.
    """

    cancer = True

    #: the waterfalls of the lenvatinib arm by the assessment
    waterfalls: ClassVar[dict[str, str]] = {
        "investigator": "Fig2A",
        "masked review": "Fig2C",
    }

    @classmethod
    def draw_waterfall(
        cls, experiment: LenvatinibSimulationExperiment, plot: ChartPlot, fig_id: str
    ) -> float:
        """Draw the maximal change of the patients colored by their best response.

        Returns:
            The end of the axis of the patients.
        """
        return tumor_charts.waterfall(plot, *cls.waterfall_data(experiment, fig_id))

    @override
    @classmethod
    def waterfall_data(
        cls, experiment: LenvatinibSimulationExperiment, fig_id: str
    ) -> tuple[np.ndarray, list[str]]:
        """Get the maximal change of every patient of a waterfall and its color."""
        df = experiment.load_dataframe(fig_id, study=cls.__name__)
        return tumor_charts.waterfall_of_comments(df)

    @override
    def charts(self) -> dict[str, Chart]:
        chart = self.new_chart(1, 2)
        for column, (title, fig_id) in enumerate(self.waterfalls.items()):
            plot = chart.plot(
                0,
                column,
                title=f"mRECIST, {title}",
                x=ChartAxis(label="patients", min=0.0),
                y=ChartAxis(label="maximal SLD change [%]", min=-100.0, max=60.0),
            )
            patients = self.draw_waterfall(self, plot, fig_id)
            self.draw_arms(plot, maxima=patients)
        return {"FigTumor": chart}


if __name__ == "__main__":
    MODEL.run_experiments(Yamashita2020, output_dir=Yamashita2020.__name__)
