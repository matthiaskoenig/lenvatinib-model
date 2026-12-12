"""Figure 6 of the manuscript: the CYP3A4 interactions of lenvatinib.

A: plasma lenvatinib after 24 mg over the hepatic CYP3A4 activity (0.05- to
10-fold of normal; normal black). B, C: AUC and Cmax relative to the normal
activity with ketoconazole (Shumaker2015a) and rifampicin for 14 days and as
a single dose (Shumaker2014a; open: unbound). A single
rifampicin dose inhibits P-gp and the hepatic uptake, not CYP3A4, and is
drawn at the normal activity. Purple and gold: the co-medications without an
effect on CYP3A4, paclitaxel (Backes2021, 8 to 20 mg, left to right) and
pembrolizumab (Kitano2022), whose studies have no arm without them: the
reported AUC (until the end of the sampling) and Cmax over the ones of the
model, drawn beside the normal activity. D: M2. E: Shumaker2015a, 5 mg with placebo or
ketoconazole. F, G: Shumaker2014a, 24 mg alone and with rifampicin, total
and unbound. H-L: the predictions of the patients over the hepatic CYP3A4
activity, the labelled daily doses (DTC 24 mg, HCC 12 mg in Child-Pugh class
A) over 52 weeks: the biomarkers on day 85 (H: DTC, I: HCC), the tumour size
(J: DTC, SLD of RECIST 1.1; K: HCC, viable SLD of mRECIST) and its maximal
change (L).
"""

from collections.abc import Mapping
from typing import ClassVar, override

from pkpdsim.pbpk import Sex
from sbmlsim.plot.chart import Chart, ChartPlot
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
    PKParametersExperiment,
    arm_simulation,
)
from pkdb_models.models.lenvatinib.experiments.scans.scan_parameters import (
    LenvatinibParameterScan,
    ScanSpec,
)
from pkdb_models.models.lenvatinib.experiments.studies import (
    Shumaker2014a,
    Shumaker2015a,
)

_ACTIVITY = ManuscriptFigure.cyp3a4_interaction

#: the arms with a perpetrator against the arm without
RATIOS: tuple[Ratio, ...] = (
    Ratio(
        "Shumaker2015a_KTZ400_LVN5",
        "Shumaker2015a_LVN5",
        _ACTIVITY["ketoconazole"],
        "ketoconazole",
    ),
    Ratio(
        "Shumaker2014a_multi",
        "Shumaker2014a_alone",
        _ACTIVITY["rifampicin multiple"],
        "rifampicin 14 days",
    ),
    Ratio(
        "Shumaker2014a_single",
        "Shumaker2014a_alone",
        _ACTIVITY["rifampicin single"],
        "rifampicin single dose",
    ),
)
#: the arms with a co-medication which does not act on CYP3A4 (`ARMS` of
#: `pk_parameters`): the key of the arm, its label, its color and its position
#: on the axis of the activity, beside the normal activity. Backes2021: the
#: first dose of 8 to 20 mg with paclitaxel 80 mg/m2 (women with endometrial
#: cancer); Kitano2022: the first dose of 20 mg with pembrolizumab 200 mg
#: (HCC). Their studies have no arm without the co-medication, so the ratio is
#: the reported value to the one of the model without it.
COMEDICATIONS: tuple[tuple[str, str, str, float], ...] = (
    ("Backes2021_8", "paclitaxel / model", "tab:purple", 0.66),
    ("Backes2021_12", "paclitaxel / model", "tab:purple", 0.73),
    ("Backes2021_16", "paclitaxel / model", "tab:purple", 0.81),
    ("Backes2021_20", "paclitaxel / model", "tab:purple", 0.89),
    ("Kitano2022", "pembrolizumab / model", "#e6ab02", 1.2),
)
#: the perpetrator of a group of the studies -> its key of `cyp3a4_interaction`
PERPETRATORS: dict[str, str] = {
    "LVN5": "none",
    "KTZ400_LVN5": "ketoconazole",
    "alone": "none",
    "single": "rifampicin single",
    "multi": "rifampicin multiple",
}
#: the single dose of rifampicin, which does not change the activity of CYP3A4
RIFAMPICIN_SINGLE_COLOR = "tab:green"
#: the offset of the unbound ratios on the axis of the activity, beside the
#: total ones
UNBOUND_OFFSET = 1.12
#: the labels of the groups of Shumaker2014a
LABELS_2014: dict[str, str] = {
    "alone": "alone",
    "single": "+ rifampicin, single dose",
    "multi": "+ rifampicin, 14 days",
}
#: the datasets of the groups of Shumaker2014a
DATASETS_2014: dict[str, str] = {
    "alone": "LVN24_alone",
    "single": "LVN24_RMP600_single",
    "multi": "LVN24_RMP600M_multi",
}


