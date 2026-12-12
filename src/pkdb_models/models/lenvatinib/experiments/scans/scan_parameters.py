"""Parameter scans of the lenvatinib model."""

from collections.abc import Mapping
from typing import Any, ClassVar, Literal, NamedTuple, NotRequired, TypedDict, override

import numpy as np
import pandas as pd
from sbmlsim import Q
from sbmlsim.engine import import_core
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot, ColorMap
from sbmlsim.result import ScanResult
from sbmlsim.result.scan import (
    point_band,
    point_timecourse,
    scan_dimensions,
    start_values,
)
from sbmlsim.simulation import Dimension, Scan, Simulation
from sbmlsim.units import Quantity

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)
from pkdb_models.models.lenvatinib.lenvatinib_pk import summarize


class ScanSpec(TypedDict):
    """Definition of a single parameter scan.

    The parameters are scanned together, with the same values (e.g. the
    activity of CYP3A4 in the intestine and in the liver); the first one is
    the x axis of the figures.
    """

    parameters: tuple[str, ...]
    default: float
    range: np.ndarray
    scale: Literal["linear", "log"]
    units: str
    label: str
    #: the colormap, a sequential or diverging colormap of matplotlib by its
    #: name (a color scale of sbmlsim-core) or the colors at positions from 0
    #: to 1 along the range
    colormap: str | list[tuple[float, str]]
    #: the labels of the ticks of the colorbar, the minimum, the default and
    #: the maximum of the range without
    ticks: NotRequired[dict[float, str]]
    #: the name of the default in the legends, the dashed line of the
    #: figures over the scan (`reference: 24 mg`)
    reference: NotRequired[str]


class Panel(NamedTuple):
    """A panel of the timecourses of a scan."""

    sid: str
    #: the end of the time axis [hr]
    tend: float
    #: the distance of the ticks of the time axis [hr], matplotlib's
    tick: float
    #: a logarithmic axis
    log: bool


def _position(value: float, vmin: float, vmax: float) -> float:
    """Get the position of a value on a logarithmic axis from vmin to vmax."""
    return float((np.log10(value) - np.log10(vmin)) / (np.log10(vmax) - np.log10(vmin)))


def _with(values: np.ndarray, *extra: float) -> np.ndarray:
    """Get the sorted values of a scan with the values `extra` added."""
    return np.unique(np.concatenate([values, np.asarray(extra, dtype=float)]))


_CIRRHOSIS = LenvatinibSimulationExperiment.cirrhosis_map
_CIRRHOSIS_COLORS = LenvatinibSimulationExperiment.cirrhosis_colors
_RENAL = LenvatinibSimulationExperiment.renal_map
_RENAL_COLORS = LenvatinibSimulationExperiment.renal_colors
#: the diverging colormaps, whose light center is left out
_DIVERGING = {"RdBu", "PuOr"}


