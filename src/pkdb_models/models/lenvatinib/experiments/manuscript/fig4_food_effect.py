"""Figure 4 of the manuscript: the effect of food on lenvatinib.

A: plasma lenvatinib after 24 mg from fasted (0, black) to a high-fat meal (1).
B-D: Tmax, and Cmax and AUC relative to fasted, with the reported fed/fasted
ratios (Shao2024, Li2020a; open: the second arm of a study). E, F: Shao2024, 4
mg, fasted and fed, reference (filled) and test capsule (open). G, H: Li2020a,
8 mg, ABCB1 genotype groups of mixed fasted and fed subjects (CC 9 fasted of
13, CT+TT 7 of 19): fasted (dashed), fed (dotted) and their mean by the shares
of the group (solid). I: day 15 of 24 mg daily, fasted and fed. J-L: the
predictions of the patients from fasted to fed, the labelled daily doses (DTC
24 mg, HCC 12 mg) over 52 weeks: the biomarkers of HCC on day 85 (J), the
tumour size (K, DTC: SLD of RECIST 1.1, solid; HCC: viable SLD of mRECIST,
dashed) and its maximal change (L).
"""

from collections.abc import Mapping
from types import MappingProxyType
from typing import ClassVar, override

from pkpdsim.sex import Sex
from sbmlsim import Q
from sbmlsim.plot.chart import Chart
from sbmlsim.simulation import Change, Scan, Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.manuscript.base import (
    SEPARATOR,
    ManuscriptFigure,
)
from pkdb_models.models.lenvatinib.experiments.manuscript.reported import (
    ARMS_BY_SID,
    MISSING,
    SCAN_KEYS,
    Ratio,
    ratio,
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
from pkdb_models.models.lenvatinib.experiments.studies import Li2020a, Shao2024

#: the fed arms of the studies against their fasted arms
RATIOS: tuple[Ratio, ...] = (
    Ratio("Shao2024_fed_REF", "Shao2024_fasted_REF", 1.0, "Shao2024, reference"),
    Ratio("Shao2024_fed_TEST", "Shao2024_fasted_TEST", 1.0, "Shao2024, test"),
    Ratio("Li2020a_fed_CC", "Li2020a_fasted_CC", 1.0, "Li2020a, CC"),
    Ratio("Li2020a_fed_CT_TT", "Li2020a_fasted_CT_TT", 1.0, "Li2020a, CT+TT"),
)
#: the second arm of each study, drawn as open squares
OPEN: frozenset[str] = frozenset({"Shao2024, test", "Li2020a, CT+TT"})
#: the daily doses of the steady state and the dose [mg]
DAYS = 15
DOSE = 24
#: the genotypes of Li2020a: the key of the group and the number of its
#: fasted and its fed subjects (Li2020a, Table 4)
LI_GROUPS: dict[str, tuple[str, int, int]] = {
    "CC": ("CC", 9, 4),
    "CT+TT": ("CT_TT", 7, 12),
}


class Fig4FoodEffect(ManuscriptFigure):
    """Figure 4: the effect of food, the scan of the fed state and the studies."""

    figure_id = "Fig4"
    studies = (Shao2024, Li2020a)
    #: the simulations of the CT+TT group of Li2020a run on the female build
    #: like the group in its study (`Li2020a.simulation_sexes`)
    simulation_sexes: ClassVar[Mapping[str, Sex]] = MappingProxyType(
        {f"li_CT_TT_{state}": Sex.FEMALE for state in ("fasted", "fed")}
    )
    scan_map: ClassVar[dict[str, ScanSpec]] = {
        "food_scan": LenvatinibParameterScan.scan_map["food_scan"],
    }

    @override
    def own_simulations(self) -> Mapping[str, Scan | Simulation]:
        """Get 24 mg once daily for 15 days, fasted and fed, and the doses of the patients."""
        times = [24.0 * day for day in range(DAYS)]
        dose = {"PODOSE_lvn": Q(DOSE, "mg")}
        li = {
            f"li_{key}_{state}": Simulation(
                time_unit="hr",
                end=120,
                preinit_changes={
                    **self.default_changes(),
                    "PODOSE_lvn": Q(Li2020a.dose[group], "mg"),
                    "BW": Q(Li2020a.bodyweight[group], "kg"),
                    "HEIGHT": Q(Li2020a.bodyheight[group], "cm"),
                    "FED": Q(self.fasting_map[state], "dimensionless"),
                },
            )
            for group, (key, _, _) in LI_GROUPS.items()
            for state in ("fasted", "fed")
        }
        return (
            li
            | self.pd_scans("food_scan")
            | {
                f"daily_{state}": Simulation(
                    time_unit="hr",
                    end=24.0 * DAYS,
                    preinit_changes={
                        **self.default_changes(),
                        "FED": Q(self.fasting_map[state], "dimensionless"),
                    },
                    changes=[Change(times[:1], dose), self.add_doses(times[1:], dose)],
                )
                for state in ("fasted", "fed")
            }
        )

    def _li2020a(self, chart: Chart, colors: Mapping[str, str]) -> None:
        """Draw the genotypes of Li2020a, the mixed fasted and fed subjects."""
        color = COLORS[Li2020a.__name__]
        end, tick, log = 120, 24, True
        for column, (group, (key, fasted, fed)) in enumerate(
            LI_GROUPS.items(), start=1
        ):
            plot = chart.plot(
                1,
                column + 1,
                title=f"Li2020a, {group}, 8 mg",
                x=self.time_axis(end, tick),
                # the legend below the curves
                y=self.y_axis("Carm_lvn", log=log, low=0.01),
                legend=True,
                legend_loc="lower left",
            )
            for state, line in (("fasted", "dashed"), ("fed", "dotted")):
                self.simulation_curve(
                    plot,
                    f"li_{key}_{state}",
                    "Carm_lvn",
                    color=colors[state],
                    end=end,
                    line=line,
                    width=1.5,
                    label=state,
                )
            self.mixture_curve(
                plot,
                {f"li_{key}_fasted": fasted, f"li_{key}_fed": fed},
                "Carm_lvn",
                color=color,
                end=end,
                label=f"mixed ({fasted} fasted, {fed} fed)",
            )
            self.data_points(
                plot,
                f"{Li2020a.__name__}{SEPARATOR}{self.to_sid(f'{group}_lenvatinib')}",
                color=color,
                label="Li2020a",
                log=log,
            )
            self.letter(plot, "GH"[column - 1])

    @override
    def chart(self) -> Chart:
        chart = self.new_chart(3, 4)
        scan = "food_scan"
        colors = {"fasted": "black", "fed": self.scan_colors(scan, [1.0])[0]}

        # A: the scan of the fed state
        plot = chart.plot(
            0,
            0,
            title="single dose, fed state",
            x=self.time_axis(24, 4),
            y=self.y_axis("Carm_lvn"),
            legend=False,
        )
        self.scan_timecourses(plot, scan, "Carm_lvn", end=24, colorbar=True)
        self.letter(plot, "A")

        # B: tmax over the fed state, C, D: Cmax and AUC relative to fasted
        values = reported_values(
            PKParametersExperiment(
                sid=PKParametersExperiment.__name__,
                data_path=self.data_path,
                ureg=self.ureg,
            )
        )
        plot = chart.plot(
            0,
            1,
            title="Tmax, fed state",
            x=self.scan_axis(scan),
            y=self.parameter_axis("tmax"),
            # the arms of C and D as well, fed against fasted
            legend=True,
            legend_loc="upper center",
        )
        self.scan_parameter(plot, scan, "tmax")
        for item in RATIOS:
            for sid, x in ((item.reference, 0.0), (item.arm, item.x)):
                arm = ARMS_BY_SID[sid]
                self.reported_point(
                    plot,
                    x,
                    values[sid].get("tmax", MISSING),
                    color=COLORS[arm.study],
                    fill="white" if item.label in OPEN else None,
                    label=self.with_n(
                        item.label,
                        [
                            values[key].get("tmax", MISSING).count
                            for key in (item.reference, item.arm)
                        ],
                    )
                    if x == 0.0
                    else None,
                )
        self.letter(plot, "B")
        for (row, column), (parameter, letter) in zip(
            ((0, 2), (0, 3)), (("cmax", "C"), ("auc", "D")), strict=True
        ):
            pk_key = SCAN_KEYS["auc_inf" if parameter == "auc" else parameter]
            plot = chart.plot(
                row,
                column,
                title=f"{self.pk_labels[pk_key]}, fed / fasted",
                x=self.scan_axis(scan),
                y=self.parameter_axis(pk_key, relative=True, high=1.6),
            )
            self.scan_parameter(plot, scan, pk_key, relative=True)
            plot.rule(1.0, color="grey", line="dotted", width=1.0)
            for item in RATIOS:
                self.reported_point(
                    plot,
                    item.x,
                    ratio(values, item, parameter),
                    color=COLORS[ARMS_BY_SID[item.arm].study],
                    fill="white" if item.label in OPEN else None,
                )
            self.letter(plot, letter)

        # E, F: Shao2024 fasted and fed
        names = {"REF": "reference", "TEST": "test"}
        for column, state in enumerate(("fasted", "fed")):
            plot = chart.plot(
                1,
                column,
                title=f"Shao2024, {state}",
                x=self.time_axis(96, 24),
                y=self.y_axis("Carm_lvn", log=True, low=0.5),
                legend_loc="upper right",
            )
            key = f"{Shao2024.__name__}{SEPARATOR}{state}"
            self.simulation_curve(
                plot, key, "Carm_lvn", color=colors[state], end=96, label="model"
            )
            for formulation in ("REF", "TEST"):
                self.data_points(
                    plot,
                    f"{Shao2024.__name__}{SEPARATOR}lenvatinib_{state}_{formulation}",
                    color=colors[state],
                    fill=colors[state] if formulation == "REF" else "white",
                    label=names[formulation],
                    log=True,
                )
            self.letter(plot, "EF"[column])

        # I: 24 mg once daily, day 15
        plot = chart.plot(
            2,
            0,
            title=f"{DOSE} mg once daily, day {DAYS}",
            x=self.time_axis(24, 4),
            y=self.y_axis("Carm_lvn"),
            legend_loc="upper right",
        )
        for state in ("fasted", "fed"):
            self.simulation_curve(
                plot,
                f"daily_{state}",
                "Carm_lvn",
                color=colors[state],
                offset=24.0 * (DAYS - 1),
                start=0.0,
                end=24.0,
                label=state,
            )
        self.letter(plot, "I")

        # G, H: Li2020a
        self._li2020a(chart, colors)

        # J-L: the predictions of the patients from fasted to fed
        self.pd_panels(
            chart,
            scan,
            [(2, 1), (2, 2), (2, 3)],
            kinds=("biomarkers_hcc", "tumour", "maximal"),
        )
        return chart


if __name__ == "__main__":
    MODEL.run_experiments(Fig4FoodEffect, output_dir=Fig4FoodEffect.__name__)
