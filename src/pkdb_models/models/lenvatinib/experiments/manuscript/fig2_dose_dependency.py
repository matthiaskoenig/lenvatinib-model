"""Figure 2 of the manuscript: the dose dependency and the mass balance of lenvatinib.

Conventions of all figures: data are squares (mean or median with SD; the SD
is estimated from the SE, CI, IQR or range where not reported), simulations
are lines and simulated points circles. In a scan the colors follow the
colorbar and the reference individual is black (dashed vertical line in the
panels over the scanned value). Doses are oral and once daily unless stated
otherwise. The panel titles mark the data of the fits "(fit)" and all other
data "(validation)".

A, B: Yamada2011 on linear axes, single doses of 0.5 to 20 mg, first day (A),
and the last of the twice daily doses on day 14 (B), the colors of the dose. C,
D: Cmax and AUC over the dose, simulated for single doses of 0.5 to 32 mg (24
mg black), with the reported single-dose arms (fasted, no interacting drug, no
cirrhosis). E-O: the studies: Yamada2011 on logarithmic axes, day 1 (E) and day
14 (F); Nakamichi2015, 20 and 24 mg, days 1 and 15 (G, H); Hong2015a (I, J);
Backes2021 with paclitaxel, days 1 and 15 (K, L); patients with solid tumours,
Kitano2022 and Ikeda2016, days 1 and 15 (M, N); healthy subjects, 32 mg, QT
study (O). P: 24 mg once daily, day 14, total and unbound plasma lenvatinib of
a healthy subject and of a patient with advanced cancer (the cancer condition
of the PBPK library: less albumin and CYP3A4, more AGP). Q-T: mass balance
after 24 mg 14C-lenvatinib (Dubbelman2015): lenvatinib, M2 and total
radioactivity in plasma, urine and feces. U-X: the biomarkers VEGF, ANG2,
FGF19 and FGF23 of patients with HCC (Child-Pugh A, 75 kg) at the daily
trough for 4 to 24 mg (colors) and placebo (grey); Y-AB: their change on day
85 over the dose, vertical lines: the doses of REFLECT (8 mg below 60 kg, 12
mg from 60 kg).
"""

from collections.abc import Mapping
from typing import ClassVar, NamedTuple, override

from sbmlsim import Q
from sbmlsim.plot.chart import Chart, ChartAxis, LineType
from sbmlsim.simulation import Change, Scan, Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import CANCER_SEVERITY
from pkdb_models.models.lenvatinib.experiments.manuscript.base import (
    DOSE_SCAN,
    SEPARATOR,
)
from pkdb_models.models.lenvatinib.experiments.manuscript.dose_response import (
    DoseResponseFigure,
)
from pkdb_models.models.lenvatinib.experiments.manuscript.reported import (
    ARMS_BY_SID,
    SCAN_KEYS,
    reported_values,
)
from pkdb_models.models.lenvatinib.experiments.misc.pk_parameters import (
    COLORS,
    PKParametersExperiment,
)
from pkdb_models.models.lenvatinib.experiments.scans.scan_parameters import ScanSpec
from pkdb_models.models.lenvatinib.experiments.studies import (
    PMDA2015,
    Backes2021,
    Dubbelman2015,
    Hong2015a,
    Ikeda2016,
    Kitano2022,
    Nakamichi2015,
    Yamada2011,
)

#: the arms of a single dose whose parameters stand for the dose dependency:
#: fasted, capsules or tablets, without a perpetrator and without cirrhosis
#: (the arms of `ARMS` without rifampicin, the mixed fed groups of Li2020a and
#: the oral solution of Dubbelman2015)
EXCLUDED: frozenset[str] = frozenset(
    {"Shumaker2014a_single", "Li2020a_CC", "Li2020a_CT_TT"}
)

#: the daily doses of the panel of the cancer condition: the dose [mg] and
#: the days
DAILY_DOSE = 24.0
DAILY_DAYS = 14
#: the conditions of the panel of the cancer condition by the key of their
#: simulation: the label, the color and the severity of the cancer condition
CONDITIONS: dict[str, tuple[str, str, float]] = {
    "daily_healthy": ("healthy", "black", 0.0),
    "daily_cancer": ("cancer", "tab:red", CANCER_SEVERITY),
}