class LenvatinibParameterScan(LenvatinibSimulationExperiment):
    """Scan the effect of parameters on the pharmacokinetics of an oral dose.

    A single oral dose of 24 mg lenvatinib (capsules, the dose of the label),
    simulated for 21 days: the terminal half-life is 36 hr, longer with the
    strongest cirrhosis of the scans. The figures show the first day and the
    7 days after the dose, lenvatinib, its metabolite M2 and the total
    radioactivity (lenvatinib and its metabolites) in plasma, their excretion,
    and the pharmacokinetic parameters of the non-compartmental analysis
    (`lenvatinib_pk`) of lenvatinib and M2 in plasma over the scanned
    parameter.

    In a run over the draws of the fitted parameters (`run_simulation
    pkdb_models.models.lenvatinib --uncertainty`) every point of a scan is
    simulated for every draw; the figures draw the median of the draws with
    the band of their quantiles.
    """

    #: the end of the simulations [hr], 21 days
    tend = 21 * 24
    #: the end of the timecourses of the first day and of the later phase
    #: [hr]; the scan is simulated to `tend` for the pharmacokinetic parameters
    tend_day = 24
    tend_plot = 7 * 24
    #: the output times of a run over the draws [hr]: every 0.05 hr in the
    #: first day (absorption and maximum, tmax about 3 hr), every hour after
    #: it
    times_uncertainty: ClassVar[tuple[float, ...]] = tuple(
        np.unique(
            np.concatenate([np.linspace(0, 24, 481), np.linspace(24, tend, 481)])
        ).tolist()
    )
    #: the decades of the logarithmic axes of the concentrations
    log_decades = 4
    #: the oral dose of the scans [mg]
    dose_lvn = 24
    #: the opacity of the bands of the draws of the fitted parameters
    band_alpha = 0.15
    #: the share of the AUC which is extrapolated above which the analysis of
    #: a point is marked
    auc_extrap_warning = 0.2

    #: the variables of the figures and of the pharmacokinetic parameters
    selections = (
        "time",
        "PODOSE_lvn",
        "Carm_lvn",
        "Carm_lvn_m2",
        "Carm_lvntot",
        "Aurine_lvntot",
        "Aurine_lvn",
        "Afeces_lvntot",
        "CP_severity",
        "f_renal_function",
        "FED",
        "LI__f_cyp3a4",
    )
    #: the concentrations of the timecourses, lenvatinib first
    concentrations: ClassVar[tuple[str, ...]] = (
        "Carm_lvn",
        "Carm_lvn_m2",
        "Carm_lvntot",
    )
    #: the excreted amounts of the timecourses
    amounts: ClassVar[tuple[str, ...]] = (
        "Aurine_lvn",
        "Aurine_lvntot",
        "Afeces_lvntot",
    )

    #: the pharmacokinetic parameters of the analytes of `lenvatinib_pk`
    pk_parameters: ClassVar[dict[str, tuple[str, ...]]] = {
        "lvn": ("auc_inf_obs", "cmax", "tmax", "thalf", "cl_f", "vz_f"),
        "lvn_m2": ("auc_inf_obs", "cmax", "tmax", "thalf"),
    }
    pk_names: ClassVar[dict[str, str]] = {
        "lvn": "plasma lenvatinib",
        "lvn_m2": "plasma M2",
    }
    pk_labels: ClassVar[Mapping[str, str]] = {
        "auc_inf_obs": "AUC",
        "cmax": "Cmax",
        "tmax": "Tmax",
        "thalf": "Half-life",
        "cl_f": "CL/F",
        "vz_f": "Vz/F",
    }
    pk_units: ClassVar[Mapping[str, str]] = {
        "auc_inf_obs": "nM*hr",
        "cmax": "nM",
        "tmax": "hr",
        "thalf": "hr",
        "cl_f": "l/hr",
        "vz_f": "l",
    }

    num_points = 10
    scan_map: ClassVar[dict[str, ScanSpec]] = {
        "dose_scan": {
            "reference": "24 mg",
            "parameters": ("PODOSE_lvn",),
            "default": dose_lvn,
            # the doses of the studies
            "range": np.array([2, 4, 8, 10, 12, 14, 18, 20, 24, 32]),
            "scale": "linear",
            "units": "mg",
            "label": "dose [mg]",
            "colormap": "Purples",
        },
        "food_scan": {
            "reference": "fasted",
            "parameters": ("FED",),
            "default": 0.0,
            # fasted (0) to a high fat meal (1)
            "range": np.linspace(0, 1, num=11),
            "scale": "linear",
            "units": "dimensionless",
            "label": "fed state",
            "colormap": "YlOrBr",
            "ticks": {0.0: "0\nfasted", 0.5: "0.5", 1.0: "1\nfed"},
        },
        "hepatic_scan": {
            "reference": "healthy",
            "parameters": ("CP_severity",),
            "default": 0.0,
            # healthy and the Child-Pugh classes A, B, C (1, 2, 3) of the
            # library, 10 points as the old scan of the cirrhosis degree
            "range": np.linspace(0, 3, 10),
            "scale": "linear",
            "units": "dimensionless",
            "label": "Child-Pugh class",
            # the colors of the classes at their severity (of 0 to 3)
            "colormap": [
                (0.0, "#d0e1f2"),
                *(
                    (_CIRRHOSIS[key] / 3, _CIRRHOSIS_COLORS[key])
                    for key in (
                        "Mild cirrhosis",
                        "Moderate cirrhosis",
                    )
                ),
                (1.0, _CIRRHOSIS_COLORS["Severe cirrhosis"]),
            ],
            "ticks": {
                0.0: "0",
                _CIRRHOSIS["Mild cirrhosis"]: "CPA",
                _CIRRHOSIS["Moderate cirrhosis"]: "CPB",
                _CIRRHOSIS["Severe cirrhosis"]: "CPC",
            },
        },
        "renal_scan": {
            "reference": "normal function",
            "parameters": ("f_renal_function",),
            "default": 1.0,
            # 0.1 to 2, with the default and the limits of the classes of the
            # GFR; the classes are scaled to the healthy GFR of the reference
            # individual (`ScaledRenalMap`), so the normal class (0.808) is not
            # the default 1.0, which the range needs for its black curve
            "range": _with(
                np.array([0.1, 0.14, 0.27, 0.7, 1.4, 2.0]),
                1.0,
                *(v for k, v in _RENAL.items() if k != "End stage renal disease"),
            ),
            "scale": "log",
            "units": "dimensionless",
            "label": "renal function (fold of normal)",
            # the colors of the classes at their renal function (of 0.1 to 2),
            # light greens for a normal and an increased renal function
            "colormap": [
                (0.0, _RENAL_COLORS["End stage renal disease"]),
                *(
                    (_position(_RENAL[key], 0.1, 2), _RENAL_COLORS[key])
                    for key in (
                        "Severe renal impairment",
                        "Moderate renal impairment",
                        "Mild renal impairment",
                    )
                ),
                (_position(1.0, 0.1, 2), "#a1d99b"),
                (1.0, "#d9f0d3"),
            ],
            "ticks": {0.1: "0.1", 1.0: "1", 2.0: "2"},
        },
        "cyp3a4_scan": {
            "reference": "normal activity",
            "parameters": ("LI__f_cyp3a4",),
            "default": 1.0,
            # inhibition (< 1) and induction (> 1) of hepatic CYP3A4, with
            # the activities of the interaction studies (ketoconazole 0.05,
            # rifampicin for 14 days 2.5)
            "range": _with(np.logspace(-1, 1, num=num_points), 0.05, 1.0, 2.5),
            "scale": "log",
            "units": "dimensionless",
            "label": "hepatic CYP3A4 activity (fold)",
            "colormap": "RdBu",
            "ticks": {0.05: "0.05\ninhibition", 1.0: "1", 10.0: "10\ninduction"},
        },
    }

    @override
    def simulations(self) -> Mapping[str, Scan | Simulation]:
        scans: dict[str, Scan | Simulation] = {}
        grid: dict[str, Any] = (
            {} if self.uncertainty is None else {"times": self.times_uncertainty}
        )
        for scan_key, scan_data in self.scan_map.items():
            # the simulation does not set what the dimension scans (the dose
            # of the dose scan), the dimension would replace it
            preinit_changes = {
                **self.default_changes(),
                "PODOSE_lvn": Q(self.dose_lvn, "mg"),
            }
            for parameter in scan_data["parameters"]:
                preinit_changes.pop(parameter, None)
            scans[f"scan_po_{scan_key}"] = Scan(
                simulation=Simulation(
                    time_unit="hr",
                    end=self.tend,
                    preinit_changes=preinit_changes,
                    **grid,
                ),
                dimensions=[
                    Dimension(
                        "dim_scan",
                        values={
                            parameter: Q(scan_data["range"], scan_data["units"])
                            for parameter in scan_data["parameters"]
                        },
                    ),
                ],
            )

        return scans

    def _across(self) -> str | None:
        """Get the dimension of the draws of the fitted parameters, `None` without."""
        return None if self.uncertainty is None else self.uncertainty.id

    def _scanned(self, res: ScanResult, parameter_id: str) -> Quantity:
        """Get the values of the scanned parameter at the points of the scan."""
        values = start_values(res, parameter_id)
        across = self._across()
        if across is not None:
            values = values.isel({across: 0})
        return Q(values.values, res.units[parameter_id])

    @staticmethod
    def _scale(scan: ScanSpec) -> tuple[ColorMap, float]:
        """Get the colormap of a scan and the part of it the range starts at.

        The scans of the cirrhosis and of the renal function have the colors
        of the classes of the impairments (`pkpdsim.impairment`) at the values
        of the classes as stops. The colormaps of matplotlib leave out their
        lightest colors, so that every curve is visible on white: the start of
        a sequential colormap (the part 0.3 to 1), the center of a diverging
        one (its parts 0 to 0.4 and 0.6 to 1 as stops).
        """
        colormap = scan["colormap"]
        if not isinstance(colormap, str):
            return colormap, 0.0
        if colormap not in _DIVERGING:
            return colormap.lower(), 0.3
        core = import_core()
        stops: list[tuple[float, str]] = []
        # the halves of the colormap end next to the middle, as the 256 colors
        # of matplotlib's `LinearSegmentedColormap.from_list` of them
        for parts, positions in (
            (np.linspace(0.0, 0.4, 9), np.linspace(0.0, 127 / 255, 9)),
            (np.linspace(0.6, 1.0, 9), np.linspace(128 / 255, 1.0, 9)),
        ):
            colors = core.color_scale(colormap.lower(), 0.0, 1.0, parts.tolist())
            stops.extend((float(x), c) for x, c in zip(positions, colors, strict=True))
        return stops, 0.0

    def _colors(self, scan: ScanSpec, values: np.ndarray) -> list[str]:
        """Get the colors of values of a scan on its colormap (`_scale`)."""
        rmin, rmax = float(scan["range"][0]), float(scan["range"][-1])
        colormap, start = self._scale(scan)
        return import_core().color_scale(
            colormap,
            rmin,
            rmax,
            np.asarray(values, dtype=float).tolist(),
            log=scan["scale"] == "log",
            start=start,
        )

    def _timecourse(
        self, res: ScanResult, panel: Panel, point: dict[str, int]
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray | None, np.ndarray | None]:
        """Get the timecourse of a point of a scan with the band of its draws.

        Returns:
            The time and the values (the median of the draws in a run over
            them) until the end of the panel, and the lower and the upper
            quantile of the draws, `None` without draws.
        """
        sid = panel.sid
        run = self.uncertainty
        if run is None:
            time, values = point_timecourse(res, sid, **point)
            lower = upper = None
        else:
            time, lower, values, upper = point_band(
                res, sid, across=run.id, quantiles=run.quantiles, **point
            )
        t = Q(time, res.units["time"]).to(self.units["time"]).magnitude
        shown = t <= panel.tend

        def convert(v: np.ndarray | None) -> np.ndarray | None:
            """Get the values until the end of the panel in the unit of the figure."""
            if v is None:
                return None
            return Q(v[shown], res.units[sid]).to(self.units[sid]).magnitude

        return (
            t[shown],
            Q(values[shown], res.units[sid]).to(self.units[sid]).magnitude,
            convert(lower),
            convert(upper),
        )

    def _panels(self) -> tuple[list[Panel], int]:
        """Get the panels of the timecourses of the scans and the number of columns.

        The concentrations in the first day (linear) and in the 7 days after
        the dose (logarithmic), the excreted amounts in the 7 days.
        """
        panels = [
            *(Panel(sid, self.tend_day, 4, log=False) for sid in self.concentrations),
            *(Panel(sid, self.tend_plot, 24, log=True) for sid in self.concentrations),
            *(Panel(sid, self.tend_plot, 24, log=False) for sid in self.amounts),
        ]
        return panels, len(self.concentrations)

    @override
    def charts(self) -> dict[str, Chart]:
        """Get the figures of the scans, charts of sbmlsim."""
        # the pharmacokinetic parameters, per draw in a run over the draws
        self.pk_dfs = self.calculate_lenvatinib_pk()

        return {
            **self._charts_timecourses(),
            **self._charts_pharmacokinetics(),
        }

    def _colorbar(self, plot: ChartPlot, scan: ScanSpec) -> None:
        """Draw the colorbar of a scan above the panels, the default marked.

        As matplotlib's colorbar above the panels: 40 % of their width, the
        ticks with their labels of several lines.
        """
        rmin, rmax = float(scan["range"][0]), float(scan["range"][-1])
        colormap, start = self._scale(scan)
        ticks = scan.get(
            "ticks",
            {value: f"{value:g}" for value in sorted({rmin, rmax, scan["default"]})},
        )
        plot.colorbar(
            colormap,
            rmin,
            rmax,
            label=scan["label"],
            log=scan["scale"] == "log",
            start=start,
            ticks=list(ticks),
            tick_labels=list(ticks.values()),
            marks=[scan["default"]],
            placement="top",
            length=0.4,
        )

    def _fonts(self, font: Mapping[str, Any]) -> dict[str, float | str]:
        """Get the fonts of a chart of the scans, its titles and labels in `font`."""
        return {
            "title": font["size"],
            "title_weight": font["weight"],
            "label": font["size"],
            "label_weight": font["weight"],
            "tick": self.tick_font_size,
            "legend": self.tick_font_size - 3,
        }

    def _charts_timecourses(self) -> dict[str, Chart]:
        """Timecourses of the variables for the values of every scan.

        The default of the scanned parameter is black and drawn on top; the
        axes include the bands of the draws.
        """
        figures = {}
        for scan_key, scan_data in self.scan_map.items():
            panels, ncols = self._panels()
            nrows = len(panels) // ncols
            # a panel of 6 x 5 inch, the colorbar above the panels
            chart = Chart(
                6 * 72 * ncols,
                72 * (5 * nrows + 1),
                rows=nrows,
                columns=ncols,
                fonts=self._fonts(self.scan_font),
            )
            res = self.results[f"task_scan_po_{scan_key}"]
            (scandim,) = scan_dimensions(res, self._across())
            par_vec = self._scanned(res, scan_data["parameters"][0]).magnitude
            colors = self._colors(scan_data, par_vec)

            for k, panel in enumerate(panels):
                row, column = divmod(k, ncols)
                curves = [
                    self._timecourse(res, panel, {scandim: k_par})
                    for k_par in range(len(par_vec))
                ]
                # the axes include the bands of the draws
                top = max(
                    float(np.max(c if upper is None else upper))
                    for _, c, _, upper in curves
                )
                ends = [
                    float((c if lower is None else lower)[-1])
                    for _, c, lower, _ in curves
                ]
                bottom = min((end for end in ends if end > 0), default=np.inf)
                y_label = f"{self.labels[panel.sid]} [{self.units[panel.sid]}]"
                if panel.log and np.isfinite(bottom):
                    # from the lowest value at the end to the highest value,
                    # at most `log_decades` below it
                    y = ChartAxis(
                        label=y_label,
                        scale="log",
                        min=max(0.5 * bottom, 10.0 ** (-self.log_decades) * top),
                        max=2.0 * top,
                    )
                else:
                    y = ChartAxis(
                        label=y_label, min=0.0, max=1.05 * top if top > 0 else 1.0
                    )
                plot = chart.plot(
                    row,
                    column,
                    x=ChartAxis(
                        label=self.axis_text(self.label_time, self.units["time"]),
                        min=0.0,
                        max=float(panel.tend),
                        ticks=np.arange(0, panel.tend + 1, panel.tick).tolist(),
                    ),
                    y=y,
                    legend=False,
                )
                if k == 0:
                    self._colorbar(plot, scan_data)
                default = None
                for k_par, (t, c, lower, upper) in enumerate(curves):
                    color = colors[k_par]
                    if np.isclose(scan_data["default"], par_vec[k_par]):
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
                    plot.curve(t, c, color=color, width=2.0)
                # the default on top
                if default is not None:
                    plot.curve(*default, color="black", width=2.0)

            figures[f"timecourse__{scan_key}"] = chart

        return figures

    def _summary(
        self, df: pd.DataFrame, key: str, unit: str, target: str
    ) -> tuple[Quantity, Quantity, Quantity]:
        """Get a parameter at the points of a scan, the median and the band of the draws.

        Returns:
            The values (the median of the draws in a run over them), and the
            lower and the upper quantile, the values without draws.
        """
        run = self.uncertainty
        if run is None:
            values = Q(df[key].to_numpy(dtype=float), unit).to(target)
            return values, values, values
        summary = summarize(df, key, run.quantiles)
        median, lower, upper = (
            Q(summary[column].to_numpy(), unit).to(target)
            for column in ["median", "lower", "upper"]
        )
        return median, lower, upper

    def _charts_pharmacokinetics(self) -> dict[str, Chart]:
        """Pharmacokinetic parameters over the scanned parameter.

        A row per analyte, lenvatinib and its metabolite M2 in plasma. A
        point whose AUC is extrapolated by more than `auc_extrap_warning` (in
        a run over the draws in any draw) is a diamond.
        """
        figures = {}
        ncols = max(len(keys) for keys in self.pk_parameters.values())
        for scan_key, scan_data in self.scan_map.items():
            substances = list(self.pk_parameters)
            chart = Chart(
                5 * 72 * ncols,
                5 * 72 * len(substances),
                rows=len(substances),
                columns=ncols,
                fonts=self._fonts(self.scan_font),
            )
            sim_key = f"scan_po_{scan_key}"
            res = self.results[f"task_{sim_key}"]
            df_all = self.pk_dfs[sim_key]
            x = self._scanned(res, scan_data["parameters"][0]).magnitude
            # the default black, as in the timecourses
            colors = [
                "black" if np.isclose(v, scan_data["default"]) else color
                for v, color in zip(x, self._colors(scan_data, x), strict=True)
            ]

            for krow, substance in enumerate(substances):
                df = df_all[df_all.substance == substance]
                warning = (
                    (df["auc_extrap_fraction"] > self.auc_extrap_warning)
                    .groupby(df["point"])
                    .any()
                    .to_numpy()
                )
                for k, pk_key in enumerate(self.pk_parameters[substance]):
                    y, y_lower, y_upper = self._summary(
                        df,
                        pk_key,
                        df[f"{pk_key}_unit"].iloc[0],
                        self.pk_units[pk_key],
                    )
                    legend = k == 0 and bool(warning.any())
                    plot = chart.plot(
                        krow,
                        k,
                        title=self.pk_names[substance],
                        x=ChartAxis(label=scan_data["label"], scale=scan_data["scale"]),
                        y=ChartAxis(
                            label=self.axis_text(
                                self.pk_labels[pk_key], self.pk_units[pk_key]
                            ),
                            min=0.0,
                            max=1.1 * float(np.nanmax(y_upper.magnitude)),
                        ),
                        legend=legend,
                        legend_swatches={
                            "auc_extrap": {
                                "line": "none",
                                "marker": "diamond",
                                "size": 9.0,
                                "marker_fill": "white",
                                "marker_edge": "black",
                                "marker_edge_width": 1.5,
                            }
                        }
                        if legend
                        else None,
                    )
                    plot.rule(
                        scan_data["default"],
                        orientation="vertical",
                        color="grey",
                        line="dashed",
                        width=1.5,
                    )
                    if self.uncertainty is not None:
                        plot.band(
                            x,
                            y_lower.magnitude,
                            y_upper.magnitude,
                            color="black",
                            fill_opacity=self.band_alpha,
                            line="none",
                        )
                    plot.curve(x, y.magnitude, color="black", width=2.0)
                    labelled = False
                    for kp, (xp, yp, color) in enumerate(
                        zip(x, y.magnitude, colors, strict=True)
                    ):
                        label = None
                        if warning[kp] and legend and not labelled:
                            label = f"AUC extrapolated > {100 * self.auc_extrap_warning:g} %"
                            labelled = True
                        plot.curve(
                            [xp],
                            [yp],
                            line="none",
                            marker="diamond" if warning[kp] else "circle",
                            size=9.0,
                            color=color,
                            marker_edge="black",
                            marker_edge_width=1.5,
                            label=label,
                            legend="auc_extrap" if label is not None else None,
                        )

            figures[f"pk_{scan_key}"] = chart

        return figures


if __name__ == "__main__":
    MODEL.run_experiments(
        LenvatinibParameterScan, output_dir=LenvatinibParameterScan.__name__
    )