class Fig6Interactions(ManuscriptFigure):
    """Figure 6: the interactions via CYP3A4, the scan of its activity and the studies."""

    figure_id = "Fig6"
    studies = (Shumaker2015a, Shumaker2014a)
    scan_map: ClassVar[dict[str, ScanSpec]] = {
        "cyp3a4_scan": LenvatinibParameterScan.scan_map["cyp3a4_scan"],
    }

    simulation_sexes: ClassVar[Mapping[str, Sex]] = {
        sid: ARMS_BY_SID[sid].sex
        for sid, *_ in COMEDICATIONS
        if ARMS_BY_SID[sid].sex == Sex.FEMALE
    }

    def _pk_experiment(self) -> PKParametersExperiment:
        """Get the experiment of the reported parameters, which reads their tables."""
        return PKParametersExperiment(
            sid=PKParametersExperiment.__name__,
            data_path=self.data_path,
            ureg=self.ureg,
        )

    @override
    def own_simulations(self) -> Mapping[str, Scan | Simulation]:
        """Get the labelled daily doses of the patients over the activity of CYP3A4.

        And the arms with a co-medication without an effect on CYP3A4, as
        `PKParametersExperiment` simulates them (`arm_simulation`).
        """
        return {
            **self.pd_scans("cyp3a4_scan"),
            **{
                sid: arm_simulation(self, ARMS_BY_SID[sid]) for sid, *_ in COMEDICATIONS
            },
        }

    def _comedications(self, plot: ChartPlot, parameter: str, labels: bool) -> None:
        """Draw the reported AUC or Cmax of the arms with a co-medication to the model.

        The area is the one until the end of the sampling of the study, the
        ratio the reported value over the one of the simulation of the arm
        without the co-medication; the error bar is the spread of the reported
        value.
        """
        experiment = self._pk_experiment()
        counts: dict[str, list[float]] = {}
        for sid, label, *_ in COMEDICATIONS:
            counts.setdefault(label, []).extend(
                item.count for item in experiment.reported(ARMS_BY_SID[sid])[:1]
            )
        seen: set[str] = set()
        for sid, label, color, x in COMEDICATIONS:
            points = experiment.arm_points(
                ARMS_BY_SID[sid], self.results[f"task_{sid}"]
            )
            for point, (low, high) in points:
                if point.free or point.parameter not in (
                    ("auc_inf", "auc_end") if parameter == "auc" else (parameter,)
                ):
                    continue
                self.reported_point(
                    plot,
                    x,
                    Value(
                        point.observed / point.predicted,
                        low / point.predicted,
                        high / point.predicted,
                    ),
                    color=color,
                    label=self.with_n(label, counts[label])
                    if labels and label not in seen
                    else None,
                )
                seen.add(label)
                break

    def _color(self, group: str) -> str:
        """Get the color of a group at the activity of CYP3A4 of its perpetrator."""
        perpetrator = PERPETRATORS[group]
        if perpetrator == "none":
            return "black"
        if perpetrator == "rifampicin single":
            return RIFAMPICIN_SINGLE_COLOR
        return self.scan_colors("cyp3a4_scan", [_ACTIVITY[perpetrator]])[0]

    def _unbound(self, plot: ChartPlot, measurement: str) -> None:
        """Draw the ratios of the unbound lenvatinib of Shumaker2014a to the arm alone.

        The geometric means of the unbound AUC to infinity and Cmax of Table
        2, as open squares in the color of the arm, beside the total ones.
        """
        df = self.load_dataframe("Tab2", study=Shumaker2014a.__name__)
        self.mark_validation(plot)
        rows = df[
            (df["measurement_type"] == measurement)
            & df["comments"].astype(str).str.startswith("unbound")
        ]
        gmean = {
            group: float(rows[rows["group"] == group]["gmean"].iloc[0])
            for group in ("alone", "single", "multi")
        }
        count = {
            group: float(rows[rows["group"] == group]["count"].iloc[0])
            for group in ("alone", "single", "multi")
        }
        for group, label in (("multi", "14 days"), ("single", "single dose")):
            perpetrator = PERPETRATORS[group]
            color = self._color(group)
            plot.curve(
                [_ACTIVITY[perpetrator] * UNBOUND_OFFSET],
                [gmean[group] / gmean["alone"]],
                line="none",
                marker="square",
                color=color,
                marker_fill="white",
                marker_edge=color,
                marker_edge_width=1.5,
                label=self.with_n(
                    f"rifampicin {label}, unbound", [count[group], count["alone"]]
                )
                if measurement == "cmax"
                else None,
            )

    @override
    def chart(self) -> Chart:
        chart = self.new_chart(3, 4)
        scan = "cyp3a4_scan"
        reported = reported_values(
            PKParametersExperiment(
                sid=PKParametersExperiment.__name__,
                data_path=self.data_path,
                ureg=self.ureg,
            )
        )

        # A: the scan of the activity of CYP3A4
        plot = chart.plot(
            0,
            0,
            title="single dose, CYP3A4 activity",
            x=self.time_axis(24, 4),
            y=self.y_axis("Carm_lvn"),
            legend=False,
        )
        self.scan_timecourses(plot, scan, "Carm_lvn", end=24, colorbar=True)
        self.letter(plot, "A")

        # B, C: AUC and Cmax relative to the normal activity
        groups = {
            "ketoconazole": "KTZ400_LVN5",
            "rifampicin 14 days": "multi",
            "rifampicin single dose": "single",
        }
        for column, parameter in enumerate(("auc", "cmax"), start=1):
            pk_key = SCAN_KEYS["auc_inf" if parameter == "auc" else parameter]
            # B names the arms, C the unbound ratios
            plot = chart.plot(
                0,
                column,
                title=f"{self.pk_labels[pk_key]} / normal",
                x=self.scan_axis(scan),
                y=self.parameter_axis(pk_key, relative=True, high=2.5),
                legend=True,
                legend_loc="upper right",
            )
            self.scan_parameter(plot, scan, pk_key, relative=True)
            plot.rule(1.0, color="grey", line="dotted", width=1.0)
            for item in RATIOS:
                self.reported_point(
                    plot,
                    item.x,
                    ratio(reported, item, parameter),
                    color=self._color(groups[item.label]),
                    label=self.with_n(
                        item.label, ratio_counts(reported, RATIOS, item.label)
                    )
                    if column == 1
                    else None,
                )
            self._unbound(plot, "auc_inf" if parameter == "auc" else "cmax")
            self._comedications(plot, parameter, labels=column == 2)
            self.letter(plot, "BC"[column - 1])

        # D: M2 over the activity of CYP3A4
        plot = chart.plot(
            0,
            3,
            title=f"single dose, {self.labels['Carm_lvn_m2']}",
            x=self.time_axis(24, 4),
            y=self.y_axis("Carm_lvn_m2"),
            legend=False,
        )
        self.scan_timecourses(plot, scan, "Carm_lvn_m2", end=24)
        self.letter(plot, "D")

        # E: Shumaker2015a, five days
        # the absorption and the first two days on a linear axis
        end, tick = 48, 8
        plot = chart.plot(
            1,
            0,
            title="Shumaker2015a, ketoconazole",
            x=self.time_axis(end, tick),
            y=self.y_axis("Carm_lvn"),
            legend=True,
            legend_loc="upper right",
        )
        for group in Shumaker2015a.groups:
            color = self._color(group)
            key = f"{Shumaker2015a.__name__}{SEPARATOR}{group}"
            label = Shumaker2015a.legend[group]
            self.simulation_curve(
                plot, key, "Carm_lvn", color=color, end=end, label=label
            )
            self.data_points(plot, f"{key}_lenvatinib", color=color, label=label)
        self.letter(plot, "E")

        # F, G: Shumaker2014a, total and unbound
        for column, (sid, suffix) in enumerate(
            (("Carm_lvn", ""), ("Carm_free_lvn", "_free")), start=1
        ):
            plot = chart.plot(
                1,
                column,
                title="Shumaker2014a",
                x=self.time_axis(24, 4),
                y=self.y_axis(sid),
                legend=column == 1,
                legend_loc="upper right",
            )
            for group in Shumaker2014a.groups:
                color = self._color(group)
                key = f"{Shumaker2014a.__name__}{SEPARATOR}{group}"
                label = LABELS_2014[group]
                self.simulation_curve(plot, key, sid, color=color, end=24, label=label)
                self.data_points(
                    plot,
                    f"{Shumaker2014a.__name__}{SEPARATOR}{DATASETS_2014[group]}{suffix}",
                    color=color,
                    marker="square",
                    label=label,
                )
            self.letter(plot, "FG"[column - 1])

        # H-L: the biomarkers and the tumour of the patients
        self.pd_panels(chart, scan, [(1, 3), (2, 0), (2, 1), (2, 2), (2, 3)])
        return chart


if __name__ == "__main__":
    MODEL.run_experiments(Fig6Interactions, output_dir=Fig6Interactions.__name__)
