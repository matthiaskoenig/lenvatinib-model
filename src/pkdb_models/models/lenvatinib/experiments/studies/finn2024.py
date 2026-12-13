"""Simulation experiment of the study Finn2024."""

from typing import ClassVar, override

import numpy as np
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot, LineType
from sbmlsim.simulation import Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments import tumor_charts
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)


class Finn2024(LenvatinibSimulationExperiment):
    """Simulation experiment of Finn2024.

    The tumour response of the patients with an objective response of the
    lenvatinib arm of the REFLECT trial (phase III, unresectable
    hepatocellular carcinoma, 8 mg once daily below 60 kg and 12 mg from
    60 kg): the change of the sum of the target lesion diameters (SLD) of
    every responder over the time of the treatment by RECIST 1.1 (90
    patients, Figure 2A) and by mRECIST (194 patients, Figure 2B), and their
    maximal reduction (Figures 1A and 1B, waterfalls; blue complete, green
    partial response). A prediction: the tumour of the model is fitted to
    differentiated thyroid cancer (fit TUMOR). The patients are of Child-Pugh
    class A, simulated as a mild cirrhosis, and mostly men (male build); the
    arms are those of Finn2021, 8 mg at 60 kg and 12 mg at 75 kg, over the
    152 weeks of Figure 2. The responders are a selection of the best
    responses, so the data lie below the typical patient.
    """

    cancer = True

    #: the daily doses of the arms [mg] and their lines
    doses: ClassVar[dict[str, float]] = {"LVN12": 12.0, "LVN8": 8.0}
    lines: ClassVar[dict[str, LineType]] = {"LVN12": "solid", "LVN8": "dashed"}
    #: the weeks of the simulations, the last week of Figure 2
    weeks = 152
    #: the assessments: the spider plot, the waterfall and the title
    assessments: ClassVar[dict[str, tuple[str, str]]] = {
        "RECIST 1.1": ("Fig2A", "Fig1A"),
        "mRECIST": ("Fig2B", "Fig1B"),
    }

    @override
    def simulations(self) -> dict[str, Simulation]:
        return {
            arm: self.daily_simulation(
                dose,
                7 * self.weeks,
                self.hcc_changes(self.hcc_bodyweights[dose]),
            )
            for arm, dose in self.doses.items()
        }

    @classmethod
    def draw_spider(
        cls,
        experiment: LenvatinibSimulationExperiment,
        plot: ChartPlot,
        fig_id: str,
        *,
        legend: str | None = None,
    ) -> None:
        """Draw the change of the SLD of every responder over the weeks.

        With a legend group `legend` the responders and their means are one
        entry (a tuple of the plot), two entries without.
        """
        df = experiment.load_dataframe(fig_id, study=cls.__name__)
        n = df["individual"].nunique()
        if legend is None:
            tumor_charts.spider(
                plot, df, label=experiment.with_n("Finn2024 responders", n)
            )
            tumor_charts.mean_sd(
                plot,
                tumor_charts.binned_mean_sd(df),
                label=experiment.with_n("Finn2024 mean, SD", n),
            )
            return
        tumor_charts.spider(plot, df, legend=legend)
        tumor_charts.mean_sd(
            plot,
            tumor_charts.binned_mean_sd(df),
            label=experiment.with_n("Finn2024, mean, SD", n),
            legend=legend,
        )

    @classmethod
    def draw_waterfall(
        cls, experiment: LenvatinibSimulationExperiment, plot: ChartPlot, fig_id: str
    ) -> float:
        """Draw the maximal reduction of the responders, blue complete response.

        Returns:
            The end of the axis of the patients.
        """
        return tumor_charts.waterfall(plot, *cls.waterfall_data(experiment, fig_id))

    @classmethod
    def waterfall_data(
        cls, experiment: LenvatinibSimulationExperiment, fig_id: str
    ) -> tuple[np.ndarray, list[str]]:
        """Get the maximal change of every patient of a waterfall and its color."""
        df = experiment.load_dataframe(fig_id, study=cls.__name__)
        responses = [
            "complete response" if group.endswith("_CR") else "partial response"
            for group in df["group"]
        ]
        return tumor_charts.waterfall_values(df, responses)

    def draw_arms(self, plot: ChartPlot, *, maxima: float | None = None) -> None:
        """Draw the SLD of the arms, or their maximal change as lines to `maxima` patients."""
        for arm, line in self.lines.items():
            if maxima is not None:
                self.minimum_rule(plot, arm, xmax=maxima, line=line)
            else:
                self.band_curve(
                    plot,
                    arm,
                    "PD__SLD_relchange",
                    unit="percent",
                    line=line,
                    label=f"{self.doses[arm]:g} mg/day",
                )

    @override
    def charts(self) -> dict[str, Chart]:
        chart = self.new_chart(2, 2)
        for column, (title, (spider, waterfall)) in enumerate(self.assessments.items()):
            plot = chart.plot(
                0,
                column,
                title=f"responders {title}",
                x=self.time_axis(self.weeks, 24, unit="week"),
                y=ChartAxis(label="SLD change [%]", min=-100.0, max=60.0),
                legend=column == 0,
                legend_loc="upper right",
            )
            self.draw_spider(self, plot, spider)
            self.draw_arms(plot)
            plot = chart.plot(
                1,
                column,
                title=f"maximal reduction {title}",
                x=ChartAxis(label="patients", min=0.0),
                y=ChartAxis(label="maximal SLD change [%]", min=-100.0, max=40.0),
            )
            patients = self.draw_waterfall(self, plot, waterfall)
            self.draw_arms(plot, maxima=patients)
        return {"FigTumor": chart}


if __name__ == "__main__":
    MODEL.run_experiments(Finn2024, output_dir=Finn2024.__name__)
