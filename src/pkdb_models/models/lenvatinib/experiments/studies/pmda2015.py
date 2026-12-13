"""Simulation experiment of the study PMDA2015."""

from collections.abc import Mapping
from types import MappingProxyType
from typing import ClassVar, override

from pkpdsim.metadata import (
    ApplicationForm,
    Dosing,
    Fasting,
    Genotype,
    Health,
    PKPDMappingMetaData,
    Route,
    Tissue,
)
from pkpdsim.pbpk import Sex
from sbmlsim import Q
from sbmlsim.data import DataSet
from sbmlsim.fit import FitData, FitMapping
from sbmlsim.plot import Figure
from sbmlsim.simulation import Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)


class PMDA2015(LenvatinibSimulationExperiment):
    """Simulation experiment of PMDA2015.

    The renal impairment study of the review report of the Pharmaceuticals
    and Medical Devices Agency (PMDA) on lenvatinib: a single oral dose of 24
    mg (capsules) after an overnight fast of at least 10 hr in subjects with
    normal renal function (creatinine clearance of 90 ml/min or more, n=8) and
    with mild (60-89 ml/min, n=6), moderate (30-59 ml/min, n=6) and severe
    (15-29 ml/min, n=6) renal impairment, the total (Fig. 13-1) and the
    unbound (Fig. 13-2) plasma lenvatinib up to 72 hr, means without their
    spread. The parameters (Tab. 13-3) give the exposure of the groups: the
    AUC of the total lenvatinib is the same in all groups (geometric mean
    ratios 1.01, 0.90 and 1.22, Tab. 13-4), lenvatinib is not cleared by the
    kidney (0.9 to 1.1 % of the dose in urine, Tab. 13-8).

    The renal function of a group is the middle of the range of creatinine
    clearance which defines it, 100 ml/min for the normal group, relative to
    the healthy rate of the individual of the simulation (`renal_function`),
    with the mean body weight and height of the group. The normal and the
    moderate group are half women, the mild group mostly men, and run on the
    male build; the severe group is mostly women (4 of 6) and runs on the
    female build (`simulation_sexes`).

    The thorough QT study of the report (study 002, section 2.7.6.14) gives a
    single oral dose of 32 mg (capsules) after an overnight fast of at least
    8 hr to 51 healthy adults (28 men and 24 women of the 52 of the safety
    set, mean body weight 83.4 kg and height 170.3 cm), the total plasma
    lenvatinib up to 96 hr as mean and standard deviation (Fig. 14-1); the
    group `qt` runs on the male build. Its placebo and moxifloxacin arms of
    the crossover have no lenvatinib.
    """

    colors: ClassVar[dict[str, str]] = {
        "normal": LenvatinibSimulationExperiment.renal_colors["Normal renal function"],
        "mild": LenvatinibSimulationExperiment.renal_colors["Mild renal impairment"],
        "moderate": LenvatinibSimulationExperiment.renal_colors[
            "Moderate renal impairment"
        ],
        "severe": LenvatinibSimulationExperiment.renal_colors[
            "Severe renal impairment"
        ],
    }
    groups: ClassVar[list[str]] = list(colors.keys())
    simulation_sexes: ClassVar[Mapping[str, Sex]] = MappingProxyType(
        {"severe": Sex.FEMALE}
    )

    dose = 24  # [mg]
    legend: ClassVar[dict[str, str]] = {
        "normal": "normal renal function",
        "mild": "mild renal impairment",
        "moderate": "moderate renal impairment",
        "severe": "severe renal impairment",
    }
    #: the mean body weight [kg] and height [cm] of the groups (TabGroups)
    bodyweights: ClassVar[dict[str, float]] = {
        "normal": 80.89,
        "mild": 82.6,
        "moderate": 80.0,
        "severe": 71.22,
    }
    heights: ClassVar[dict[str, float]] = {
        "normal": 168.53,
        "mild": 168.88,
        "moderate": 167.2,
        "severe": 157.08,
    }
    #: the creatinine clearance of a group [ml/min]: the middle of the range
    #: of the inclusion criteria, 100 ml/min for the normal group (90 ml/min
    #: or more)
    creatinine_clearances: ClassVar[dict[str, float]] = {
        "normal": 100.0,
        "mild": 74.5,
        "moderate": 44.5,
        "severe": 22.0,
    }
    markers: ClassVar[dict[str, str]] = {
        "normal": "s",
        "mild": "^",
        "moderate": "o",
        "severe": "v",
    }
    #: the thorough QT study: the group, its dose [mg], the mean body weight
    #: [kg] and height [cm] (Tab. 14-2) and the end of its profile [hr]
    qt = "qt"
    qt_dose = 32
    qt_bodyweight = 83.4
    qt_height = 170.3
    qt_end = 96

    #: the total and the unbound plasma lenvatinib by the suffix of the data
    info_pk: ClassVar[dict[str, str]] = {
        "Carm_lvn": "total",
        "Carm_free_uc_lvn": "unbound",
    }

    @override
    def datasets(self) -> dict[str, DataSet]:
        dsets: dict[str, DataSet] = {}
        for fig_id in ["Fig13-1", "Fig13-2", "Fig14-1"]:
            df = self.load_dataframe(fig_id)
            for label, df_label in df.groupby("label"):
                dset = DataSet.from_df(df_label, self.ureg)
                dset.unit_conversion("mean", 1 / self.Mr["lvn"])
                dsets[str(label)] = dset
        return dsets

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations = {
            group: Simulation(
                time_unit="hr",
                end=72,
                preinit_changes={
                    **self.default_changes(),
                    "PODOSE_lvn": Q(self.dose, "mg"),
                    "BW": Q(self.bodyweights[group], "kg"),
                    "HEIGHT": Q(self.heights[group], "cm"),
                    "f_renal_function": self.renal_function(
                        self.creatinine_clearances[group],
                        bw=self.bodyweights[group],
                        height=self.heights[group],
                        simulation=group,
                    ),
                },
            )
            for group in self.groups
        }
        simulations[self.qt] = Simulation(
            time_unit="hr",
            end=self.qt_end,
            preinit_changes={
                **self.default_changes(),
                "PODOSE_lvn": Q(self.qt_dose, "mg"),
                "BW": Q(self.qt_bodyweight, "kg"),
                "HEIGHT": Q(self.qt_height, "cm"),
            },
        )
        return simulations

    @override
    def fit_mappings(self) -> dict[str, FitMapping]:
        mappings: dict[str, FitMapping] = {}
        for group in self.groups:
            for sid, name in self.info_pk.items():
                mappings[f"fm_{name}_lenvatinib_{group}"] = FitMapping(
                    self,
                    reference=FitData(
                        self,
                        dataset=f"LVN24_{group}_{name}_lenvatinib",
                        xid="time",
                        yid="mean",
                        count="count",
                    ),
                    observable=FitData(self, task=f"task_{group}", xid="time", yid=sid),
                    metadata=PKPDMappingMetaData(
                        tissue=Tissue.PLASMA,
                        route=Route.PO,
                        application_form=ApplicationForm.CAPSULE,
                        dosing=Dosing.SINGLE,
                        health=Health.HEALTHY
                        if group == "normal"
                        else Health.RENAL_IMPAIRMENT,
                        fasting=Fasting.FASTED,
                        genotype=Genotype.NR,
                    ),
                )
        mappings[f"fm_total_lenvatinib_{self.qt}"] = FitMapping(
            self,
            reference=FitData(
                self,
                dataset=f"LVN{self.qt_dose}_{self.qt}_total_lenvatinib",
                xid="time",
                yid="mean",
                yid_sd="mean_sd",
                count="count",
            ),
            observable=FitData(
                self, task=f"task_{self.qt}", xid="time", yid="Carm_lvn"
            ),
            metadata=PKPDMappingMetaData(
                tissue=Tissue.PLASMA,
                route=Route.PO,
                application_form=ApplicationForm.CAPSULE,
                dosing=Dosing.SINGLE,
                health=Health.HEALTHY,
                fasting=Fasting.FASTED,
                genotype=Genotype.NR,
            ),
        )
        return mappings

    @override
    def figures(self) -> dict[str, Figure]:
        return {**self._figure_pk(), **self._figure_qt()}

    def _figure_qt(self) -> dict[str, Figure]:
        """The total lenvatinib of the thorough QT study, linear and log scale."""
        fig = Figure(
            experiment=self,
            sid="Fig14",
            name=f"{self.__class__.__name__} (thorough QT study)",
            num_cols=2,
            num_rows=1,
            height=self.panel_height,
            width=self.panel_width * 2,
            settings={"legend_scope": "row"},
        )
        plots = fig.create_plots(
            xaxis=self.axis(self.label_time, self.unit_time), legend=True
        )
        for kp, plot in enumerate(plots):
            if kp == 0:
                plot.set_yaxis(
                    self.axis(self.labels["Carm_lvn"], self.units["Carm_lvn"])
                )
            else:
                plot.set_yaxis(
                    self.axis(
                        self.labels["Carm_lvn"],
                        self.units["Carm_lvn"],
                        scale="log",
                        min=1,
                    )
                )
            plot.add_data(
                task=f"task_{self.qt}",
                xid="time",
                yid="Carm_lvn",
                label=f"{self.qt_dose} mg, healthy",
                color="black",
            )
            plot.add_data(
                dataset=f"LVN{self.qt_dose}_{self.qt}_total_lenvatinib",
                xid="time",
                yid="mean",
                yid_sd="mean_sd",
                count="count",
                label=f"{self.qt_dose} mg, healthy",
                color="black",
            )
        return self.figures_by_sid(fig)

    def _figure_pk(self) -> dict[str, Figure]:
        fig = Figure(
            experiment=self,
            sid="Fig13",
            name=f"{self.__class__.__name__}",
            num_cols=2,
            num_rows=1,
            height=self.panel_height,
            width=self.panel_width * 2,
            # one legend right of the panels which share the curves
            settings={"legend_scope": "row"},
        )
        plots = fig.create_plots(
            xaxis=self.axis(self.label_time, self.unit_time), legend=True
        )
        for plot, (sid, name) in zip(plots, self.info_pk.items(), strict=True):
            plot.set_yaxis(self.axis(self.labels[sid], self.units[sid]))
            for group in self.groups:
                plot.add_data(
                    task=f"task_{group}",
                    xid="time",
                    yid=sid,
                    label=self.legend[group],
                    color=self.colors[group],
                )
                plot.add_data(
                    dataset=f"LVN24_{group}_{name}_lenvatinib",
                    xid="time",
                    yid="mean",
                    count="count",
                    label=self.legend[group],
                    color=self.colors[group],
                    marker=self.markers[group],
                )
        return self.figures_by_sid(fig)


if __name__ == "__main__":
    MODEL.run_experiments(PMDA2015, output_dir=PMDA2015.__name__)
