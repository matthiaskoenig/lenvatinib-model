"""Simulation experiment of the study NCT02702388."""

from typing import ClassVar, override

from sbmlsim.plot.chart import Chart, ChartAxis
from sbmlsim.simulation import Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments import tumor_charts
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)


class NCT02702388(LenvatinibSimulationExperiment):
    """Simulation experiment of NCT02702388 (Study 211).

    The phase 2 Study 211 of a starting dose of 18 mg against 24 mg of
    lenvatinib once daily in radioiodine-refractory differentiated thyroid
    cancer, the results of ClinicalTrials.gov: the AUC of lenvatinib over a
    day and its apparent clearance CL/F of the population PK of the arm of
    18 mg (Outcome Measures 10 and 9, the means and standard deviations of the
    individual predictions of 73 patients, sparse samples of cycles 1 and 2).
    The simulation is 18 mg once daily to the end of the first cycle at the
    reference individual of the male build (the arm is mixed, 48 % men); the
    CL/F of the simulation is the dose over the AUC of a day at steady state.
    """

    cancer = True

    #: the daily doses of the arms [mg]
    doses: ClassVar[dict[str, float]] = {"LEN18": 18.0}
    #: the day of the AUC at steady state, the end of the first cycle
    day_auc = 28
    #: the groups of the data by the arm
    groups: ClassVar[dict[str, str]] = {"LEN18": "G18"}
    labels_auc: ClassVar[dict[str, str]] = {"LEN18": "211 DTC\n18 mg"}

    @override
    def simulations(self) -> dict[str, Simulation]:
        return {
            arm: self.daily_simulation(dose, self.day_auc)
            for arm, dose in self.doses.items()
        }

    @classmethod
    def auc_data(
        cls, experiment: LenvatinibSimulationExperiment
    ) -> list[tuple[str, float, float]]:
        """Get the AUC at steady state [nM*hr]: label, mean and SD."""
        rows = []
        for label, mean, sd in cls._mean_sd(experiment, "TabOM10"):
            mean_nm, sd_nm = experiment.lvn_molar([mean, sd], "ng*hr/ml", "nM*hr")
            rows.append((label, float(mean_nm), float(sd_nm)))
        return rows

    @classmethod
    def clearance_data(
        cls, experiment: LenvatinibSimulationExperiment
    ) -> list[tuple[str, float, float]]:
        """Get CL/F [l/hr]: label, mean and SD."""
        return cls._mean_sd(experiment, "TabOM9")

    @classmethod
    def _mean_sd(
        cls, experiment: LenvatinibSimulationExperiment, table: str
    ) -> list[tuple[str, float, float]]:
        df = experiment.load_dataframe(table, study=cls.__name__)
        rows = []
        for arm, group in cls.groups.items():
            row = df[df["group"] == group].iloc[0]
            rows.append((cls.labels_auc[arm], float(row["mean"]), float(row["sd"])))
        return rows

    @override
    def charts(self) -> dict[str, Chart]:
        chart = self.new_chart(1, 2)
        for column, (rows, title, unit, maximum) in enumerate(
            (
                (self.auc_data(self), "AUC", "nM·h", 24000.0),
                (self.clearance_data(self), "CL/F", "l/h", 15.0),
            )
        ):
            plot = chart.plot(
                0,
                column,
                title=f"{title} at steady state, Study 211",
                x=ChartAxis(
                    label="",
                    min=0.4,
                    max=len(rows) + 0.6,
                    ticks=[k + 1.0 for k in range(len(rows))],
                    tick_labels=[row[0] for row in rows],
                ),
                y=ChartAxis(label=f"{title} lenvatinib [{unit}]", min=0.0, max=maximum),
                legend=column == 0,
                legend_loc="upper right",
            )
            for k, ((_, mean, sd), arm) in enumerate(
                zip(rows, self.doses, strict=True)
            ):
                auc = self.auc_day_draws(arm, self.day_auc)
                values = auc if column == 0 else 1000.0 * self.doses[arm] / auc
                tumor_charts.summary_point(
                    plot,
                    k + 1.0,
                    mean,
                    sd,
                    label="Study 211 (mean, SD)" if k == 0 else None,
                )
                self.level_draws(
                    plot, k + 1.0, values, label="simulation" if k == 0 else None
                )
        return {"FigPK": chart}


if __name__ == "__main__":
    MODEL.run_experiments(NCT02702388, output_dir=NCT02702388.__name__)
