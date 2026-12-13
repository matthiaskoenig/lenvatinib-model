"""The base of the figures of the manuscript: studies and scans in one experiment.

A figure of the manuscript combines the simulations of several studies with
the scans of the model (`LenvatinibParameterScan`) in one chart of sbmlsim. Its
experiment is a composite: it creates the experiments of its studies
(`studies`) and takes their datasets and simulations under the name of the
study (`<study>__<key>`, e.g. the simulation `Shumaker2015__mild` and its task
`task_Shumaker2015__mild`), so the protocols of a study are written once, in
its experiment, and every simulation runs on the build of the sex of its study
(`sex_of`). The scans are those of `scan_map`, a part of the scans of
`LenvatinibParameterScan` or variants of them, and the figure draws their
timecourses and pharmacokinetic parameters with the methods of that class. The
composite has no fit mappings, so the fits and the assessment of the
credibility see every study once.

The figures draw the simulations as lines (in a run over the draws of the
fitted parameters, `run_simulation ... --uncertainty`, the median with the band
of the quantiles) and the data of the studies as markers with their SD as the error bar (the
SD of the patients where the study reports it, else estimated from the
standard error or the confidence interval of the mean, the quartiles or the
range of the median and the number of patients, see `data_points`).
"""

import logging
from collections.abc import Mapping, Sequence
from functools import cached_property
from pathlib import Path
from typing import Any, ClassVar, Literal, NamedTuple, override

import libsbml
import numpy as np
import pandas as pd
from pkpdsim.sex import Sex
from sbmlsim.data import DataSet
from sbmlsim.model import AbstractModel
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot, FillStyle, LineType
from sbmlsim.result import ScanResult
from sbmlsim.result.scan import point_band, point_timecourse
from sbmlsim.simulation import Dimension, Scan, Simulation
from sbmlsim.simulator import OnError

from pkdb_models.models.lenvatinib.experiments import sensitivity
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    CANCER_SEVERITY,
    PREDICTIVE_ALPHA,
    LenvatinibSimulationExperiment,
    sd_from_range,
    sd_from_se,
)
from pkdb_models.models.lenvatinib.experiments.manuscript.reported import Value
from pkdb_models.models.lenvatinib.experiments.scans.scan_parameters import (
    LenvatinibParameterScan,
    ScanSpec,
)
from pkdb_models.models.lenvatinib.experiments.studies import Finn2021

logger = logging.getLogger(__name__)

#: the key of the scan of the grid of the drug sensitivity and its dimension
GRID = "grid"
#: the size of the markers of the figures, of the data and of the predictions
MARKER_SIZE = 7.0
#: the size of the markers of a curve of many points, the patients of a study
MARKER_SIZE_PATIENTS = 4.0
#: the points from which a curve is one of many patients
PATIENT_POINTS = 30
#: the width of the black edge of the colored markers
MARKER_EDGE_WIDTH = 0.5
#: the black of the edges of the markers in a spec of `figure/1`
BLACK = "#000000"
GRID_DIMENSION = "dim_sensitivity"
#: the separator of the name of a study and the key of its simulation or data
SEPARATOR = "__"
#: the data of the distributions of the drug sensitivity of the tumour
#: (`sensitivity`), which their fits take besides the adopted fits of the
#: model: the waterfalls of the patients by the study and the table
DISTRIBUTION_TRAINING: frozenset[tuple[str, str]] = frozenset(
    {
        ("Robinson2016", "Fig3B"),
        ("Ikeda2017", "Fig2A"),
        ("Yamashita2020", "Fig2C"),
        ("Finn2024", "Fig1B"),
    }
)
#: the tags of the titles of the panels with data: fitted, validation, both
DATA_TAGS: dict[frozenset[str], str] = {
    frozenset({"fit"}): "fit",
    frozenset({"validation"}): "validation",
    frozenset({"fit", "validation"}): "fit + validation",
}

#: the time points of a band in a window of a simulation, see `simulation_curve`
WINDOW_POINTS = 400
#: the scan of the dose of the figures: the doses of the studies from the
#: lowest of Yamada2011 on a logarithmic colormap, which colors every dose of
#: the figures
DOSE_SCAN: ScanSpec = {
    **LenvatinibParameterScan.scan_map["dose_scan"],
    "range": np.array([0.5, 1, 2, 4, 6, 9, 13, 16, 20, 24, 32]),
    "scale": "log",
    "ticks": {0.5: "0.5", 2.0: "2", 8.0: "8", 24.0: "24"},
}

#: the days of the daily dosing of the REFLECT trial (Finn2021) the figures
#: simulate, to its last measurement of the biomarkers
DAYS = Finn2021.days
#: the time points of the daily doses over the draws of the fitted parameters
#: [hr], every hour: the output of the integrator of 85 days of 100 draws
#: exhausts the memory
TIMES_UNCERTAINTY: tuple[float, ...] = tuple(float(t) for t in range(24 * DAYS + 1))


#: the weeks of the daily doses of the predictions of the biomarkers and of
#: the tumour of a condition (`pd_scans`)
PD_WEEKS = 52
#: the diseases of the predictions of a condition: the label, the color, the
#: labelled daily dose [mg] and the readout of the response criterion (RECIST
#: 1.1 of DTC measures the whole lesions, mRECIST of HCC the viable tumour)
PD_DISEASES: dict[str, tuple[str, str, float, str]] = {
    "dtc": ("DTC", "tab:blue", 24.0, "PD__SLD_relchange"),
    "hcc": ("HCC", "tab:orange", 12.0, "PD__SLDv_relchange"),
}
#: the biomarkers of the predictions: the variable and its line
BIOMARKERS: tuple[tuple[str, LineType], ...] = (
    ("PD__VEGF_relchange", "solid"),
    ("PD__ANG2_relchange", "dashed"),
    ("PD__FGF19_relchange", "dotted"),
    ("PD__FGF23_relchange", "dashdot"),
)

#: the panels of the predictions of a condition, see `pd_panels`
PD_PANELS: tuple[str, ...] = (
    "biomarkers_dtc",
    "biomarkers_hcc",
    "tumour_dtc",
    "tumour_hcc",
    "maximal",
)


class PDPoint(NamedTuple):
    """A simulated condition of the predictions of the biomarkers and the tumour.

    A point of a scan (`selection` its index) or a simulation of its own
    (`selection` empty), with its value of the condition and its color.
    """

    value: float
    color: str
    simulation: str
    selection: Mapping[str, int]