#: the fills of the squares and the lines of the doses of Nakamichi2015, 20 mg
#: open
FILLS: dict[int, str | None] = {20: "white", 24: None}
LINES: dict[int, LineType] = {20: "dashed", 24: "solid"}


class Series(NamedTuple):
    """A timecourse of a curated study: its simulation and its data."""

    study: str
    simulation: str
    dataset: str
    label: str
    dose: float
    sid: str = "Carm_lvn"
    #: the time of the last dose before the panel [hr]
    offset: float = 0.0
    marker: str = "square"
    #: the fill of the squares, open for the second study of a panel
    fill: str | None = None
    line: LineType = "solid"
    #: the color, the one of the dose on the scan without
    color: str | None = None


class Panel(NamedTuple):
    """A panel of timecourses of curated studies."""

    title: str
    label: str
    end: float
    tick: float
    series: tuple[Series, ...]
    log: bool = False
    #: the lower limit of a logarithmic axis
    low: float | None = None
    #: the upper limit of a linear axis, room for the legend above the curves
    high: float | None = None
    legend_loc: str = "upper right"
    #: the columns of the panel
    span: int = 1


def _hong(group: str, dose: float, label: str, offset: float = 0.0) -> Series:
    return Series("Hong2015a", group, f"{group}_lenvatinib", label, dose, offset=offset)


def _backes(dose: int, day: int) -> Series:
    group = f"LVN_{dose}_D{day}"
    return Series(
        "Backes2021",
        group,
        f"{group}_lenvatinib",
        f"{dose} mg",
        dose,
        offset=0.0 if day == 1 else 336.0,
    )


def _solid_tumors(day: int) -> tuple[Series, ...]:
    """Kitano2022 (20 mg) and Ikeda2016 (25 mg), patients with solid tumours."""
    kitano = "LVN20_D1" if day == 1 else "LVN20M_D15"
    ikeda = "LVN25_TUMOR_single" if day == 1 else "LVN25M_TUMOR_multi"
    offset = 0.0 if day == 1 else 336.0
    return (
        Series(
            "Kitano2022",
            kitano,
            f"{kitano}_lenvatinib",
            "Kitano2022, 20 mg",
            20,
            offset=offset,
            marker="square",
            fill="white",
            line="dashed",
        ),
        Series(
            "Ikeda2016",
            ikeda,
            f"{ikeda}_lenvatinib",
            "Ikeda2016, 25 mg",
            25,
            offset=offset,
        ),
    )


_QT = Series(
    "PMDA2015",
    "qt",
    "LVN32_qt_total_lenvatinib",
    "32 mg, healthy",
    32,
)

#: the substances of the mass balance study Dubbelman2015 (24 mg oral solution
#: of 14C-lenvatinib): the label, the color and the dataset of a tissue
_DUBBELMAN = (
    ("lenvatinib", "black", "lenvatinib", "lvn"),
    ("M2", "tab:blue", "m2", "lvn_m2"),
    ("total radioactivity", "tab:red", "lenvatinib_metabolites", "lvntot"),
)


def _dubbelman(
    tissue: str, prefix: str, substances: tuple[int, ...]
) -> tuple[Series, ...]:
    return tuple(
        Series(
            "Dubbelman2015",
            "control",
            f"{_DUBBELMAN[k][2]}_{tissue}",
            _DUBBELMAN[k][0],
            24,
            sid=f"{prefix}_{_DUBBELMAN[k][3]}",
            color=_DUBBELMAN[k][1],
        )
        for k in substances
    )


