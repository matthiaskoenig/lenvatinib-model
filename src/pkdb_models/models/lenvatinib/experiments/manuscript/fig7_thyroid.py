"""Figure 7 of the manuscript: differentiated thyroid cancer (DTC).

The PD component of the model (`models/model_pd.py`) gives the tumour in
three pools relative to its baseline volume: the viable tumour sensitive to
lenvatinib, the viable resistant tumour and the dead tissue. The inhibition
of VEGFR2 kills the sensitive tumour and slows the growth of the resistant
one; the dead tissue clears slowly. The SLD (RECIST 1.1) reads the whole
lesions, thyroglobulin (Tg) the viable tumour. The tumour is fitted to
SELECT (24 mg and placebo: the SLD and Tg medians of Robinson2016, the Tg
means of Tahara2017); all other data validate. Colors: the drug sensitivity
of the tumour, 0.1- to 10-fold of the fitted value (colorbar in L); black:
the fitted tumour. Biomarkers are drawn at the daily trough (pre-dose).

A: AUC at steady state, Studies 201 (24 mg) and 211 (18 mg). B, C: VEGF and
FGF23, lenvatinib and placebo (Tahara2017). D-F: Tg in SELECT (D), Study 201
(E) and in the SELECT patients with and without an objective response (F).
G: Tg against the viable tumour, the whole tumour and the SLD. H: the tumour
pools. I: SLD in SELECT. J: SLD over the sensitivity with the median maximal
change of the patients by the duration of their response (dashed). K: the
maximal change by the response (squares: patients, bars: medians) with the
predicted maximal change over the sensitivity (dashed). L: the maximal
change over the sensitivity; dashed: response (-30 %); circle and bar: the
median and 90 % range of the patients. M: the maximal change over the
duration of the treatment. N: the change at week 8 over the AUC; black: 4 to
24 mg. O, P: the largest and smallest tumours under lenvatinib and placebo
(Hayato2018). Q-T: the patients: every SELECT patient (n = 235) is mapped to
the sensitivity of its maximal change and a log-normal distribution is
fitted; the waterfall (Q, the bars in the colors of the maximal change as in
figure 8), the distribution (R), and the SLD (S) and Tg (T)
of the patients (median dashed; 25-75 % and 5-95 % bands). The SELECT
medians include only the patients still on treatment and lean to the
responders; dash-dotted (S): the median of the patients of the waterfall
still on treatment, each at the sensitivity of its own maximal change and
treated as long as in Robinson2016.

U-Y: the dose dependency of the patients of SELECT (advanced cancer, 75 kg), 4
to 24 mg once daily (colors), with the distribution of the sensitivity of R.
U: the SLD of the median patient per dose; dashed: the tumour fitted to the
median SLD of SELECT (squares, Robinson2016 with the interquartile range),
sensitivity 1; the median patient (sensitivity 0.63) shrinks less, as the
medians of SELECT are of the patients still on treatment (n falls from 261 to
25), which the median of the predicted patients still on treatment
(dash-dotted, as in S) matches. V: the maximal change over the dose, median
patient and 25 to 75 % of the patients. W: the exposure, the kinase
inhibition, VEGF, the shrinkage of the median patient and the response over
the dose, relative to 24 mg: the exposure grows with the dose, the effects
saturate. X: the objective response rate over the dose by RECIST 1.1, until
the end of the treatment and as of week 24 (dashed), with SELECT, Robinson2016
and Study 211 (18 against 24 mg, open squares, 95 % CI); dotted to the small
open squares: the observed response at the dose intensity of the trial. Y: the
patients without a progression at 24 and 18 mg (dashed): the progression of
the target lesions (20 % above the nadir; dotted, 24 mg) and an empirical
constant hazard of the events the model does not describe (new lesions,
non-target progression, deaths), fitted to the median PFS of SELECT (square at
50 %) and validated by the median of Study 211 (18 mg).
"""

from collections.abc import Mapping
from typing import ClassVar, override

import numpy as np
import pandas as pd
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot
from sbmlsim.simulation import Scan, Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments import sensitivity, tumor_charts
from pkdb_models.models.lenvatinib.experiments.manuscript.base import SEPARATOR
from pkdb_models.models.lenvatinib.experiments.manuscript.dose_response import (
    TUMOUR_SCANS,
    DoseResponseFigure,
)
from pkdb_models.models.lenvatinib.experiments.scans.scan_parameters import ScanSpec
from pkdb_models.models.lenvatinib.experiments.studies import (
    NCT00784303,
    NCT02702388,
    Hayato2018,
    Robinson2016,
    Tahara2017,
)