class ManuscriptFigure(LenvatinibParameterScan):
    """A figure of the manuscript: the simulations of studies and scans with data.

    Subclasses set `studies`, `scan_map` and the key of the figure
    (`figure_id`) and draw it in `chart`.
    """

    #: the studies whose data and simulations the figure draws
    studies: ClassVar[tuple[type[LenvatinibSimulationExperiment], ...]] = ()
    #: the scans of the figure, see `LenvatinibParameterScan.scan_map`
    scan_map: ClassVar[dict[str, ScanSpec]] = {}
    #: the key of the chart, the name of its file
    figure_id: ClassVar[str] = "Fig"
    #: the variables of the simulations, those of every study
    selections = LenvatinibSimulationExperiment.selections

    #: the color of the data of a study and of its simulation
    data_marker_size = MARKER_SIZE
    data_edge_width = 1.0
    #: whether the figure computes the PK of its scans (`pk_dfs`)
    pk_of_scans: ClassVar[bool] = True
    error_cap = 3.0

    # --- the composite -------------------------------------------------------
    @cached_property
    def parts(self) -> dict[str, LenvatinibSimulationExperiment]:
        """Get the experiments of the studies by their name, created once.

        They share the models, the data paths, the unit registry and the
        settings of this experiment, so the doses of a study after the first
        (`add_doses`) are added in the units of the loaded models.
        """
        parts: dict[str, LenvatinibSimulationExperiment] = {}
        for study in self.studies:
            part = study(
                sid=study.__name__,
                base_path=self.base_path,
                data_path=self.data_path,
                ureg=self.ureg,
                **self.settings,
            )
            part._models = self._models
            parts[study.__name__] = part
        return parts

    @classmethod
    def sex_of(cls, simulation: str) -> Sex:
        """Get the sex of a simulation: the one of its study, else the one of the figure."""
        name, separator, key = simulation.partition(SEPARATOR)
        studies = {study.__name__: study for study in cls.studies}
        if separator and name in studies:
            return studies[name].sex_of(key)
        return super().sex_of(simulation)

    @override
    def models(self) -> dict[str, AbstractModel | Path]:
        """Get the builds of every sex the studies simulate, see `PKPDSimulationExperiment.models`."""
        sexes = dict.fromkeys(
            [
                Sex(self.sex),
                *(Sex(study.sex) for study in self.studies),
                *(Sex(sex) for sex in self.simulation_sexes.values()),
                *(
                    Sex(sex)
                    for study in self.studies
                    for sex in study.simulation_sexes.values()
                ),
            ]
        )
        return {
            self.model_id(sex): AbstractModel(
                source=self.pkpd_model.model_path_of(sex),
                language_type=AbstractModel.LanguageType.SBML,
                changes={},
            )
            for sex in sexes
        }

    @override
    def datasets(self) -> dict[str, DataSet]:
        return {
            f"{name}{SEPARATOR}{key}": dataset
            for name, part in self.parts.items()
            for key, dataset in part.datasets().items()
        }

    @override
    def simulations(self) -> Mapping[str, Scan | Simulation]:
        simulations: dict[str, Scan | Simulation] = dict(super().simulations())
        for name, part in self.parts.items():
            for key, simulation in part.simulations().items():
                simulations[f"{name}{SEPARATOR}{key}"] = simulation
        simulations.update(self.own_simulations())
        return simulations

    def own_simulations(self) -> Mapping[str, Scan | Simulation]:
        """Get the simulations of the figure itself, besides studies and scans."""
        return {}

    @override
    def charts(self) -> dict[str, Chart]:
        if self.pk_of_scans:
            self.pk_dfs = self.calculate_lenvatinib_pk(
                scans=[f"scan_po_{key}" for key in self.scan_map]
            )
        self._data_kinds: dict[str, set[str]] = {}
        self._fitted_elements: set[str] = set()
        chart = self.chart()
        return {self.figure_id: harmonized_markers(lettered(self._tagged(chart)))}

    # --- the training and the validation data --------------------------------
    @cached_property
    def training(self) -> frozenset[tuple[str, str]]:
        """Get the data the fits take: the study and the dataset or table.

        The training mappings of the adopted fits (`metrics_mappings.tsv` of
        their records) by the dataset of their reference, and the waterfalls
        of the distributions of the drug sensitivity of the tumour.
        """
        from pkdb_models.models.lenvatinib.experiments import studies

        keys: set[tuple[str, str]] = set(DISTRIBUTION_TRAINING)
        for fit_id in self.pkpd_model.adopted_ids:
            df = pd.read_csv(
                self.pkpd_model.fits_dir / fit_id / "metrics_mappings.tsv", sep="\t"
            )
            for name, rows in df[df["kind"] == "training"].groupby("experiment"):
                study = getattr(studies, str(name))
                part = self.parts.get(str(name)) or study(
                    sid=str(name),
                    base_path=self.base_path,
                    data_path=self.data_path,
                    ureg=self.ureg,
                    **self.settings,
                )
                mappings = part.fit_mappings()
                for mapping in rows["mapping"]:
                    dataset = mappings[mapping].reference.dset_id
                    if dataset:
                        keys.add((str(name), dataset))
        return frozenset(keys)

    def is_training(self, study: str, dataset: str) -> bool:
        """Get whether a fit takes a dataset (or a table) of a study."""
        return (study, dataset) in self.training

    def mark_data(
        self, plot: ChartPlot, study: str, dataset: str, element: str | None = None
    ) -> None:
        """Register data of a panel as fitted or validation data, for its title tag.

        Args:
            plot: the panel.
            study: the study of the data.
            dataset: the dataset of the study, or the table (`Fig3B`).
            element: the element of the data; the label of a fitted element of
                a panel with both kinds gets `(fit)`.
        """
        fitted = self.is_training(study, dataset)
        self._data_kinds.setdefault(plot.id, set()).add(
            "fit" if fitted else "validation"
        )
        if fitted and element is not None:
            self._fitted_elements.add(element)

    def mark_validation(self, plot: ChartPlot) -> None:
        """Register validation data of a panel which belong to no dataset (reported values)."""
        self._data_kinds.setdefault(plot.id, set()).add("validation")

    def mark_fit(self, plot: ChartPlot, element: str | None = None) -> None:
        """Register fitted data of a panel which belong to no dataset (the patients of a distribution).

        The label of `element` gets `(fit)` in a panel with both kinds.
        """
        self._data_kinds.setdefault(plot.id, set()).add("fit")
        if element is not None:
            self._fitted_elements.add(element)

    def _tagged(self, chart: Chart) -> Chart:
        """Get the chart with the kind of the data in the titles of its panels.

        A panel with data gets `(fit)`, `(validation)` or `(fit + validation)`
        after its title; in a panel with both the labels of the fitted data
        get `(fit)`.
        """
        if not self._data_kinds:
            return chart
        spec = chart.spec()
        for plot in spec["plots"]:
            kinds = self._data_kinds.get(plot["id"])
            if not kinds:
                continue
            tag = DATA_TAGS[frozenset(kinds)]
            title = plot.get("title") or ""
            plot["title"] = f"{title} ({tag})" if title else f"({tag})"
            if len(kinds) == 2:
                for element in plot["elements"]:
                    if element.get("id") in self._fitted_elements and element.get(
                        "label"
                    ):
                        element["label"] = f"{element['label']} (fit)"
        return Chart.from_spec(spec)

    def chart(self) -> Chart:
        """Get the chart of the figure."""
        raise NotImplementedError

    # --- the layout ----------------------------------------------------------
    def y_axis(
        self,
        sid: str,
        *,
        log: bool = False,
        low: float | None = None,
        high: float | None = None,
        label: str | None = None,
    ) -> ChartAxis:
        """Get the axis of a variable, linear from 0 or logarithmic."""
        text = self.axis_text(label or self.labels[sid], self.units[sid])
        if log:
            return ChartAxis(label=text, scale="log", min=low, max=high)
        return ChartAxis(label=text, min=0.0 if low is None else low, max=high)

    # --- the simulations -----------------------------------------------------
    def simulation_curve(
        self,
        plot: ChartPlot,
        simulation: str,
        sid: str,
        *,
        color: str,
        label: str | None = None,
        unit: str | None = None,
        time_unit: str = "hr",
        offset: float = 0.0,
        start: float | None = None,
        end: float | None = None,
        line: LineType = "solid",
        width: float = 2.0,
        legend: str | None = None,
    ) -> np.ndarray:
        """Draw the timecourse of a variable of a simulation, with its band in a run over draws.

        Args:
            plot: the plot.
            simulation: the key of the simulation.
            sid: the variable.
            color: the color of the line.
            label: the label of the line in the legend.
            unit: the unit of the variable, the one of `units` without.
            time_unit: the unit of the time axis.
            offset: the time subtracted from the time of the simulation, in
                `time_unit`, e.g. the time of the last dose.
            start: the first time drawn, in `time_unit` after the offset.
            end: the last time drawn, in `time_unit` after the offset.
            line: the line style.
            width: the width of the line.
            legend: the legend group of the line, e.g. one entry with its data
                (`legend_tuples` of the plot).

        Returns:
            The values drawn (the median in a run over draws).
        """
        target = unit or self.units[sid]
        t, values = self.drawn(simulation, sid, unit=target, time_unit=time_unit)
        t = t - offset
        if self.uncertainty is not None and (start is not None or end is not None):
            # a window of one day of many: the draws on `WINDOW_POINTS` points
            first = float(t[0]) if start is None else max(float(t[0]), start)
            last = float(t[-1]) if end is None else min(float(t[-1]), end)
            grid = np.linspace(first, last, WINDOW_POINTS)
            values = np.vstack([np.interp(grid, t, row) for row in values])
            t = grid
        shown = np.full(t.shape, True)
        if start is not None:
            shown &= t >= start
        if end is not None:
            shown &= t <= end
        t, values = t[shown], values[:, shown]
        y = np.nanmedian(values, axis=0)
        if self.uncertainty is not None:
            noisy = self.predictive(values, sid, target)
            if noisy is not None:
                plot.band(
                    t,
                    *self.quantiles(noisy),
                    color=color,
                    fill_opacity=PREDICTIVE_ALPHA,
                    line="none",
                )
            plot.band(
                t,
                *self.quantiles(values),
                color=color,
                fill_opacity=self.band_alpha,
                line="none",
            )
        plot.curve(
            t, y, color=color, width=width, line=line, label=label, legend=legend
        )
        return y

    def mixture_curve(
        self,
        plot: ChartPlot,
        simulations: Mapping[str, float],
        sid: str,
        *,
        color: str,
        end: float,
        label: str | None = None,
        unit: str | None = None,
        time_unit: str = "hr",
        line: LineType = "solid",
        width: float = 2.0,
    ) -> None:
        """Draw the mean of the timecourses of a mixed group, with its band.

        A group of subjects in different states (the fasted and the fed
        subjects of a genotype of Li2020a) has the mean profile of its states
        weighted by their share; in a run over draws the profiles of one draw
        are mixed, then the quantiles are taken.

        Args:
            plot: the plot.
            simulations: the share of every state by the key of its simulation.
            sid: the variable.
            color: the color of the line.
            end: the last time drawn, in `time_unit`.
            label: the label of the line in the legend.
            unit: the unit of the variable, the one of `units` without.
            time_unit: the unit of the time axis.
            line: the line style.
            width: the width of the line.
        """
        results = [self.results[f"task_{key}"] for key in simulations]
        units = results[0].units
        to_result = self.Q_(1.0, time_unit).to(units["time"]).magnitude
        grid = np.linspace(0.0, end * to_result, WINDOW_POINTS)
        run = self.uncertainty

        def draws(res: ScanResult) -> np.ndarray:
            drawn = run is not None and run.id in res.ds.dims
            count = res.ds.sizes[run.id] if drawn else 1
            rows = []
            for draw in range(count):
                t, v = point_timecourse(res, sid, **({run.id: draw} if drawn else {}))
                finite = t.size and np.all(np.isfinite(v))
                rows.append(
                    np.interp(grid, t, v, left=np.nan, right=np.nan)
                    if finite
                    else np.full(grid.shape, np.nan)
                )
            return np.vstack(rows)

        total = sum(simulations.values())
        mixed = sum(
            (share / total) * draws(res)
            for res, share in zip(results, simulations.values(), strict=True)
        )
        mixed = np.asarray(mixed)
        t = self.Q_(grid, units["time"]).to(time_unit).magnitude
        target = unit or self.units[sid]

        def convert(v: np.ndarray) -> np.ndarray:
            return self.Q_(v, units[sid]).to(target).magnitude

        if run is None:
            plot.curve(
                t, convert(mixed[0]), color=color, width=width, line=line, label=label
            )
            return
        lower, median, upper = np.nanquantile(
            mixed, [run.quantiles[0], 0.5, run.quantiles[1]], axis=0
        )
        plot.band(
            t,
            convert(lower),
            convert(upper),
            color=color,
            fill_opacity=self.band_alpha,
            line="none",
        )
        plot.curve(t, convert(median), color=color, width=width, line=line, label=label)

    def last_day_mean(self, simulation: str, sid: str, days: int) -> float:
        """Get the mean of a variable over the last of the days of a simulation.

        The median of the draws in a run over them; the mean over the day of a
        concentration times 24 hr is its area over the dosing interval.
        """
        res = self.results[f"task_{simulation}"]
        run = self.uncertainty
        if run is None or run.id not in res.ds.dims:
            time, values = point_timecourse(res, sid)
        else:
            time, _, values, _ = point_band(
                res, sid, across=run.id, quantiles=run.quantiles
            )
        t = self.Q_(time, res.units["time"]).to("hr").magnitude
        last = (t >= 24.0 * (days - 1)) & np.isfinite(values)
        y = self.Q_(values, res.units[sid]).to(self.units[sid]).magnitude
        return float(np.trapezoid(y[last], t[last]) / (t[last][-1] - t[last][0]))

    # --- the data ------------------------------------------------------------
    def data_points(
        self,
        plot: ChartPlot,
        dataset: str,
        *,
        color: str,
        marker: str = "square",
        fill: str | None = None,
        label: str | None = None,
        unit: str = "nM",
        time_unit: str = "hr",
        offset: float = 0.0,
        log: bool = False,
        legend: str | None = None,
    ) -> None:
        """Draw the central values of a dataset with their SD as the error bars.

        The central value is the mean or, in a table of medians, the median.
        Every error bar is the SD of the patients: the reported SD, else the
        SD of the quartiles of a median (`median_sd`, see `with_quartiles`),
        else the SD of the range of a median and the number of patients
        (`sd_from_range`), else the SD of the standard error of the mean and
        the number of patients (`sd_from_se`; a 95 % confidence interval is a
        standard error, see `with_ci`). A table without any of them has no
        error bars.

        Args:
            plot: the plot.
            dataset: the key of the dataset.
            color: the color of the markers and of the error bars.
            marker: the marker.
            fill: the fill of the markers, `color` without.
            label: the label of the data in the legend, with the number of
                subjects.
            unit: the unit of the values.
            time_unit: the unit of the time.
            offset: the time subtracted from the time of the data.
            log: whether the axis is logarithmic: the error bars end above 0.
                A change in percent ends at -100 %.
            legend: the legend group of the data, e.g. one entry with their
                simulation (`legend_tuples` of the plot).
        """
        dset = self._datasets[dataset]
        x = dset.get_quantity("time").to(time_unit).magnitude - offset
        statistic = next(
            (
                column
                for column in ("mean", "median", "value")
                if column in dset.columns
                and np.isfinite(dset[column].to_numpy(dtype=float)).any()
            ),
            "mean",
        )
        y = dset.get_quantity(statistic).to(unit).magnitude

        def in_unit(column: str) -> np.ndarray:
            """Get a column in the unit of the figure, `NaN` for a missing one."""
            if column not in dset.columns:
                return np.full(y.shape, np.nan)
            source = (
                dset.uinfo[column] if column in dset.uinfo else dset.uinfo[statistic]
            )
            return np.asarray(
                self.Q_(dset[column].to_numpy(dtype=float), source).to(unit).magnitude
            )

        count = (
            dset["count"].to_numpy(dtype=float)
            if "count" in dset.columns
            else np.full(y.shape, np.nan)
        )
        sd = in_unit("mean_sd")
        if statistic == "median":
            for estimate in (
                in_unit("median_sd"),
                sd_from_range(in_unit("min"), in_unit("max"), count),
            ):
                sd = np.where(np.isfinite(sd), sd, estimate)
        sd = np.where(np.isfinite(sd), sd, sd_from_se(in_unit("mean_se"), count))
        yerr: Any = None
        if statistic != "value" and np.isfinite(sd).any():
            sd = np.nan_to_num(sd)
            low = sd
            if log:
                low = np.minimum(sd, 0.95 * y)
            elif unit == "percent":
                # a change from baseline does not fall below -100 %
                low = np.minimum(sd, y + 100.0)
            yerr = (low, sd)
        keep = np.isfinite(y) & ((y > 0) if log else np.full(y.shape, True))
        if label is not None and "count" in dset.columns:
            counts = dset["count"].dropna()
            if len(counts):
                label = f"{label} (n={int(counts.iloc[0])})"
        study, _, key = dataset.partition(SEPARATOR)
        element = plot.curve(
            x[keep],
            y[keep],
            yerr=None if yerr is None else (yerr[0][keep], yerr[1][keep]),
            error_cap=self.error_cap,
            error_width=1.0,
            line="none",
            marker=marker,
            size=self.data_marker_size,
            color=color,
            marker_fill=fill or color,
            # an open marker keeps the color in its edge
            marker_edge=color if fill == "white" else "black",
            marker_edge_width=self.data_edge_width,
            label=label,
            legend=legend,
        )
        self.mark_data(plot, study, key, element)

    # --- the distribution of the drug sensitivity of the tumour ----------------
    def fitted_tumour(self) -> tuple[float, float]:
        """Get the fitted kill [1/min] and inhibition of the growth of the tumour."""
        model = libsbml.readSBMLFromFile(str(self.pkpd_model.model_path)).getModel()
        return (
            model.getParameter("PD__kd_tumor").getValue(),
            model.getParameter("PD__Emax_growth_tumor").getValue(),
        )

    def fitted_values(self) -> dict[str, Any]:
        """Get the fitted parameters at their fitted values in a run over the draws.

        A simulation which sets every drawn parameter itself is simulated
        once and not over the draws (`sbmlsim.experiment.draws`): the grid
        of the drug sensitivity and the scans of the sensitivity, whose
        curves are drawn without bands, are simulations of the fitted
        values, which saves most of the time of a run over the draws.
        Empty without draws.
        """
        if self.uncertainty is None:
            return {}
        model = libsbml.readSBMLFromFile(str(self.pkpd_model.model_path)).getModel()
        # a number is in the unit of the model, as the draws are
        return {
            pid: model.getParameter(pid).getValue()
            for pid in self.uncertainty.dimension.values
        }

    def sensitivity_grid(
        self,
        dose: float,
        days: int,
        changes: Mapping[str, Any] | None = None,
        *,
        key: str = GRID,
    ) -> dict[str, Scan]:
        """Get the scan of the grid of the drug sensitivity (`sensitivity`).

        One scan over the factors of the grid, which scales the kill of the
        sensitive tumour and the inhibition of its growth together; its
        points run in parallel. The grid is simulated at the fitted values,
        not over the draws (`fitted_values`).

        Args:
            dose: the daily dose [mg].
            days: the days of the simulations.
            changes: the changes of the patients, e.g. a cirrhosis.
            key: the key of the scan, for several grids of an experiment.
        """
        kd, emax = self.fitted_tumour()
        simulation = self.daily_simulation(
            dose, days, {**self.fitted_values(), **(changes or {})}, drawn=False
        )
        scanned = ("PD__kd_tumor", "PD__Emax_growth_tumor")
        for parameter in scanned:
            simulation.preinit_changes.pop(parameter, None)
        factors = np.asarray(sensitivity.FACTORS)
        return {
            key: Scan(
                simulation=simulation,
                dimensions=[
                    Dimension(
                        GRID_DIMENSION,
                        values={
                            "PD__kd_tumor": self.Q_(kd * factors, "1/min"),
                            "PD__Emax_growth_tumor": self.Q_(
                                emax * factors, "dimensionless"
                            ),
                        },
                    )
                ],
            )
        }

    @cached_property
    def _reported_failures(self) -> set[str]:
        """Get the grids whose failed factors were logged."""
        return set()

    def grid_readout(
        self, sid: str, t: np.ndarray, *, unit: str, key: str = GRID
    ) -> np.ndarray:
        """Get a readout of the scan of a grid on the weeks `t`, one row per factor."""
        res = self.results[f"task_{key}"]
        curves = []
        for k in range(len(sensitivity.FACTORS)):
            time, values = point_timecourse(res, sid, **{GRID_DIMENSION: k})
            curves.append(
                (
                    self.Q_(np.asarray(time, dtype=float), res.units["time"])
                    .to("week")
                    .magnitude,
                    self.Q_(np.asarray(values, dtype=float), res.units[sid])
                    .to(unit)
                    .magnitude,
                )
            )
        failed = sensitivity.failed_factors(curves)
        if failed and key not in self._reported_failures:
            self._reported_failures.add(key)
            logger.warning(
                "'%s': the grid '%s' failed at the factors %s of the "
                "sensitivity, which are interpolated.",
                self.sid,
                key,
                ", ".join(f"{f:.3g}" for f in failed),
            )
        return sensitivity.on_grid(t, curves)

    @override
    def _on_error(self, simulation: Simulation | Scan) -> OnError:
        """Flag a failed point of a grid of the sensitivity, see `grid_readout`."""
        if isinstance(simulation, Scan) and any(
            dimension.id == GRID_DIMENSION for dimension in simulation.dimensions
        ):
            return "flag"
        return super()._on_error(simulation)

    def population_bands(
        self,
        plot: ChartPlot,
        t: np.ndarray,
        patients: np.ndarray,
        *,
        color: str,
        label: str | None = None,
        band_labels: bool = True,
    ) -> None:
        """Draw the median of patients over the time with the bands of their quantiles.

        Args:
            plot: the panel.
            t: the time points.
            patients: the readout of the patients, one row per patient
                (`sensitivity.population`).
            color: the color of the median and of the bands.
            label: the label of the median.
            band_labels: whether the bands have labels too (with a `label`).
        """
        for k, (low, high) in enumerate(sensitivity.BANDS):
            lower, upper = np.quantile(patients, [low, high], axis=0)
            plot.band(
                t,
                lower,
                upper,
                color=color,
                fill_opacity=0.15 + 0.1 * k,
                line="none",
                label=(
                    f"{round(100 * low)}-{round(100 * high)} % of patients"
                    if label and band_labels
                    else None
                ),
            )
        plot.curve(
            t,
            np.median(patients, axis=0),
            color=color,
            width=2.0,
            line="dashed",
            label=label,
        )

    def distribution_points(
        self,
        plot: ChartPlot,
        changes: np.ndarray,
        values: np.ndarray,
        distribution: sensitivity.Distribution,
        *,
        color: str,
        fill_style: FillStyle = "full",
        label: str | None = None,
        line: bool = True,
        points_label: str | None = None,
    ) -> None:
        """Draw the sensitivities of patients over their quantile and the fitted distribution.

        The x axis is the sensitivity (log), the y axis the fraction of the
        patients of the trial with a smaller one: the patients as markers
        (`sensitivity.sensitivities` of their maximal changes, censored ones
        left out) and the log-normal distribution as a line (without with
        `line=False`, for the waterfalls of a pooled distribution).
        """
        _, quantiles, x = sensitivity.ranked(changes, values, distribution.selected)
        known = np.isfinite(x)
        self.mark_fit(plot)
        plot.curve(
            10.0 ** x[known],
            quantiles[known],
            line="none",
            marker="square",
            size=4.0,
            color=color,
            marker_fill_style=fill_style,
            marker_fill_alt="white",
            marker_edge="black",
            marker_edge_width=0.3,
            # the patients of the trial, the censored ones included
            label=None
            if points_label is None
            else self.with_n(points_label, values.size),
        )
        if not line:
            return
        q = np.linspace(0.005, 0.995, 199)
        plot.curve(
            distribution.factors(q),
            q,
            color=color,
            width=2.0,
            label=None if label is None else f"{label} {distribution.describe()}",
        )

    @staticmethod
    def prediction_point(
        plot: ChartPlot,
        x: float,
        y: float,
        *,
        color: str,
        label: str | None = None,
    ) -> None:
        """Draw a predicted value as a circle, the marker of the predictions."""
        plot.curve(
            [x],
            [y],
            line="none",
            marker="circle",
            size=MARKER_SIZE,
            color=color,
            marker_edge="black",
            marker_edge_width=MARKER_EDGE_WIDTH,
            label=label,
        )

    def predicted_waterfall(
        self,
        plot: ChartPlot,
        distribution: sensitivity.Distribution,
        changes: np.ndarray,
        patients: int,
        *,
        color: str = "tab:purple",
        label: str | None = "population",
    ) -> None:
        """Draw the predicted maximal change of the patients of a waterfall as a line."""
        plot.curve(
            np.arange(1, patients + 1, dtype=float),
            sensitivity.waterfall(distribution, changes, patients),
            color=color,
            width=2.5,
            label=label,
        )

    # --- the scans -----------------------------------------------------------
    # --- the predictions of the biomarkers and the tumour -------------------
    def disease_changes(self, disease: str) -> dict[str, Any]:
        """Get the changes of the patients of a disease of `PD_DISEASES`.

        Both have an advanced cancer (the cancer condition of the PBPK
        library), the patients with HCC a Child-Pugh class A, a mild cirrhosis.
        """
        changes: dict[str, Any] = {
            "CA_severity": self.Q_(CANCER_SEVERITY, "dimensionless")
        }
        if disease == "hcc":
            changes["CP_severity"] = self.Q_(
                self.cirrhosis_map["Mild cirrhosis"], "dimensionless"
            )
        return changes

    @staticmethod
    def pd_key(scan_key: str, disease: str) -> str:
        """Get the key of the daily doses over a scan for a disease."""
        return f"pd_{disease}_{scan_key}"

    def pd_scans(
        self,
        scan_key: str,
        *,
        changes: Mapping[str, Any] | None = None,
        diseases: Sequence[str] = tuple(PD_DISEASES),
    ) -> dict[str, Scan]:
        """Get the labelled daily doses of each disease over `PD_WEEKS` at every point of a scan.

        The simulations run at the fitted values, not over the draws, like
        the grids of the drug sensitivity (`sensitivity_grid`); the scan sets
        what it scans, the changes of the disease and `changes` the rest.
        """
        spec = self.scan_map[scan_key]
        scans: dict[str, Scan] = {}
        for disease in diseases:
            simulation = self.daily_simulation(
                PD_DISEASES[disease][2],
                7 * PD_WEEKS,
                {
                    **self.fitted_values(),
                    **self.disease_changes(disease),
                    **(changes or {}),
                },
                drawn=False,
            )
            for parameter in spec["parameters"]:
                simulation.preinit_changes.pop(parameter, None)
            scans[self.pd_key(scan_key, disease)] = Scan(
                simulation=simulation,
                dimensions=[
                    Dimension(
                        "dim_scan",
                        values={
                            parameter: self.Q_(spec["range"], spec["units"])
                            for parameter in spec["parameters"]
                        },
                    )
                ],
            )
        return scans

    def pd_points(self, scan_key: str, disease: str) -> list[PDPoint]:
        """Get the points of the daily doses over a scan, the default black."""
        spec = self.scan_map[scan_key]
        values = [float(v) for v in spec["range"]]
        colors = self.scan_colors(scan_key, values)
        return [
            PDPoint(
                value,
                "black" if np.isclose(value, spec["default"]) else color,
                self.pd_key(scan_key, disease),
                {"dim_scan": k},
            )
            for k, (value, color) in enumerate(zip(values, colors, strict=True))
        ]

    def pd_timecourse(
        self, point: PDPoint, sid: str, *, time_unit: str = "week"
    ) -> tuple[np.ndarray, np.ndarray]:
        """Get the timecourse of a variable of a point in `time_unit` and the unit of the variable."""
        res = self.results[f"task_{point.simulation}"]
        time, values = point_timecourse(res, sid, **point.selection)
        return (
            self.Q_(np.asarray(time, dtype=float), res.units["time"])
            .to(time_unit)
            .magnitude,
            self.Q_(np.asarray(values, dtype=float), res.units[sid])
            .to(self.units[sid])
            .magnitude,
        )

    def pd_day_mean(self, point: PDPoint, sid: str, day: int = DAYS) -> float:
        """Get the mean of a variable over a day of the daily doses of a point."""
        t, y = self.pd_timecourse(point, sid, time_unit="hr")
        shown = (t >= 24.0 * (day - 1)) & (t <= 24.0 * day) & np.isfinite(y)
        return float(np.trapezoid(y[shown], t[shown]) / (t[shown][-1] - t[shown][0]))

    def pd_maximal_change(self, point: PDPoint, sid: str) -> float:
        """Get the maximal decrease of a change of the tumour over the doses of a point [%]."""
        _, y = self.pd_timecourse(point, sid)
        return float(np.nanmin(y))

    def biomarker_panel(
        self, plot: ChartPlot, points: Sequence[PDPoint], *, day: int = DAYS
    ) -> None:
        """Draw the changes of the biomarkers on a day over the condition of the points."""
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        x = [point.value for point in points]
        for sid, line in BIOMARKERS:
            values = [self.pd_day_mean(point, sid, day) for point in points]
            plot.curve(
                x,
                values,
                color="black",
                width=2.0,
                line=line,
                label=sid.removeprefix("PD__").removesuffix("_relchange"),
            )
            for point, value in zip(points, values, strict=True):
                self.prediction_point(plot, point.value, value, color=point.color)

    def tumour_panel(
        self,
        plot: ChartPlot,
        points: Sequence[PDPoint],
        disease: str,
        *,
        line: LineType = "solid",
    ) -> None:
        """Draw the change of the tumour of a disease over the weeks of the points, the default last."""
        sid = PD_DISEASES[disease][3]
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        default = None
        for point in points:
            t, y = self.pd_timecourse(point, sid)
            if point.color == "black":
                default = (t, y)
                continue
            plot.curve(t, y, color=point.color, width=1.5, line=line)
        if default is not None:
            plot.curve(
                *default,
                color="black",
                width=2.0,
                line=line,
                label=f"{PD_DISEASES[disease][0]}, {self.labels[sid]}",
            )

    def maximal_change_panel(
        self,
        plot: ChartPlot,
        points: Mapping[str, Sequence[PDPoint]],
        *,
        doses: Mapping[str, str] | None = None,
    ) -> None:
        """Draw the maximal change of the tumour of each disease over the condition of the points."""
        plot.rule(
            -30.0, color="grey", line="dotted", width=1.0, label="response, -30 %"
        )
        for disease, disease_points in points.items():
            label, color, dose, sid = PD_DISEASES[disease]
            values = [self.pd_maximal_change(p, sid) for p in disease_points]
            plot.curve(
                [p.value for p in disease_points],
                values,
                color=color,
                width=2.0,
                label=f"{label}, {(doses or {}).get(disease, f'{dose:g} mg')}",
            )
            for point, value in zip(disease_points, values, strict=True):
                self.prediction_point(plot, point.value, value, color=point.color)

    def pd_panels(
        self,
        chart: Chart,
        scan_key: str | None,
        cells: Sequence[tuple[int, int]],
        *,
        kinds: Sequence[str] = PD_PANELS,
        points: Mapping[str, Sequence[PDPoint]] | None = None,
        x: ChartAxis | None = None,
        doses: Mapping[str, str] | None = None,
    ) -> list[ChartPlot]:
        """Draw the predictions of the biomarkers and the tumour of the patients over a condition.

        One panel per kind of `PD_PANELS` in its cell (row, column): the
        biomarkers on day 85 over the condition (`biomarkers_<disease>`), the
        change of the tumour over the weeks, colored by the condition
        (`tumour_<disease>`, `tumour` both diseases, DTC solid and HCC
        dashed) and its maximal change over the condition (`maximal`).

        Args:
            chart: the chart.
            scan_key: the scan of the condition, whose daily doses `pd_scans`
                gives, without `points` and `x`.
            cells: the cells of the panels.
            kinds: the panels.
            points: the points of each disease, those of the scan without.
            x: the axis of the condition, the one of the scan without.
            doses: the text of the doses of each disease in the titles, the
                labelled dose without.

        Returns:
            The panels.
        """
        if points is None:
            if scan_key is None:
                msg = "The predictions need a scan or their points."
                raise ValueError(msg)
            points = {d: self.pd_points(scan_key, d) for d in PD_DISEASES}
        if x is None:
            if scan_key is None:
                msg = "The predictions need a scan or an axis."
                raise ValueError(msg)
            x = self.scan_axis(scan_key)
        dose_text = {
            disease: (doses or {}).get(disease, f"{PD_DISEASES[disease][2]:g} mg")
            for disease in PD_DISEASES
        }
        weeks = self.time_axis(PD_WEEKS, 13, unit="week")
        plots: list[ChartPlot] = []
        for kind, (row, column) in zip(kinds, cells, strict=True):
            disease = kind.split("_")[-1]
            if kind.startswith("biomarkers_"):
                plot = chart.plot(
                    row,
                    column,
                    title=f"biomarkers, {PD_DISEASES[disease][0]}, day {DAYS}",
                    x=x,
                    y=ChartAxis(label="change [%]", min=-60.0, max=120.0),
                    legend=True,
                    legend_loc="upper right",
                    legend_columns=2,
                )
                self.biomarker_panel(plot, points[disease])
            elif kind.startswith("tumour_"):
                plot = chart.plot(
                    row,
                    column,
                    title=f"tumour, {PD_DISEASES[disease][0]}, {dose_text[disease]}",
                    x=weeks,
                    y=ChartAxis(
                        label=self.axis_text(
                            self.labels[PD_DISEASES[disease][3]],
                            self.units[PD_DISEASES[disease][3]],
                        ),
                        min=-100.0,
                        max=50.0,
                    ),
                    legend=False,
                )
                self.tumour_panel(plot, points[disease], disease)
            elif kind == "tumour":
                plot = chart.plot(
                    row,
                    column,
                    title="tumour size",
                    x=weeks,
                    y=ChartAxis(label="SLD change [%]", min=-100.0, max=50.0),
                    legend=True,
                    legend_loc="upper right",
                )
                for item, line in (("dtc", "solid"), ("hcc", "dashed")):
                    self.tumour_panel(plot, points[item], item, line=line)
            elif kind == "maximal":
                plot = chart.plot(
                    row,
                    column,
                    title="maximal tumour change",
                    x=x,
                    y=ChartAxis(label="maximal change [%]", min=-100.0, max=20.0),
                    legend=True,
                    legend_loc="upper right",
                )
                self.maximal_change_panel(plot, points, doses=dose_text)
            else:
                msg = f"No panel of the predictions is called {kind!r}."
                raise ValueError(msg)
            self.letter(plot, "A")
            plots.append(plot)
        return plots

    def scan_colors(self, scan_key: str, values: Sequence[float]) -> list[str]:
        """Get the colors of values on the colormap of a scan."""
        return self._colors(self.scan_map[scan_key], np.asarray(values, dtype=float))

    def scan_timecourses(
        self,
        plot: ChartPlot,
        scan_key: str,
        sid: str,
        *,
        end: float,
        log: bool = False,
        colorbar: bool = False,
    ) -> None:
        """Draw the timecourses of a variable at every point of a scan, the default black.

        Args:
            plot: the plot, whose axes the caller sets.
            scan_key: the scan.
            sid: the variable.
            end: the end of the time axis [hr].
            log: whether the y axis is logarithmic.
            colorbar: whether the plot gets the colorbar of the scan above.
        """
        from pkdb_models.models.lenvatinib.experiments.scans.scan_parameters import (
            Panel,
        )

        spec = self.scan_map[scan_key]
        res = self.results[f"task_scan_po_{scan_key}"]
        (dimension,) = [d for d in res.dims if d != self.across()]
        values = self._scanned(res, spec["parameters"][0]).magnitude
        colors = self._colors(spec, values)
        panel = Panel(sid, end, end, log)
        default = None
        for k, value in enumerate(values):
            t, c, lower, upper = self._timecourse(res, panel, {dimension: k})
            color = colors[k]
            if np.isclose(value, spec["default"]):
                color = "black"
                default = (t, c)
            if lower is not None and upper is not None:
                plot.band(
                    t,
                    lower,
                    upper,
                    color=color,
                    fill_opacity=self.band_alpha,
                    line="none",
                )
            plot.curve(t, c, color=color, width=1.5)
        if default is not None:
            plot.curve(*default, color="black", width=2.0)
        if colorbar:
            self.scan_colorbar(plot, scan_key)

    def scan_colorbar(
        self,
        plot: ChartPlot,
        scan_key: str,
        *,
        loc: str = "upper right",
        placement: Literal["inset", "right"] = "inset",
        label: str | None = None,
        length: float | None = None,
    ) -> None:
        """Draw the colorbar of a scan inside a panel (at `loc`) or right of it, the default marked.

        `label` is the label of the bar, the one of the scan without (a short
        one where the axis of the panel names the quantity); `length` is its
        length as a share of the panel, 0.55 inside and 0.9 right of it
        without.
        """
        spec = self.scan_map[scan_key]
        rmin, rmax = float(spec["range"][0]), float(spec["range"][-1])
        colormap, start = self._scale(spec)
        ticks = spec.get(
            "ticks",
            {value: f"{value:g}" for value in sorted({rmin, rmax, spec["default"]})},
        )
        plot.colorbar(
            colormap,
            rmin,
            rmax,
            label=spec["label"] if label is None else label,
            log=spec["scale"] == "log",
            start=start,
            ticks=list(ticks),
            # the first line of a label, the number, inside the panel
            tick_labels=[label.split("\n")[0] for label in ticks.values()],
            marks=[spec["default"]],
            placement=placement,
            loc=loc if placement == "inset" else None,
            length=length or (0.55 if placement == "inset" else 0.9),
        )

    def scan_parameter(
        self,
        plot: ChartPlot,
        scan_key: str,
        pk_key: str,
        *,
        substance: str = "lvn",
        relative: bool = False,
    ) -> tuple[np.ndarray, np.ndarray]:
        """Draw a pharmacokinetic parameter over the values of a scan, the default black.

        Args:
            plot: the plot.
            scan_key: the scan.
            pk_key: the parameter, a key of `pk_units`.
            substance: the analyte, `lvn` or `lvn_m2`.
            relative: whether the parameter is drawn relative to its value at
                the default of the scan (a ratio).

        Returns:
            The values of the scan and the parameter (the median in a run
            over draws), in the unit of `pk_units` or relative.
        """
        spec = self.scan_map[scan_key]
        res = self.results[f"task_scan_po_{scan_key}"]
        df_all = self.pk_dfs[f"scan_po_{scan_key}"]
        df = df_all[df_all.substance == substance]
        x = self._scanned(res, spec["parameters"][0]).magnitude
        unit, target = df[f"{pk_key}_unit"].iloc[0], self.pk_units[pk_key]
        default = int(np.flatnonzero(np.isclose(x, spec["default"]))[0])
        if relative and self.uncertainty is not None:
            # the ratio of every draw to the default of the same draw, so the
            # band is the uncertainty of the ratio, not of the parameter
            points = np.sort(df["point"].unique())
            at_default = df[df["point"] == points[default]].set_index("draw")[pk_key]
            df = df.assign(**{pk_key: df[pk_key] / df["draw"].map(at_default)})
            unit = target = "dimensionless"
        y_q, lower_q, upper_q = self._summary(df, pk_key, unit, target)
        y, lower, upper = (
            np.asarray(v.magnitude, dtype=float) for v in (y_q, lower_q, upper_q)
        )
        if relative and self.uncertainty is None:
            reference = float(y[default])
            y, lower, upper = y / reference, lower / reference, upper / reference
        plot.rule(
            spec["default"],
            orientation="vertical",
            color="grey",
            line="dashed",
            width=1.5,
            label=f"reference: {spec['reference']}" if "reference" in spec else None,
        )
        if self.uncertainty is not None:
            plot.band(
                x,
                lower,
                upper,
                color="black",
                fill_opacity=self.band_alpha,
                line="none",
            )
        plot.curve(x, y, color="black", width=2.0)
        colors = [
            "black" if np.isclose(v, spec["default"]) else color
            for v, color in zip(x, self._colors(spec, x), strict=True)
        ]
        for xp, yp, color in zip(x, y, colors, strict=True):
            plot.curve(
                [xp],
                [yp],
                line="none",
                marker="circle",
                size=8.0,
                color=color,
                marker_edge="black",
                marker_edge_width=1.0,
            )
        return x, y

    def scan_axis(self, scan_key: str) -> ChartAxis:
        """Get the x axis of the values of a scan."""
        spec = self.scan_map[scan_key]
        ticks = spec.get("ticks")
        if not ticks:
            return ChartAxis(label=spec["label"], scale=spec["scale"])
        # the named values of the scan, as on its colorbar (CPA, fasted)
        return ChartAxis(
            label=spec["label"],
            scale=spec["scale"],
            ticks=[float(v) for v in ticks],
            tick_labels=[text.replace("\n", " ") for text in ticks.values()],
        )

    def parameter_axis(
        self,
        pk_key: str,
        *,
        relative: bool = False,
        log: bool = False,
        high: float | None = None,
    ) -> ChartAxis:
        """Get the y axis of a pharmacokinetic parameter of lenvatinib, from 0."""
        name = self.pk_labels[pk_key]
        if relative:
            return ChartAxis(label=f"{name} ratio", min=0.0, max=high)
        label = self.axis_text(name, self.pk_units[pk_key])
        if log:
            return ChartAxis(label=label, scale="log", max=high)
        return ChartAxis(label=label, min=0.0, max=high)

    # --- the reported parameters -----------------------------------------------
    def reported_point(
        self,
        plot: ChartPlot,
        x: float | Sequence[float] | Value,
        y: float | Sequence[float] | Value,
        *,
        color: str,
        marker: str = "square",
        fill: str | None = None,
        label: str | None = None,
        legend: str | None = None,
    ) -> None:
        """Draw reported values as markers without a line, with their error bars.

        A `Value` is drawn with its error bar where it has one, on either axis.
        `legend` is the group of the legend of the figure the label goes to,
        the legend of the plot without.
        """

        def split(
            values: float | Sequence[float] | Value,
        ) -> tuple[np.ndarray, np.ndarray | None]:
            if isinstance(values, Value):
                errors = np.asarray(values.errors(), dtype=float).reshape(2, 1)
                errors = None if not np.isfinite(errors).any() else errors
                return np.asarray([values.value], dtype=float), errors
            return np.atleast_1d(np.asarray(values, dtype=float)), None

        xs, xerr = split(x)
        ys, yerr = split(y)
        keep = np.isfinite(xs) & np.isfinite(ys)
        if not keep.any():
            return
        # the reported parameters and ratios are no data of a fit
        self.mark_validation(plot)
        plot.curve(
            xs[keep],
            ys[keep],
            xerr=None if xerr is None else (xerr[0][keep], xerr[1][keep]),
            yerr=None if yerr is None else (yerr[0][keep], yerr[1][keep]),
            error_cap=self.error_cap,
            error_width=1.0,
            line="none",
            marker=marker,
            size=self.data_marker_size + 1,
            color=color,
            marker_fill=fill or color,
            # an open marker keeps the color in its edge
            marker_edge=color if fill == "white" else "black",
            marker_edge_width=self.data_edge_width,
            label=label,
            legend=legend,
        )