#: the panels I to T: the timecourses of the curated studies which no other
#: figure of the manuscript shows, by row
CURATED: tuple[tuple[Panel, ...], ...] = (
    (
        Panel(
            "Hong2015a, day 1",
            "plasma lenvatinib",
            24,
            4,
            (
                _hong("LVN8_sched2_single", 8, "8 mg"),
                _hong("LVN10_melanoma_single", 10, "10 mg, melanoma"),
                _hong("LVN12_sched2_single", 12, "12 mg"),
            ),
        ),
        Panel(
            "Hong2015a, cycle 2",
            "plasma lenvatinib",
            24,
            4,
            (
                _hong("LVN8M_sched2_multi", 8, "8 mg", offset=672.0),
                _hong("LVN10M_melanoma_multi", 10, "10 mg, melanoma", offset=672.0),
            ),
        ),
        Panel(
            "Backes2021, day 1",
            "plasma lenvatinib",
            8,
            2,
            tuple(_backes(dose, 1) for dose in (8, 12, 16, 20)),
            high=900.0,
        ),
        Panel(
            "Backes2021, day 15",
            "plasma lenvatinib",
            8,
            2,
            tuple(_backes(dose, 15) for dose in (8, 12, 16, 20)),
            high=1000.0,
        ),
    ),
    (
        Panel("patients, day 1", "plasma lenvatinib", 24, 4, _solid_tumors(1)),
        Panel("patients, day 15", "plasma lenvatinib", 24, 4, _solid_tumors(15)),
        Panel(
            "PMDA2015, QT study, 32 mg",
            "plasma lenvatinib",
            96,
            12,
            (_QT,),
            log=True,
            low=1.0,
        ),
    ),
    (
        Panel(
            "Dubbelman2015, plasma",
            "plasma",
            168,
            24,
            _dubbelman("plasma", "Carm", (0, 2)),
            log=True,
            low=1.0,
        ),
        Panel(
            "Dubbelman2015, M2 plasma",
            "plasma M2",
            24,
            4,
            _dubbelman("plasma", "Carm", (1,)),
        ),
        Panel(
            "Dubbelman2015, urine",
            "urine",
            240,
            48,
            _dubbelman("urine", "Aurine", (0, 1, 2)),
            log=True,
            low=0.001,
            legend_loc="lower right",
        ),
        Panel(
            "Dubbelman2015, feces",
            "feces",
            240,
            48,
            _dubbelman("feces", "Afeces", (0, 1, 2)),
            log=True,
            low=0.01,
            legend_loc="lower right",
        ),
    ),
)


