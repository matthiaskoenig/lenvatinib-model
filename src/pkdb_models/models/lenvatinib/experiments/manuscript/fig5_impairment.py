"""Figure 5 of the manuscript: lenvatinib in hepatic and renal impairment.

A-D: a single dose of 24 mg over the Child-Pugh class (healthy black to CPC):
plasma lenvatinib (A), AUC and Cmax relative to healthy with Shumaker2015 and
Ikeda2016 (B, C) and M2 (D). E, F: Shumaker2015, total and unbound lenvatinib.
G, H: Ikeda2016, HCC (CPA, CPB) and other solid tumours, days 1 and 15. I-L:
the predictions of the patients over the Child-Pugh class, the labelled daily
doses (DTC 24 mg, HCC 12 mg) over 52 weeks: the biomarkers of HCC on day 85
(I), the tumour size of DTC (J, SLD of RECIST 1.1) and of HCC (K, viable SLD of
mRECIST) and its maximal change (L). M-P: a single dose of 24 mg over the renal
function (0.1- to 2-fold of the normal GFR): plasma lenvatinib (M), AUC and
Cmax relative to normal with PMDA2015 (N, O) and lenvatinib and its metabolites
in urine (P). Q, R: PMDA2015, total and unbound lenvatinib over three days. S,
T: the predictions over the renal function, the biomarkers of DTC on day 85 (S)
and the maximal change of the tumour (T). The error bars of a ratio combine the
SDs of both arms.
"""

from collections.abc import Mapping
from typing import ClassVar, override

from sbmlsim.plot.chart import Chart
from sbmlsim.simulation import Scan, Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.manuscript.base import (
    SEPARATOR,
    ManuscriptFigure,
)
from pkdb_models.models.lenvatinib.experiments.manuscript.reported import (
    ARMS_BY_SID,
    SCAN_KEYS,
    Ratio,
    Value,
    ratio,
    ratio_counts,
    reported_values,
)
from pkdb_models.models.lenvatinib.experiments.misc.pk_parameters import (
    COLORS,
    PKParametersExperiment,
)
from pkdb_models.models.lenvatinib.experiments.scans.scan_parameters import (
    LenvatinibParameterScan,
    ScanSpec,
)
from pkdb_models.models.lenvatinib.experiments.studies import (
    PMDA2015,
    Ikeda2016,
    Shumaker2015,
)

#: the arms with cirrhosis against the reference arm of their study
RATIOS: tuple[Ratio, ...] = (
    Ratio("Shumaker2015_mild", "Shumaker2015_normal", 1.0, "Shumaker2015"),
    Ratio("Shumaker2015_moderate", "Shumaker2015_normal", 2.0, "Shumaker2015"),
    Ratio("Shumaker2015_severe", "Shumaker2015_normal", 3.0, "Shumaker2015"),
    Ratio("Ikeda2016_CPA_12", "Ikeda2016_TUMOR_12", 1.0, "Ikeda2016"),
    Ratio("Ikeda2016_CPB_12", "Ikeda2016_TUMOR_12", 2.0, "Ikeda2016"),
)
#: the arms with renal impairment against the normal renal function, at
#: the renal function of their simulation
RENAL_RATIOS: tuple[Ratio, ...] = tuple(
    Ratio(
        f"PMDA2015_{group}",
        "PMDA2015_normal",
        ARMS_BY_SID[f"PMDA2015_{group}"].renal,
        "PMDA2015",
    )
    for group in ("mild", "moderate", "severe")
)
#: the Child-Pugh severity of the groups of the studies
SEVERITY: dict[str, float] = {
    "normal": 0.0,
    "mild": 1.0,
    "moderate": 2.0,
    "severe": 3.0,
    "CPA": 1.0,
    "CPB": 2.0,
}
#: the color of the patients with solid tumors without cirrhosis of Ikeda2016
TUMOR_COLOR = "tab:grey"