def lettered(chart: Chart) -> Chart:
    """Get the chart with the letters of its panels in the order of reading.

    The panels which carry a letter (`letter`) are lettered A, B, ... by their
    row, then their column, so a figure whose panels change keeps its letters
    in order. The letter of a panel which spans several columns or rows keeps
    its distance from the axes, its position is a fraction of the axes.
    """
    spec = chart.spec()
    letters = [
        (plot["row"], plot["column"], plot, element)
        for plot in spec["plots"]
        for element in plot["elements"]
        if element.get("kind") == "text"
        and element.get("weight") == "bold"
        and element.get("coordinates") == "axes"
        and (element.get("x"), element.get("y")) == (-0.2, 1.1)
    ]
    letters.sort(key=lambda item: (item[0], item[1]))
    for k, (_, _, plot, element) in enumerate(letters):
        # after Z the letters run on as AA, AB, ...
        element["text"] = (chr(ord("A") + k // 26 - 1) if k >= 26 else "") + chr(
            ord("A") + k % 26
        )
        element["x"] = -0.2 / plot.get("column_span", 1)
        element["y"] = 1.0 + 0.1 / plot.get("row_span", 1)
    return Chart.from_spec(spec)


def harmonized_markers(chart: Chart) -> Chart:
    """Get the chart with the markers of all figures alike.

    The data are squares and the predictions circles: every marker which is
    not a circle is drawn as a square. Every marker is of one size,
    `MARKER_SIZE`, the markers of a curve of more than `PATIENT_POINTS` points
    (the patients of a study) of the smaller `MARKER_SIZE_PATIENTS`. A filled
    marker has a black edge of the width `MARKER_EDGE_WIDTH`; an open marker
    (white or no fill) keeps its edge, black without one. The chart is rebuilt
    from its spec.
    """
    spec = chart.spec()
    for plot in spec["plots"]:
        for element in plot["elements"]:
            marker = element.get("style", {}).get("marker")
            if element.get("kind") != "curve" or not marker:
                continue
            if marker.get("type", "none") == "none":
                continue
            if marker["type"] != "circle":
                marker["type"] = "square"
            points = len(element.get("x", ()))
            marker["size"] = (
                MARKER_SIZE_PATIENTS if points > PATIENT_POINTS else MARKER_SIZE
            )
            fill = marker.get("fill", element["style"].get("color"))
            if fill in ("#ffffff", "none"):
                marker.setdefault("edge", BLACK)
                marker.setdefault("edge_width", 1.0)
            else:
                marker["edge"] = BLACK
                marker["edge_width"] = MARKER_EDGE_WIDTH
    return Chart.from_spec(spec)