class Fig2DoseDependency(DoseResponseFigure):
    """Figure 2: the dose dependency of lenvatinib, the scan of the dose and the studies."""

    figure_id = "Fig2"
    dose_biomarkers = True
    studies = (
        Yamada2011,
        Nakamichi2015,
        Hong2015a,
        Backes2021,
        Kitano2022,
        Ikeda2016,
        PMDA2015,
        Dubbelman2015,
    )
    scan_map: ClassVar[dict[str, ScanSpec]] = {"dose_scan": DOSE_SCAN}

    @override
    def chart(self) -> Chart:
        chart = self.new_chart(7, 4)
        scan = "dose_scan"

        # A, B: Yamada2011 on linear axes, the colorbar of the doses in A
        for column in range(2):
            self.study_panel(chart, scan, 0, column, "Carm_lvn", log=False)

        # C, D: Cmax and AUC over the dose with the reported ones
        values = reported_values(
            PKParametersExperiment(
                sid=PKParametersExperiment.__name__,
                data_path=self.data_path,
                ureg=self.ureg,
            )
        )
        arms = {
            sid: parameters
            for sid, parameters in values.items()
            if not (
                sid in EXCLUDED
                or ARMS_BY_SID[sid].fed
                or ARMS_BY_SID[sid].solution
                or ARMS_BY_SID[sid].cirrhosis
                or ARMS_BY_SID[sid].cyp3a4 != 1.0
            )
        }
        # the studies with an AUC are in the legend of D, the others in the
        # one of C: C above the low doses (its axis raised), D below the high
        # doses (its axis lowered)
        with_auc = {
            ARMS_BY_SID[sid].study
            for sid, parameters in arms.items()
            if "auc_inf" in parameters
        }
        for column, (parameter, letter, low, high, loc) in enumerate(
            (
                ("cmax", "C", None, 10000.0, "upper left"),
                ("auc_inf", "D", 1.0, None, "lower right"),
            ),
            start=2,
        ):
            pk_key = SCAN_KEYS[parameter]
            plot = chart.plot(
                0,
                column,
                title=f"{self.pk_labels[pk_key]} over the dose",
                x=ChartAxis(label="dose [mg]", scale="log", min=0.4, max=40),
                y=ChartAxis(
                    label=self.axis_text(self.pk_labels[pk_key], self.pk_units[pk_key]),
                    scale="log",
                    min=low,
                    max=high,
                ),
                legend=True,
                legend_loc=loc,
            )
            self.scan_parameter(plot, scan, pk_key)
            counts: dict[str, list[float]] = {}
            for sid, parameters in arms.items():
                if parameter in parameters:
                    counts.setdefault(ARMS_BY_SID[sid].study, []).append(
                        parameters[parameter].count
                    )
            labelled: set[str] = set()
            for sid, parameters in arms.items():
                arm = ARMS_BY_SID[sid]
                if parameter not in parameters:
                    continue
                shown = (arm.study in with_auc) == (letter == "D")
                self.reported_point(
                    plot,
                    arm.dose,
                    parameters[parameter],
                    color=COLORS[arm.study],
                    label=self.with_n(arm.study, counts[arm.study])
                    if shown and arm.study not in labelled
                    else None,
                )
                labelled.add(arm.study)
            self.letter(plot, letter)

        # E to H: Yamada2011 on logarithmic axes and Nakamichi2015
        for column in range(4):
            self.study_panel(chart, scan, 1, column, "Carm_lvn")

        # I to T: the timecourses of the studies which no other figure shows,
        # P the healthy subject and the patient with cancer
        for row, panels in enumerate(CURATED, start=2):
            column = 0
            for panel in panels:
                self.curated_panel(chart, scan, row, column, panel)
                column += panel.span
        self.cancer_panel(chart, 3, 3)
        # U to AB: the biomarkers of HCC over the dose
        self.biomarker_panels(chart, 5)
        return chart

    @override
    def own_simulations(self) -> Mapping[str, Scan | Simulation]:
        """Get 24 mg once daily over 14 days, healthy and with advanced cancer.

        And the daily doses of the biomarkers of HCC (`dose_simulations`).
        """
        times = [24.0 * day for day in range(DAILY_DAYS)]
        amount = {"PODOSE_lvn": Q(DAILY_DOSE, "mg")}
        return self.dose_simulations() | {
            key: Simulation(
                time_unit="hr",
                end=24.0 * DAILY_DAYS,
                preinit_changes={
                    **self.default_changes(),
                    "CA_severity": Q(severity, "dimensionless"),
                },
                changes=[Change(times[:1], amount), self.add_doses(times[1:], amount)],
            )
            for key, (_, _, severity) in CONDITIONS.items()
        }

    def cancer_panel(self, chart: Chart, row: int, column: int) -> None:
        """Draw the total and unbound lenvatinib of the last daily dose, healthy and with cancer."""
        offset = 24.0 * (DAILY_DAYS - 1)
        plot = chart.plot(
            row,
            column,
            title=f"{DAILY_DOSE:g} mg daily, day {DAILY_DAYS}",
            x=self.time_axis(24, 4),
            y=self.y_axis(
                "Carm_lvn", log=True, low=1.0, high=1.0e4, label="plasma lenvatinib"
            ),
            legend=True,
            legend_loc="upper right",
        )
        for key, (label, color, _) in CONDITIONS.items():
            for sid, line, kind in (
                ("Carm_lvn", "solid", "total"),
                ("Carm_free_lvn", "dashed", "unbound"),
            ):
                self.simulation_curve(
                    plot,
                    key,
                    sid,
                    color=color,
                    unit=self.units["Carm_lvn"],
                    line=line,
                    offset=offset,
                    start=0.0,
                    end=24.0,
                    label=f"{label}, {kind}",
                )
        self.letter(plot, "P")

    def curated_panel(
        self, chart: Chart, scan: str, row: int, column: int, panel: Panel
    ) -> None:
        """Draw a panel of the timecourses of curated studies with their simulations."""
        plot = chart.plot(
            row,
            column,
            column_span=panel.span,
            title=panel.title,
            x=self.time_axis(panel.end, panel.tick),
            y=(
                ChartAxis(
                    label=self.axis_text(panel.label, self.units[panel.series[0].sid]),
                    scale="log",
                    min=panel.low,
                )
                if panel.log
                else ChartAxis(
                    label=self.axis_text(panel.label, self.units[panel.series[0].sid]),
                    min=0.0,
                    max=panel.high,
                )
            ),
            legend=True,
            legend_loc=panel.legend_loc,
        )
        for series in panel.series:
            if series.color is not None:
                color = series.color
            else:
                (color,) = self.scan_colors(scan, [series.dose])
            key = f"{series.study}{SEPARATOR}{series.simulation}"
            self.simulation_curve(
                plot,
                key,
                series.sid,
                color=color,
                line=series.line,
                offset=series.offset,
                start=0.0,
                end=panel.end,
            )
            self.data_points(
                plot,
                f"{series.study}{SEPARATOR}{series.dataset}",
                color=color,
                marker=series.marker,
                fill=series.fill,
                unit=self.units[series.sid],
                offset=series.offset,
                log=panel.log,
                label=series.label,
            )
        self.letter(plot, "I")

    def study_panel(
        self,
        chart: Chart,
        scan: str,
        row: int,
        column: int,
        sid: str,
        *,
        log: bool = True,
    ) -> None:
        """Draw a variable of the simulations of a column of Yamada2011 or Nakamichi2015.

        The columns are the single doses of Yamada2011, the last of its twice
        daily doses on day 14 and the once daily doses of Nakamichi2015 on
        day 1 and day 15; the data of lenvatinib are drawn in the first row
        of the studies, the other variables have none. The Yamada2011
        columns are drawn on logarithmic axes or, with `log` false, on linear
        ones, the first of these with the colorbar of the doses.
        """
        data = sid == "Carm_lvn"
        letter = "ABCDEFGHIJKLMNOPQRSTUVWX"[4 * row + column]
        if column < 2:
            kind, end, tick = (("single", 168, 24), ("multiple", 12, 2))[column]
            if not log and kind == "single":
                # the linear axes show the absorption, the first day
                end, tick = 24, 4
            title = "Yamada2011, day 1" if kind == "single" else "Yamada2011, day 14"
            plot = chart.plot(
                row,
                column,
                title=title,
                x=self.time_axis(end, tick),
                y=(
                    self.y_axis(
                        sid,
                        log=log,
                        low=(0.1 if kind == "single" else 5) if log else None,
                    )
                    if data
                    else ChartAxis(
                        label=self.axis_text(self.labels[sid], self.units[sid]),
                        scale="log",
                        max_decades=4 if kind == "single" else 2,
                    )
                ),
                legend=False,
            )
            for group, dose in Yamada2011.doses.items():
                (color,) = self.scan_colors(scan, [dose])
                key = f"{Yamada2011.__name__}{SEPARATOR}{kind}_{group}"
                self.simulation_curve(plot, key, sid, color=color, end=end)
                if data:
                    self.data_points(
                        plot,
                        f"{key}_lenvatinib",
                        color=color,
                        log=log,
                        marker="square",
                    )
            if not log and kind == "single":
                self.scan_colorbar(plot, scan)
        else:
            day = ("D1", "D15")[column - 2]
            plot = chart.plot(
                row,
                column,
                title=f"Nakamichi2015, day {day[1:]}",
                x=self.time_axis(24, 4),
                y=self.y_axis(sid),
                legend=data,
                legend_loc="upper right",
            )
            # day 15 is drawn from the 15th dose at 336 hr
            offset = 0.0 if day == "D1" else 336.0
            for dose in (20, 24):
                (color,) = self.scan_colors(scan, [dose])
                key = f"{Nakamichi2015.__name__}{SEPARATOR}LVN_{dose}_{day}"
                self.simulation_curve(
                    plot,
                    key,
                    sid,
                    color=color,
                    line=LINES[dose],
                    offset=offset,
                    start=0,
                    end=24,
                    label=f"{dose} mg",
                )
                if data:
                    self.data_points(
                        plot,
                        f"{key}_lenvatinib",
                        color=color,
                        fill=FILLS[dose],
                        offset=offset,
                        label=f"{dose} mg",
                    )
        self.letter(plot, letter)


if __name__ == "__main__":
    MODEL.run_experiments(Fig2DoseDependency, output_dir=Fig2DoseDependency.__name__)