class Fig5Impairment(ManuscriptFigure):
    """Figure 5: hepatic and renal impairment, the scans and the studies."""

    figure_id = "Fig5"
    studies = (Shumaker2015, Ikeda2016, PMDA2015)
    scan_map: ClassVar[dict[str, ScanSpec]] = {
        key: LenvatinibParameterScan.scan_map[key]
        for key in ("hepatic_scan", "renal_scan")
    }

    @override
    def own_simulations(self) -> Mapping[str, Scan | Simulation]:
        """Get the labelled daily doses of the patients over both scans."""
        return {**self.pd_scans("hepatic_scan"), **self.pd_scans("renal_scan")}

    def _color(self, group: str) -> str:
        """Get the color of a group of a study at its Child-Pugh severity."""
        if group not in SEVERITY:
            return TUMOR_COLOR
        severity = SEVERITY[group]
        if severity == 0.0:
            return "black"
        return self.scan_colors("hepatic_scan", [severity])[0]

    def _scan_row(
        self,
        chart: Chart,
        row: int,
        scan: str,
        letters: str,
        last: tuple[str, float, float],
        reported: dict[str, dict[str, Value]],
        ratios: tuple[Ratio, ...],
    ) -> None:
        """Draw the row of a scan: the timecourse, the ratios of AUC and Cmax, a variable."""
        name = "Child-Pugh class" if scan == "hepatic_scan" else "renal function"
        plot = chart.plot(
            row,
            0,
            title=f"single dose, {name}",
            x=self.time_axis(24, 4),
            y=self.y_axis("Carm_lvn"),
            legend=False,
        )
        self.scan_timecourses(plot, scan, "Carm_lvn", end=24, colorbar=True)
        self.letter(plot, letters[0])
        reference = "healthy" if scan == "hepatic_scan" else "normal"
        for column, parameter in enumerate(("auc", "cmax"), start=1):
            pk_key = SCAN_KEYS["auc_inf" if parameter == "auc" else parameter]
            plot = chart.plot(
                row,
                column,
                title=f"{self.pk_labels[pk_key]} / {reference}",
                x=self.scan_axis(scan),
                y=self.parameter_axis(pk_key, relative=True, high=2.5),
                # the studies of the row in the AUC panel, above their data
                legend=column == 1,
                legend_loc="upper left" if scan == "hepatic_scan" else "upper right",
            )
            self.scan_parameter(plot, scan, pk_key, relative=True)
            plot.rule(1.0, color="grey", line="dotted", width=1.0)
            # one legend entry per study
            labelled: set[str] = set()
            for item in ratios:
                label = None
                if column == 1 and item.label not in labelled:
                    label = self.with_n(
                        item.label, ratio_counts(reported, ratios, item.label)
                    )
                    labelled.add(item.label)
                self.reported_point(
                    plot,
                    item.x,
                    ratio(reported, item, parameter),
                    color=COLORS[item.label],
                    label=label,
                )
            self.letter(plot, letters[column])
        sid, end, tick = last
        plot = chart.plot(
            row,
            3,
            title=f"single dose, {self.labels[sid]}",
            x=self.time_axis(end, tick),
            y=self.y_axis(sid),
            legend=False,
        )
        self.scan_timecourses(plot, scan, sid, end=end)
        self.letter(plot, letters[3])

    @override
    def chart(self) -> Chart:
        chart = self.new_chart(5, 4)
        reported = reported_values(
            PKParametersExperiment(
                sid=PKParametersExperiment.__name__,
                data_path=self.data_path,
                ureg=self.ureg,
            )
        )
        self._scan_row(
            chart,
            0,
            "hepatic_scan",
            "ABCD",
            ("Carm_lvn_m2", 24, 4),
            reported,
            RATIOS,
        )

        # E, F: Shumaker2015, total and unbound lenvatinib
        for column, (sid, suffix) in enumerate(
            (("Carm_lvn", ""), ("Carm_free_uc_lvn", "_free"))
        ):
            plot = chart.plot(
                1,
                column,
                title="Shumaker2015",
                x=self.time_axis(96, 24),
                y=self.y_axis(sid),
                legend=column == 1,
                legend_loc="upper right",
            )
            for group in Shumaker2015.groups:
                color = self._color(group)
                key = f"{Shumaker2015.__name__}{SEPARATOR}{group}"
                label = Shumaker2015.legend[group]
                self.simulation_curve(plot, key, sid, color=color, end=96, label=label)
                self.data_points(
                    plot,
                    f"{Shumaker2015.__name__}{SEPARATOR}"
                    f"LVN{Shumaker2015.dose[group]}_{group}{suffix}",
                    color=color,
                    marker="square",
                    label=label,
                )
            self.letter(plot, "EF"[column])

        # G, H: Ikeda2016, day 1 and day 15
        groups = {"CPA": "12 mg, HCC CPA", "CPB": "8 mg, HCC CPB"}
        doses = {"CPA": 12, "CPB": 8, "TUMOR": 12}
        groups_all = {**groups, "TUMOR": "12 mg, solid tumour"}
        for column, (day, offset) in enumerate((("1", 0.0), ("15", 336.0)), start=2):
            plot = chart.plot(
                1,
                column,
                title=f"Ikeda2016, day {day}",
                x=self.time_axis(24, 4),
                y=self.y_axis("Carm_lvn"),
                legend=column == 3,
                legend_loc="upper right",
            )
            for group, label in groups_all.items():
                color = self._color(group)
                kind = "single" if day == "1" else "multi"
                key = (
                    f"{Ikeda2016.__name__}{SEPARATOR}LVN{doses[group]}"
                    f"{'M' if kind == 'multi' else ''}_{group}_{kind}"
                )
                self.simulation_curve(
                    plot,
                    key,
                    "Carm_lvn",
                    color=color,
                    offset=offset,
                    start=0.0,
                    end=24.0,
                    label=label,
                )
                self.data_points(
                    plot,
                    f"{key}_lenvatinib",
                    color=color,
                    offset=offset,
                    label=label,
                )
            self.letter(plot, "GH"[column - 2])

        # the predictions of the patients over the Child-Pugh class
        self.pd_panels(
            chart,
            "hepatic_scan",
            [(2, 0), (2, 1), (2, 2), (2, 3)],
            kinds=("biomarkers_hcc", "tumour_dtc", "tumour_hcc", "maximal"),
        )

        self._scan_row(
            chart,
            3,
            "renal_scan",
            "IJKL",
            ("Aurine_lvntot", 168, 24),
            reported,
            RENAL_RATIOS,
        )

        # PMDA2015, total and unbound, three days
        panels = (
            ("Carm_lvn", "total", 72, 12, True),
            ("Carm_free_uc_lvn", "unbound", 72, 12, True),
        )
        for column, (sid, name, end, tick, log) in enumerate(panels):
            plot = chart.plot(
                4,
                column,
                title=f"PMDA2015, {name}",
                x=self.time_axis(end, tick),
                # the legend below the curves, the room of the total
                y=self.y_axis(sid, log=log, low=0.01 if column == 0 else 0.1),
                legend=column == 0,
                legend_loc="lower right",
            )
            for group in PMDA2015.groups:
                renal = ARMS_BY_SID[f"PMDA2015_{group}"].renal
                color = (
                    "black"
                    if group == "normal"
                    else self.scan_colors("renal_scan", [renal])[0]
                )
                key = f"{PMDA2015.__name__}{SEPARATOR}{group}"
                label = PMDA2015.legend[group]
                self.simulation_curve(plot, key, sid, color=color, end=end, label=label)
                self.data_points(
                    plot,
                    f"{PMDA2015.__name__}{SEPARATOR}LVN24_{group}_{name}_lenvatinib",
                    color=color,
                    label=label,
                    log=log,
                )
            self.letter(plot, "MN"[column])

        # the predictions of the patients over the renal function
        self.pd_panels(
            chart,
            "renal_scan",
            [(4, 2), (4, 3)],
            kinds=("biomarkers_dtc", "maximal"),
        )
        return chart


if __name__ == "__main__":
    MODEL.run_experiments(Fig5Impairment, output_dir=Fig5Impairment.__name__)
