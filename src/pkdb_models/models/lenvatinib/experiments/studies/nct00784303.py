"""Simulation experiment of the study NCT00784303."""

from typing import ClassVar, override

import numpy as np
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot
from sbmlsim.simulation import Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments import tumor_charts
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
    sd_from_range,
    sd_from_se,
)


class NCT00784303(LenvatinibSimulationExperiment):
    """Simulation experiment of NCT00784303 (Study 201).

    The phase 2 Study 201 of lenvatinib in advanced thyroid cancer, the
    results of ClinicalTrials.gov: the mean change of serum thyroglobulin of
    the patients with differentiated thyroid cancer from baseline per cycle of
    4 weeks with its SD (Outcome Measure 5, 52 patients at
    baseline, to week 72), and the AUC of lenvatinib over a day at steady state
    of the population PK of the patients with differentiated and with
    medullary thyroid cancer on 24 mg once daily (Outcome Measure 2, the
    medians and the ranges of the individual predictions). The first patients
    started on 10 mg twice daily, the later ones on 24 mg once daily; the
    simulation is 24 mg once daily, at the reference individual of the male
    build (the groups are mixed, 58 % and 63 % men), without the dose
    reductions of the trial. The calcitonin of the patients with medullary
    thyroid cancer (Outcome Measure 6) is not a readout of the model.
    """

    cancer = True

    #: the daily dose [mg]
    dose = 24.0
    #: the weeks of the simulation, the last measurement of thyroglobulin
    weeks = 72
    #: the day of the AUC at steady state, the end of the first cycle
    day_auc = 28
    #: the groups of the AUC and their labels
    auc_groups: ClassVar[dict[str, str]] = {
        "DTC": "201 DTC\n24 mg",
        "MTC": "201 MTC\n24 mg",
    }

    @override
    def simulations(self) -> dict[str, Simulation]:
        return {"LEN24": self.daily_simulation(self.dose, 7 * self.weeks)}

    @classmethod
    def draw_tg(
        cls, experiment: LenvatinibSimulationExperiment, plot: ChartPlot
    ) -> None:
        """Draw the mean change of thyroglobulin with its SD."""
        df = experiment.load_dataframe("TabOM5", study=cls.__name__)
        df = df[df["time"].notna()].sort_values("time")
        sd = df["sd"].to_numpy(dtype=float)
        sd = np.where(np.isfinite(sd), sd, sd_from_se(df["se"], df["count"]))
        sd = np.nan_to_num(sd)
        mean = df["mean"].to_numpy(dtype=float)
        weeks = experiment.Q_(df["time"].to_numpy(dtype=float), "day").to("week")
        plot.curve(
            weeks.magnitude,
            mean,
            # a change from baseline does not fall below -100 %
            yerr=(np.minimum(sd, mean + 100.0), sd),
            error_cap=3.0,
            error_width=1.0,
            line="none",
            marker="square",
            size=6.0,
            color="tab:gray",
            marker_edge="black",
            label=experiment.with_n("Study 201 (mean, SD)", df["count"]),
        )

    @classmethod
    def auc_data(
        cls, experiment: LenvatinibSimulationExperiment
    ) -> list[tuple[str, float, float]]:
        """Get the AUC at steady state [nM*hr]: label, median and SD.

        The SD of the patients is estimated from the range of the median
        (`sd_from_range`).
        """
        df = experiment.load_dataframe("TabOM2", study=cls.__name__)
        rows = []
        for group, label in cls.auc_groups.items():
            row = df[df["group"] == group].iloc[0]
            sd = sd_from_range(row["min"], row["max"], row["count"])
            median, sd = experiment.lvn_molar(
                [float(row["median"]), float(sd)], str(row["unit"]), "nM*hr"
            )
            rows.append((label, float(median), float(sd)))
        return rows

    @override
    def charts(self) -> dict[str, Chart]:
        chart = self.new_chart(1, 2)
        plot = chart.plot(
            0,
            0,
            title="thyroglobulin, Study 201",
            x=self.time_axis(self.weeks, 12, unit="week"),
            y=ChartAxis(label="Tg change [%]", min=-100.0, max=100.0),
            legend=True,
            legend_loc="upper right",
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        self.band_curve(
            plot, "LEN24", "PD__Tg_relchange", unit="percent", label="24 mg/day"
        )
        self.draw_tg(self, plot)

        rows = self.auc_data(self)
        plot = chart.plot(
            0,
            1,
            title="AUC at steady state, Study 201",
            x=ChartAxis(
                label="",
                min=0.4,
                max=len(rows) + 0.6,
                ticks=[k + 1.0 for k in range(len(rows))],
                tick_labels=[row[0] for row in rows],
            ),
            y=ChartAxis(label="AUC lenvatinib [nM·h]", min=0.0, max=24000.0),
            legend=True,
            legend_loc="upper right",
        )
        auc = self.auc_day_draws("LEN24", self.day_auc)
        for k, (_, median, sd) in enumerate(rows):
            tumor_charts.summary_point(
                plot,
                k + 1.0,
                median,
                sd,
                label="Study 201 (median, SD)" if k == 0 else None,
            )
            self.level_draws(plot, k + 1.0, auc, label="simulation" if k == 0 else None)
        return {"FigTumor": chart}


if __name__ == "__main__":
    MODEL.run_experiments(NCT00784303, output_dir=NCT00784303.__name__)
