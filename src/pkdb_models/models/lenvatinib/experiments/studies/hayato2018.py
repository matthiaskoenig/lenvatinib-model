"""Simulation experiment of the study Hayato2018."""

from typing import ClassVar, override

from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot, LineType
from sbmlsim.simulation import Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)


class Hayato2018(LenvatinibSimulationExperiment):
    """Simulation experiment of Hayato2018.

    The tumour size of the SELECT trial (radioiodine-refractory differentiated
    thyroid cancer, lenvatinib 24 mg once daily against placebo): the smallest
    and the largest sum of the target lesion diameters [mm] of the patients of
    each arm at baseline and every 8 weeks to week 48 (Figures 1A and 1B, 248
    patients of lenvatinib, 127 of placebo with measurements). The model gives
    the tumour relative to its baseline (`PD__SLD_ratio`); the simulations are
    the fitted tumour (fit TUMOR) of the smallest and of the largest tumour at
    baseline, the baseline times the ratio, at the reference individual of the
    male build (the arms are mixed), without the dose reductions of the trial.
    """

    cancer = True

    #: the daily doses of the arms [mg]
    doses: ClassVar[dict[str, float]] = {"LEN24": 24.0, "PBO": 0.0}
    #: the figures of the arms
    sources: ClassVar[dict[str, str]] = {"LEN24": "Fig1A", "PBO": "Fig1B"}
    titles: ClassVar[dict[str, str]] = {"LEN24": "lenvatinib", "PBO": "placebo"}
    #: the weeks of the simulations
    weeks = 48

    @override
    def simulations(self) -> dict[str, Simulation]:
        return {
            arm: self.daily_simulation(dose, 7 * self.weeks)
            for arm, dose in self.doses.items()
        }

    #: the patients of the figures: the largest and the smallest SLD of the
    #: arm at every visit, the column of the data, its color and its marker
    extremes: ClassVar[dict[str, tuple[str, str, str]]] = {
        "largest": ("max", "black", "square"),
        "smallest": ("min", "tab:gray", "square"),
    }

    @classmethod
    def draw(
        cls,
        experiment: LenvatinibSimulationExperiment,
        plot: ChartPlot,
        arm: str,
        simulation: str,
        *,
        color: str | None = None,
        line: LineType = "solid",
        fill: str | None = None,
        legend: str | None = None,
    ) -> None:
        """Draw the largest and the smallest SLD of an arm with their simulations.

        The figures of Hayato2018 draw the SLD of every patient at every
        visit; the curation keeps the largest and the smallest of them. Each
        is drawn as a marker over the visits (no error bar: the values are
        of single patients) with the simulation of the fitted tumour from
        the same SLD at baseline in the same color.

        Args:
            experiment: the experiment which ran the simulation, this one or
                a figure of the manuscript.
            plot: the panel.
            arm: the arm of the data.
            simulation: the key of the simulation in `experiment`.
            color: one color of both patients of the arm and their
                simulations, which are then one entry of the legend (the
                legend group `legend`, the arm, a tuple of the plot), the
                colors of `extremes` without.
            line: the line of the simulations.
            fill: the fill of the markers, their color without.
            legend: the legend group of one color, the arm without.
        """
        df = experiment.load_dataframe(cls.sources[arm], study=cls.__name__)
        df = df[df["time"].notna()].sort_values("time")
        weeks = df["time"].to_numpy(dtype=float)
        group = (legend or arm) if color is not None else None
        for k, (name, (column, own_color, marker)) in enumerate(cls.extremes.items()):
            values = df[column].to_numpy(dtype=float)
            baseline = float(values[0])
            drawn = color or own_color
            experiment.band_curve(
                plot,
                simulation,
                "PD__SLD_ratio",
                unit="dimensionless",
                color=drawn,
                line=line,
                end=cls.weeks,
                transform=lambda y, b=baseline: b * y,
                label=None if group else f"simulation, {baseline:g} mm at baseline",
                legend=group,
            )
            plot.curve(
                weeks,
                values,
                line="none",
                marker=marker,
                size=7.0,
                color=drawn,
                marker_fill=fill or drawn,
                marker_edge=drawn if fill == "white" else "black",
                label=(
                    experiment.with_n(cls.titles[arm], len(cls.extremes))
                    if k == 0
                    else None
                )
                if group
                else experiment.with_n(f"{name} patient", 1),
                legend=group,
            )

    @override
    def charts(self) -> dict[str, Chart]:
        chart = self.new_chart(1, 2)
        for column, arm in enumerate(self.doses):
            plot = chart.plot(
                0,
                column,
                title=f"largest and smallest SLD, {self.titles[arm]}",
                x=self.time_axis(self.weeks, 8, unit="week"),
                y=ChartAxis(label="SLD [mm]", scale="log", min=0.1, max=1000.0),
                legend=True,
                legend_loc="lower left",
            )
            self.draw(self, plot, arm, arm)
        return {"FigTumor": chart}


if __name__ == "__main__":
    MODEL.run_experiments(Hayato2018, output_dir=Hayato2018.__name__)