#: the weeks of the daily doses of the scan, the last Tg of Robinson2016
WEEKS = 96
#: the daily dose of SELECT [mg]
DOSE = 24.0
#: the factors of the drug sensitivity of the tumour of the scan
KD_FACTORS: tuple[float, ...] = (0.1, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0)
#: the scan of the drug sensitivity of the tumour, relative to the fitted value
KD_SCAN: ScanSpec = {
    "parameters": ("PD__kd_tumor",),
    "default": 1.0,
    "range": np.asarray(KD_FACTORS),
    "scale": "log",
    "units": "dimensionless",
    "label": "drug sensitivity of the tumour (fold)",
    "reference": "fitted tumour",
    "colormap": "RdPu",
    "ticks": {0.1: "0.1", 1.0: "1", 10.0: "10"},
}
#: the daily doses of the dose dependency at week 8 [mg]
DOSES: tuple[float, ...] = (4.0, 8.0, 10.0, 14.0, 18.0, 20.0, 24.0)
#: the week of the change of Robinson2016 Figure 3A
WEEK_AUC = 8
#: the short labels of the arms
SHORT: dict[str, str] = {"LEN24": "lenvatinib", "PBO": "placebo"}
#: the colors of the arms
LENVATINIB_COLOR = "black"
PLACEBO_COLOR = "tab:gray"
#: the color of the patients of the distribution of the drug sensitivity
POPULATION_COLOR = "tab:blue"
#: the colors of the pools of the tumour
POOL_COLORS: dict[str, str] = {
    "PD__Vs_tumor": "tab:red",
    "PD__Vr_tumor": "tab:blue",
    "PD__D_tumor": "tab:brown",
    "PD__V_tumor": "black",
}
#: the groups of Robinson2016 Figure 1, their positions, labels and colors
RESPONSE_GROUPS: dict[str, tuple[float, str, str]] = {
    "LVN_R24": (1.0, "response >= 24 weeks", tumor_charts.RESPONSE_DARK),
    "LVN_Rlt24": (2.0, "response < 24 weeks", tumor_charts.RESPONSE_LIGHT),
    "LVN_nonR_eval": (3.0, "no response", tumor_charts.PROGRESSION),
}


#: the short labels of the response groups of Tahara2017 in a legend
RESPONSE_SHORT = {"CRPR": "CR/PR", "other": "no CR/PR"}


