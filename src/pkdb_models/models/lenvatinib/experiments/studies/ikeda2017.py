"""Simulation experiment of the study Ikeda2017."""

from typing import ClassVar, override

import numpy as np
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot
from sbmlsim.simulation import Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments import tumor_charts
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
    sd_from_range,
)


class Ikeda2017(LenvatinibSimulationExperiment):
    """Simulation experiment of Ikeda2017.

    The phase 2 Study 202 of lenvatinib 12 mg once daily in advanced
    hepatocellular carcinoma of Child-Pugh class A (Japan and Korea, 46
    patients, 33 men): the trough concentration of lenvatinib on day 15 of
    cycle 1 of the patients with an early modification of the dose (22
    patients, median body weight 54.1 kg) and without (24 patients, 67.6 kg)
    as the median and the range (Figure 3B), and the maximal change of the sum
    of the target lesion diameters of every evaluable patient by the best
    response, partial response, stable and progressive disease and not
    evaluable (Figure 2A). The simulations are 12 mg once daily in a mild
    cirrhosis at the median body weight of each group on the male build, the
    trough before the dose of day 15 a validation of the PK in hepatocellular
    carcinoma, the maximal change over 152 weeks a prediction of the tumour
    fitted to differentiated thyroid cancer.
    """

    cancer = True

    #: the daily dose [mg]
    dose = 12.0
    #: the groups by the early modification of the dose: the median body
    #: weight [kg], the position and the label
    groups: ClassVar[dict[str, tuple[float, float, str]]] = {
        "early_DM": (54.1, 1.0, "early dose\nmodification"),
        "no_early_DM": (67.6, 2.0, "no early\nmodification"),
    }
    #: the days to the trough of day 15
    day_trough = 14
    #: the weeks of the simulations
    weeks = 152

    @override
    def simulations(self) -> dict[str, Simulation]:
        return {
            group: self.daily_simulation(
                self.dose, 7 * self.weeks, self.hcc_changes(bodyweight)
            )
            for group, (bodyweight, _, _) in self.groups.items()
        }

    @classmethod
    def trough_data(
        cls, experiment: LenvatinibSimulationExperiment
    ) -> dict[str, tuple[float, float]]:
        """Get the trough [nM] by the group: the median and the SD.

        The SD of the patients is estimated from the range of the median
        (`sd_from_range`).
        """
        df = experiment.load_dataframe("Fig3B", study=cls.__name__)
        data: dict[str, tuple[float, float]] = {}
        for group in cls.groups:
            row = df[df["group"] == group].iloc[0]
            sd = sd_from_range(row["min"], row["max"], row["count"])
            median, sd = experiment.lvn_molar(
                [float(row["median"]), float(sd)], str(row["unit"]), "nM"
            )
            data[group] = (float(median), float(sd))
        return data

    @classmethod
    def draw_waterfall(
        cls, experiment: LenvatinibSimulationExperiment, plot: ChartPlot
    ) -> float:
        """Draw the maximal change of the patients by their best response.

        Returns:
            The end of the axis of the patients.
        """
        return tumor_charts.waterfall(plot, *cls.waterfall_data(experiment))

    @classmethod
    def waterfall_data(
        cls, experiment: LenvatinibSimulationExperiment
    ) -> tuple[np.ndarray, list[str]]:
        """Get the maximal change of every patient of the waterfall and its color."""
        df = experiment.load_dataframe("Fig2A", study=cls.__name__)
        responses = [tumor_charts.RESPONSE_GROUPS.get(g) for g in df["group"]]
        return tumor_charts.waterfall_values(df, responses)

    @classmethod
    def trough_axis(cls) -> ChartAxis:
        """Get the axis of the groups of the trough."""
        return ChartAxis(
            label="",
            min=0.4,
            max=2.6,
            ticks=[x for _, x, _ in cls.groups.values()],
            tick_labels=[label for _, _, label in cls.groups.values()],
        )

    @override
    def charts(self) -> dict[str, Chart]:
        chart = self.new_chart(1, 2)
        plot = chart.plot(
            0,
            0,
            title="trough lenvatinib day 15",
            x=self.trough_axis(),
            y=ChartAxis(label="trough lenvatinib [nM]", min=0.0, max=420.0),
            legend=True,
            legend_loc="upper right",
        )
        for k, (group, (median, sd)) in enumerate(self.trough_data(self).items()):
            x = self.groups[group][1]
            tumor_charts.summary_point(
                plot,
                x,
                median,
                sd,
                label="Ikeda2017 (median, SD)" if k == 0 else None,
            )
            self.level_draws(
                plot,
                x,
                self.trough_draws(group, self.day_trough),
                sid="Carm_lvn",
                label="12 mg/day" if k == 0 else None,
            )

        plot = chart.plot(
            0,
            1,
            title="maximal change",
            x=ChartAxis(label="patients", min=0.0),
            y=ChartAxis(label="maximal SLD change [%]", min=-100.0, max=60.0),
        )
        patients = self.draw_waterfall(self, plot)
        for group in self.groups:
            self.minimum_rule(plot, group, xmax=patients)
        return {"FigTumor": chart}


if __name__ == "__main__":
    MODEL.run_experiments(Ikeda2017, output_dir=Ikeda2017.__name__)