class Fig7Thyroid(DoseResponseFigure):
    """Figure 7: the thyroid tumour, its biomarkers, thyroglobulin and size."""

    cancer = True

    figure_id = "Fig7"
    pk_of_scans = False
    studies = (Tahara2017, Robinson2016, NCT00784303, NCT02702388, Hayato2018)
    scan_map: ClassVar[dict[str, ScanSpec]] = {
        "kd_scan": KD_SCAN,
        "dose_thyroid": TUMOUR_SCANS["dose_thyroid"],
    }
    dose_diseases = ("thyroid",)

    @override
    def simulations(self) -> Mapping[str, Scan | Simulation]:
        # the scan of the sensitivity only colors the factors, it is not simulated
        return {
            key: simulation
            for key, simulation in super().simulations().items()
            if not key.startswith("scan_po_")
        }

    @override
    def own_simulations(self) -> dict[str, Scan | Simulation]:
        """Get the scan of the sensitivity and the doses to week 8."""
        kd, emax = self.fitted_tumour()
        simulations: dict[str, Scan | Simulation] = {}
        for factor in KD_FACTORS:
            simulations[self.to_sid(f"kd_{factor:g}")] = self.daily_simulation(
                DOSE,
                7 * WEEKS,
                {
                    # the scan is drawn without bands, the fitted tumour with them
                    **({} if factor == 1.0 else self.fitted_values()),
                    "PD__kd_tumor": self.Q_(kd * factor, "1/min"),
                    "PD__Emax_growth_tumor": self.Q_(emax * factor, "dimensionless"),
                },
                drawn=factor == 1.0,
            )
        for dose in DOSES:
            simulations[self.to_sid(f"dose_{dose:g}")] = self.daily_simulation(
                dose, 7 * WEEK_AUC + 1
            )
        simulations.update(self.sensitivity_grid(DOSE, 7 * WEEKS))
        simulations.update(self.dose_simulations())
        return simulations

    # --- the distribution of the drug sensitivity ---------------------------
    def _population(self) -> tuple[np.ndarray, np.ndarray, sensitivity.Distribution]:
        """Get the maximal changes of the grid, the patients and their distribution.

        The patients are the 235 of Robinson2016 Figure 3B with their maximal
        change of the SLD, nearly all of the 261 of the lenvatinib arm, and
        the duration of their treatment, the end of their assessments: the
        maximal changes of the grid are those until the end of the treatment
        of each patient (one row per patient).
        """
        t = self._population_weeks()
        df = self._table("Fig3B", "Robinson2016")
        weeks = self.Q_(df["x"].to_numpy(dtype=float), "month").to("week").magnitude
        changes = sensitivity.maximal_changes(
            t,
            self.grid_readout("PD__SLD_relchange", t, unit="percent"),
            ends=np.minimum(weeks, WEEKS),
        )
        values = df["y"].to_numpy(dtype=float)
        return changes, values, sensitivity.fit(changes, values)

    @staticmethod
    def _population_weeks() -> np.ndarray:
        return np.linspace(0.0, WEEKS, 4 * WEEKS + 1)

    def _population_waterfall(self, plot: ChartPlot) -> None:
        """Q: the maximal change of the patients with the predicted waterfall."""
        changes, values, distribution = self._population()
        patients = tumor_charts.change_waterfall(plot, values, labels=True)
        self.mark_data(plot, "Robinson2016", "Fig3B")
        self.predicted_waterfall(
            plot, distribution, changes, values.size, color=POPULATION_COLOR
        )
        self.minimum_rule(plot, self.to_sid("kd_1"), xmax=patients)

    def _population_distribution(self, plot: ChartPlot) -> None:
        """R: the sensitivity of the patients and its distribution."""
        changes, values, distribution = self._population()
        self.distribution_points(
            plot,
            changes,
            values,
            distribution,
            color=POPULATION_COLOR,
            label="Robinson2016",
        )

    def _population_readout(
        self, plot: ChartPlot, sid: str, *, label: bool = False
    ) -> None:
        """S, T: a readout of the patients of the distribution over the time."""
        _, _, distribution = self._population()
        t = self._population_weeks()
        patients = sensitivity.population(
            distribution, self.grid_readout(sid, t, unit="percent")
        )
        self.population_bands(
            plot,
            t,
            patients,
            color=POPULATION_COLOR,
            label="patients (median)" if label else None,
        )
        self.simulation_curve(
            plot,
            self.to_sid("kd_1"),
            sid,
            color=LENVATINIB_COLOR,
            unit="percent",
            time_unit="week",
            label="typical patient" if label else None,
        )

    def _sld_change(self, simulation: str) -> tuple[np.ndarray, np.ndarray]:
        """Get the change of the SLD [%] over the weeks of a simulation."""
        return self.timecourse(simulation, "PD__SLD_relchange", unit="percent")

    def _tg_201(self, plot: ChartPlot) -> None:
        """E: thyroglobulin of Study 201 over the scan."""
        for factor, simulation, color in self._scan():
            self.band_curve(
                plot,
                simulation,
                "PD__Tg_relchange",
                unit="percent",
                color=color,
                width=2.0 if factor == 1.0 else 1.5,
                end=NCT00784303.weeks,
                bands=factor == 1.0,
            )
        NCT00784303.draw_tg(self, plot)
        self.mark_validation(plot)

    def _auc_counts(self) -> list[float]:
        """Get the number of patients of the groups of the AUC at steady state."""
        counts: list[float] = []
        for study, table, groups in (
            (NCT00784303, "TabOM2", NCT00784303.auc_groups),
            (NCT02702388, "TabOM10", NCT02702388.groups.values()),
        ):
            df = self.load_dataframe(table, study=study.__name__)
            counts.extend(
                float(df[df["group"] == group]["count"].iloc[0]) for group in groups
            )
        return counts

    def _auc_steady_state(self, plot: ChartPlot) -> None:
        """A: the AUC at steady state of Studies 201 and 211."""
        self.mark_validation(plot)
        groups = [
            (row, self._study(NCT00784303, "LEN24"), NCT00784303.day_auc)
            for row in NCT00784303.auc_data(self)
        ] + [
            (row, self._study(NCT02702388, "LEN18"), NCT02702388.day_auc)
            for row in NCT02702388.auc_data(self)
        ]
        for k, ((_, center, sd), simulation, day) in enumerate(groups):
            tumor_charts.summary_point(
                plot,
                k + 1.0,
                center,
                sd,
                label=self.with_n("data (median or mean, SD)", self._auc_counts())
                if k == 0
                else None,
            )
            self.level_draws(
                plot,
                k + 1.0,
                self.auc_day_draws(simulation, day),
                label="simulation" if k == 0 else None,
            )

    def _auc_axis(self) -> ChartAxis:
        labels = [row[0] for row in NCT00784303.auc_data(self)] + [
            row[0] for row in NCT02702388.auc_data(self)
        ]
        return ChartAxis(
            label="",
            min=0.4,
            max=len(labels) + 0.6,
            ticks=[k + 1.0 for k in range(len(labels))],
            tick_labels=labels,
        )

    def _change_axis(self, label: str) -> ChartAxis:
        """Get the axis of a change from baseline in percent."""
        return ChartAxis(label=f"{label} change [%]")

    def _weeks(self) -> ChartAxis:
        return self.time_axis(WEEKS, 16, unit="week")

    def _study(self, study: type, key: str) -> str:
        return f"{study.__name__}{SEPARATOR}{self.to_sid(key)}"

    def _sld(self, plot: ChartPlot, *, label: bool) -> None:
        """I: the SLD of Robinson2016."""
        self.simulation_curve(
            plot,
            self._study(Robinson2016, "LEN24"),
            "PD__SLD_relchange",
            color=LENVATINIB_COLOR,
            unit="percent",
            time_unit="week",
            label="24 mg/day" if label else None,
        )
        self.data_points(
            plot,
            self._study(Robinson2016, "SLD_LEN24"),
            color=LENVATINIB_COLOR,
            marker="square",
            label="Robinson2016 (median)" if label else None,
            unit="percent",
            time_unit="week",
        )

    def _tg(self, plot: ChartPlot, *, label: bool) -> None:
        """D: Tg of both arms.

        Lenvatinib is the simulation of Robinson2016, whose data reach week 96,
        the same 24 mg daily as the arm of Tahara2017 (to week 32).
        """
        simulations = {
            "LEN24": self._study(Robinson2016, "LEN24"),
            "PBO": self._study(Tahara2017, "PBO"),
        }
        for arm, color in (("LEN24", LENVATINIB_COLOR), ("PBO", PLACEBO_COLOR)):
            self.simulation_curve(
                plot,
                simulations[arm],
                "PD__Tg_relchange",
                color=color,
                unit="percent",
                time_unit="week",
                label=SHORT[arm] if label else None,
            )
            self.data_points(
                plot,
                self._study(Tahara2017, f"Tg_{arm}"),
                color=color,
                marker="square",
                label=f"Tahara2017 {SHORT[arm]}" if label else None,
                unit="percent",
                time_unit="week",
            )
        self.data_points(
            plot,
            self._study(Robinson2016, "Tg_LEN24"),
            color=LENVATINIB_COLOR,
            marker="square",
            fill="white",
            label="Robinson2016 lenvatinib" if label else None,
            unit="percent",
            time_unit="week",
        )

    def _pools(self, plot: ChartPlot, *, label: bool) -> None:
        """H: the pools of the tumour under lenvatinib."""
        for sid, color in POOL_COLORS.items():
            self.simulation_curve(
                plot,
                self.to_sid("kd_1"),
                sid,
                color=color,
                unit="dimensionless",
                time_unit="week",
                label=self.labels[sid] if label else None,
            )

    def _link(self, plot: ChartPlot, *, label: bool) -> None:
        """G: Tg against the volume and the SLD of the tumour."""
        simulation = self.to_sid("kd_1")
        _, tg = self.timecourse(simulation, "PD__Tg_ratio", unit="dimensionless")
        for sid, color, name in (
            ("PD__V_viable_tumor", "tab:orange", "viable tumour volume"),
            ("PD__V_tumor", "black", "tumour volume"),
            ("PD__SLD_ratio", "tab:cyan", "tumour size (SLD)"),
        ):
            _, x = self.timecourse(simulation, sid, unit="dimensionless")
            plot.curve(x, tg, color=color, width=2.0, label=name if label else None)
        plot.curve([0.0, 1.0], [0.0, 1.0], color="grey", line="dotted", width=1.0)

    def _kd_scan(self, plot: ChartPlot, sid: str) -> None:
        """F, J: the timecourses of the scan of the drug sensitivity."""
        colors = self.scan_colors("kd_scan", KD_FACTORS)
        for factor, color in zip(KD_FACTORS, colors, strict=True):
            self.band_curve(
                plot,
                self.to_sid(f"kd_{factor:g}"),
                sid,
                color="black" if factor == 1.0 else color,
                unit="percent",
                width=2.0 if factor == 1.0 else 1.5,
                bands=factor == 1.0,
            )

    def _table(self, fig_id: str, study: str) -> pd.DataFrame:
        return self.load_dataframe(fig_id, study=study)

    # --- the simulations -------------------------------------------------------
    def _scan(self) -> list[tuple[float, str, str]]:
        """Get the factors of the scan, their simulations and colors."""
        colors = self.scan_colors("kd_scan", KD_FACTORS)
        return [
            (factor, self.to_sid(f"kd_{factor:g}"), "black" if factor == 1.0 else color)
            for factor, color in zip(KD_FACTORS, colors, strict=True)
        ]

    def _auc_and_change(self, simulation: str) -> tuple[float, float]:
        """Get the AUC [nM*hr] over the last day of week 8 and the change of the SLD [%] then."""
        t, c = self.timecourse(simulation, "Carm_lvn", unit="nM", time_unit="hr")
        end = 24.0 * 7 * WEEK_AUC
        window = (t >= end - 24.0) & (t <= end)
        auc = float(np.trapezoid(c[window], t[window]))
        tw, sld = self._sld_change(simulation)
        return auc, float(np.interp(WEEK_AUC, tw, sld))

    # --- the panels ------------------------------------------------------------
    def _maximal_change(self, plot: ChartPlot) -> None:
        """K: the maximal change by the response against the scan."""
        df = self._table("Fig1", "Robinson2016")
        self.mark_data(plot, "Robinson2016", "Fig1")
        rng = np.random.default_rng(1)
        for group, (x, label, color) in RESPONSE_GROUPS.items():
            rows = df[df["group"] == group]
            single = rows[rows["count"] == 1]["mean"].to_numpy(dtype=float)
            plot.curve(
                x + rng.uniform(-0.2, 0.2, single.size),
                single,
                line="none",
                marker="square",
                size=5.0,
                color=color,
                marker_edge="black",
                marker_edge_width=0.5,
                label=self.with_n(label, single.size),
            )
            median = rows["median"].dropna().to_numpy(dtype=float)
            if median.size:
                plot.curve(
                    [x - 0.35, x + 0.35],
                    [median[0], median[0]],
                    color="black",
                    width=3.0,
                    label="median" if x == 1.0 else None,
                )
        for factor, simulation, color in self._scan():
            self.minimum_rule(
                plot,
                simulation,
                xmax=3.6,
                color=color,
                line="dashed",
                bands=factor == 1.0,
                label="model, by sensitivity" if factor == 1.0 else None,
            )

    def _by_sensitivity(self, plot: ChartPlot) -> None:
        """L: the maximal change over the drug sensitivity with the patients.

        The maximal change until week 96 over the grid of the sensitivity
        (line), the factors of the scan of F, J, K and M (points in their
        colors, with the colorbar of the scan), the objective response (-30 %,
        dashed) and the median and the 90 % range of the sensitivity of the
        patients of SELECT (R).
        """
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        plot.rule(-30.0, color="grey", line="dashed", width=1.0)
        plot.rule(1.0, orientation="vertical", color="grey", line="dotted", width=1.0)
        t = self._population_weeks()
        changes = sensitivity.maximal_changes(
            t, self.grid_readout("PD__SLD_relchange", t, unit="percent")
        )
        plot.curve(list(sensitivity.FACTORS), changes, color="black", width=2.0)
        for factor, simulation, color in self._scan():
            tw, sld = self._sld_change(simulation)
            window = tw >= sensitivity.FIRST_ASSESSMENT
            plot.curve(
                [factor],
                [float(np.min(sld[window]))],
                line="none",
                marker="circle",
                size=7.0,
                color=color,
                marker_edge="black",
                marker_edge_width=0.5,
            )
        _, _, distribution = self._population()
        low, median, high = (distribution.factor(q) for q in (0.05, 0.5, 0.95))
        plot.curve(
            [low, high],
            [35.0, 35.0],
            color=POPULATION_COLOR,
            width=2.0,
        )
        plot.curve(
            [median],
            [35.0],
            line="none",
            marker="circle",
            size=7.0,
            color=POPULATION_COLOR,
            marker_edge="black",
            marker_edge_width=0.5,
            label=f"patients {distribution.describe()}",
        )
        self.scan_colorbar(plot, "kd_scan", loc="lower left")

    def _auc(self, plot: ChartPlot) -> None:
        """N: the change at week 8 against the AUC."""
        df = self._table("Fig3A", "Robinson2016")
        self.mark_data(plot, "Robinson2016", "Fig3A")
        plot.curve(
            self.lvn_molar(df["x"], df["x_unit"].iloc[0], "nM*hr"),
            df["y"].to_numpy(dtype=float),
            line="none",
            marker="square",
            size=4.0,
            color="tab:gray",
            marker_edge="black",
            marker_edge_width=0.5,
            label=self.with_n("Robinson2016 patients", len(df)),
        )
        points = [self._auc_and_change(self.to_sid(f"dose_{d:g}")) for d in DOSES]
        plot.curve(
            [p[0] for p in points],
            [p[1] for p in points],
            color="black",
            marker="circle",
            size=5.0,
            label="4 to 24 mg/day",
        )
        auc = points[-1][0]
        for _, simulation, color in self._scan():
            t, sld = self._sld_change(simulation)
            plot.curve(
                [auc],
                [float(np.interp(WEEK_AUC, t, sld))],
                line="none",
                marker="circle",
                size=7.0,
                color=color,
                marker_edge="black",
                marker_edge_width=0.5,
            )

    def _duration(self, plot: ChartPlot) -> None:
        """M: the maximal change against the duration of the treatment."""
        df = self._table("Fig3B", "Robinson2016")
        self.mark_data(plot, "Robinson2016", "Fig3B")
        plot.curve(
            df["x"].to_numpy(dtype=float),
            df["y"].to_numpy(dtype=float),
            line="none",
            marker="square",
            size=4.0,
            color="tab:gray",
            marker_edge="black",
            marker_edge_width=0.5,
            label=self.with_n("Robinson2016 patients", len(df)),
        )
        for _, simulation, color in self._scan():
            t, sld = self._sld_change(simulation)
            months = self.Q_(t, "week").to("month").magnitude
            plot.curve(months, np.minimum.accumulate(sld), color=color, width=1.5)

    @override
    def chart(self) -> Chart:
        chart = self.new_chart(7, 4)
        # the panels: the PK (A), the biomarkers of the PD (B, C), thyroglobulin
        # (D to G), the tumour (H to P), the patients of the distribution of
        # the drug sensitivity (Q to T) and the dose dependency (U to Y)
        letters = iter("ABCDEFGHIJKLMNOPQRST")

        def letter(plot: ChartPlot) -> None:
            self.letter(plot, next(letters))

        # A: the AUC at steady state
        plot = chart.plot(
            0,
            0,
            title="AUC at steady state, DTC",
            x=self._auc_axis(),
            y=ChartAxis(label="AUC lenvatinib [nM·h]", min=0.0, max=24000.0),
            legend=True,
            legend_loc="upper right",
        )
        self._auc_steady_state(plot)
        letter(plot)

        # B, C: the biomarkers of Tahara2017
        for column, marker in ((1, "VEGF"), (2, "FGF23")):
            plot = chart.plot(
                0,
                column,
                title=f"{marker}, DTC, Tahara2017",
                x=self.time_axis(32, 8, unit="week"),
                y=ChartAxis(label=f"{marker} change [%]", min=-50.0, max=200.0),
                legend=column == 1,
                legend_loc="upper right",
            )
            plot.rule(0.0, color="grey", line="dotted", width=1.0)
            for arm, color in (("LEN24", LENVATINIB_COLOR), ("PBO", PLACEBO_COLOR)):
                self.simulation_curve(
                    plot,
                    self._study(Tahara2017, arm),
                    f"PD__{marker}_relchange",
                    color=color,
                    unit="percent",
                    time_unit="week",
                    label=SHORT[arm] if column == 1 else None,
                )
                self.data_points(
                    plot,
                    self._study(Tahara2017, f"{marker}_{arm}"),
                    color=color,
                    marker="square",
                    label=f"Tahara2017 {SHORT[arm]}" if column == 1 else None,
                    unit="percent",
                    time_unit="week",
                )
            letter(plot)

        # D: thyroglobulin of SELECT
        plot = chart.plot(
            0,
            3,
            title="thyroglobulin, DTC, SELECT",
            x=self._weeks(),
            y=ChartAxis(label="Tg change [%]", min=-100.0, max=300.0),
            legend=True,
            legend_loc="upper right",
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        self._tg(plot, label=True)
        letter(plot)

        # E: thyroglobulin of Study 201
        plot = chart.plot(
            1,
            0,
            title="thyroglobulin, DTC, Study 201",
            x=self.time_axis(NCT00784303.weeks, 12, unit="week"),
            y=ChartAxis(label="Tg change [%]", min=-100.0, max=150.0),
            legend=True,
            legend_loc="upper right",
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        self._tg_201(plot)
        letter(plot)

        # F: thyroglobulin by the drug sensitivity of the tumour
        plot = chart.plot(
            1,
            1,
            title="Tg by sensitivity, DTC",
            x=self._weeks(),
            y=ChartAxis(label="Tg change [%]", min=-100.0, max=100.0),
            legend=True,
            legend_loc="upper right",
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        self._kd_scan(plot, "PD__Tg_relchange")
        for group, (color, symbol) in Tahara2017.response_styles.items():
            self.data_points(
                plot,
                self._study(Tahara2017, f"Tg_{group}"),
                color=color,
                marker=symbol,
                label=f"Tahara2017, {RESPONSE_SHORT[group]}",
                unit="percent",
                time_unit="week",
            )
        letter(plot)

        # G: thyroglobulin against the tumour
        plot = chart.plot(
            1,
            2,
            title="thyroglobulin and tumour, DTC",
            x=ChartAxis(label="tumour / baseline", min=0.0, max=1.0),
            y=ChartAxis(label="Tg / baseline", min=0.0, max=1.0),
            legend=True,
            legend_loc="upper left",
        )
        self._link(plot, label=True)
        letter(plot)

        # H: the pools of the tumour
        plot = chart.plot(
            1,
            3,
            title="tumour pools, DTC, 24 mg/day",
            x=self._weeks(),
            y=ChartAxis(label="volume / baseline", min=0.0),
            legend=True,
            legend_loc="upper right",
        )
        self._pools(plot, label=True)
        letter(plot)

        # I: the tumour size of Robinson2016
        plot = chart.plot(
            2,
            0,
            title="tumour size, DTC, Robinson2016",
            x=self._weeks(),
            y=self._change_axis("SLD"),
            legend=True,
            legend_loc="upper right",
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        self._sld(plot, label=True)
        letter(plot)

        # J: the tumour size by the drug sensitivity
        plot = chart.plot(
            2,
            1,
            title="tumour size by sensitivity, DTC",
            x=self._weeks(),
            y=ChartAxis(label="SLD change [%]", min=-100.0, max=50.0),
            legend=True,
            legend_loc="upper left",
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        self._kd_scan(plot, "PD__SLD_relchange")
        for group, color in Robinson2016.response_colors.items():
            plot.rule(
                Robinson2016.maximal_change_medians[group],
                color=color,
                line="dashed",
                width=1.5,
                label=f"median, {Robinson2016.response_labels[group]}",
            )
        letter(plot)

        # K: the maximal change by the response
        plot = chart.plot(
            2,
            2,
            title="best change by response, DTC",
            x=ChartAxis(
                label="response",
                min=0.4,
                max=3.6,
                ticks=[1.0, 2.0, 3.0],
                tick_labels=[">= 24 wk", "< 24 wk", "none"],
            ),
            y=ChartAxis(label="maximal SLD change [%]", min=-100.0, max=70.0),
            legend=True,
            legend_loc="upper left",
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        self._maximal_change(plot)
        letter(plot)

        # L: the maximal change over the drug sensitivity, the colors of the
        # scan of F, J, K and M
        plot = chart.plot(
            2,
            3,
            title="maximal change by sensitivity, DTC",
            x=ChartAxis(
                label="drug sensitivity of the tumour (fold)",
                scale="log",
                min=0.01,
                max=10.0,
            ),
            y=ChartAxis(label="maximal SLD change [%]", min=-100.0, max=70.0),
            legend=True,
            legend_loc="upper right",
        )
        self._by_sensitivity(plot)
        letter(plot)

        # M: the maximal change by the duration of the treatment
        plot = chart.plot(
            3,
            0,
            title="maximal change by duration, DTC",
            x=ChartAxis(label="duration of treatment [month]", min=0.0, max=24.0),
            y=ChartAxis(label="maximal SLD change [%]", min=-100.0, max=70.0),
            legend=True,
            legend_loc="upper right",
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        self._duration(plot)
        letter(plot)

        # N: the exposure and the response at week 8
        plot = chart.plot(
            3,
            1,
            title="AUC and response, DTC, week 8",
            x=ChartAxis(label="AUC lenvatinib [nM·h]", min=0.0),
            y=ChartAxis(label="SLD change at week 8 [%]", min=-80.0, max=40.0),
            legend=True,
            legend_loc="upper right",
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        self._auc(plot)
        letter(plot)

        # O, P: the largest and the smallest tumour of Hayato2018
        for column, arm in ((2, "LEN24"), (3, "PBO")):
            plot = chart.plot(
                3,
                column,
                title=f"Hayato2018, DTC, {Hayato2018.titles[arm]}",
                x=self.time_axis(Hayato2018.weeks, 8, unit="week"),
                y=ChartAxis(label="SLD [mm]", scale="log", min=0.1, max=1000.0),
                legend=True,
                legend_loc="lower left",
            )
            Hayato2018.draw(self, plot, arm, self._study(Hayato2018, arm))
            self.mark_validation(plot)
            letter(plot)

        # Q: the maximal change of the patients and the predicted waterfall
        plot = chart.plot(
            4,
            0,
            title="maximal change, DTC, Robinson2016",
            x=ChartAxis(label="patients", min=0.0),
            y=ChartAxis(label="maximal SLD change [%]", min=-100.0, max=70.0),
            legend=True,
            legend_loc="upper right",
        )
        self._population_waterfall(plot)
        # the patients of the waterfall, below its first, growing tumours
        plot.text(
            0.03,
            0.06,
            f"n={self._population()[1].size}",
            coordinates="axes",
            anchor="start",
            size=13.0,
        )
        letter(plot)

        # R: the distribution of the drug sensitivity
        plot = chart.plot(
            4,
            1,
            title="sensitivity of the patients, DTC",
            x=ChartAxis(
                label="drug sensitivity of the tumour (fold)",
                scale="log",
                min=0.01,
                max=100.0,
            ),
            y=ChartAxis(label="fraction of patients", min=0.0, max=1.0),
            legend=True,
            legend_loc="upper left",
        )
        plot.rule(1.0, orientation="vertical", color="grey", line="dotted", width=1.0)
        self._population_distribution(plot)
        letter(plot)

        # S: the SLD of the patients
        plot = chart.plot(
            4,
            2,
            title="SLD of the patients, DTC",
            x=self._weeks(),
            y=ChartAxis(label="SLD change [%]", min=-100.0, max=80.0),
            legend=True,
            legend_loc="upper right",
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        self._population_readout(plot, "PD__SLD_relchange", label=True)
        # the medians of SELECT are of the patients still on treatment
        weeks, medians, _ = self.select_on_treatment()
        plot.curve(
            weeks,
            medians,
            color=LENVATINIB_COLOR,
            width=2.0,
            line="dashdot",
            label="patients on treatment (median)",
        )
        self.data_points(
            plot,
            self._study(Robinson2016, "SLD_LEN24"),
            color=LENVATINIB_COLOR,
            marker="square",
            label="Robinson2016 (median)",
            unit="percent",
            time_unit="week",
        )
        letter(plot)

        # T: thyroglobulin of the patients
        plot = chart.plot(
            4,
            3,
            title="Tg of the patients, DTC",
            x=self._weeks(),
            y=ChartAxis(label="Tg change [%]", min=-100.0, max=150.0),
            legend=True,
            legend_loc="upper right",
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        self._population_readout(plot, "PD__Tg_relchange")
        self.data_points(
            plot,
            self._study(Robinson2016, "Tg_LEN24"),
            color=LENVATINIB_COLOR,
            marker="square",
            fill="white",
            label="Robinson2016 (median)",
            unit="percent",
            time_unit="week",
        )
        self.data_points(
            plot,
            self._study(Tahara2017, "Tg_LEN24"),
            color=LENVATINIB_COLOR,
            marker="square",
            label="Tahara2017 (mean)",
            unit="percent",
            time_unit="week",
        )
        letter(plot)

        # U to Y: the dose dependency of the tumour of the patients
        # (the legends of U, X and Y in the cells right of them)
        self.add_median_patient(chart, 5, 0, "thyroid")
        self.add_maximal_change(chart, 5, 2, "thyroid")
        self.add_dose_response(chart, 5, 3, "thyroid")
        self.add_response_rate(chart, 6, 0, "thyroid")
        self.add_progression(chart, 6, 2, "thyroid", legend_loc="beside")
        return chart


if __name__ == "__main__":
    MODEL.run_experiments(Fig7Thyroid, output_dir=Fig7Thyroid.__name__)
