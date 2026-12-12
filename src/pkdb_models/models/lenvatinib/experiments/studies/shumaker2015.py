"""Simulation experiment of the study Shumaker2015."""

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
from sbmlsim import Q
from sbmlsim.data import DataSet
from sbmlsim.fit import FitData, FitMapping
from sbmlsim.plot import Axis, Figure
from sbmlsim.simulation import Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)


class Shumaker2015(LenvatinibSimulationExperiment):
    """Simulation experiment of Shumaker2015.

    Open-label single dose study in hepatic impairment: normal hepatic
    function (n=8), mild (Child-Pugh A, n=6), moderate (B, n=6) and severe (C,
    n=6) impairment. Lenvatinib mesylate 10 mg (5 mg in severe impairment)
    after a 10 h fast, no food for 4 h; the formulation is not stated (the
    clinical pharmacology studies of the programme used the capsules of
    Lenvima). Total and free (unbound, ultracentrifugation) plasma lenvatinib
    up to 336 h, Fig1 up to 168 h. Table 3: normal Cmax 100 ng/ml, AUCinf 1080
    ng*h/ml, t1/2 31 h, CL/F 9.9 l/h, urine 0.6 % of the dose unchanged; the
    dose-normalized AUC ratios of mild, moderate and severe impairment 1.2, 1.1
    and 1.8, the median t1/2 26-29 h; the free fraction 6.3 % (normal) to 9.4 %
    (severe, albumin 27.8 g/l). Every group is men and women, mostly men (17
    of 26 in the whole study, 3 of 6 in severe impairment), and runs on the
    male build of the model.
    """

    colors: ClassVar[dict[str, str]] = {  # hepatic impairment
        "normal": LenvatinibSimulationExperiment.cirrhosis_colors["Control"],
        "mild": LenvatinibSimulationExperiment.cirrhosis_colors["Mild cirrhosis"],
        "moderate": LenvatinibSimulationExperiment.cirrhosis_colors[
            "Moderate cirrhosis"
        ],
        "severe": LenvatinibSimulationExperiment.cirrhosis_colors["Severe cirrhosis"],
    }
    groups: ClassVar[list[str]] = list(colors.keys())

    dose: ClassVar[dict[str, int]] = {  # [mg]
        "normal": 10,
        "mild": 10,
        "moderate": 10,
        "severe": 5,
    }

    legend: ClassVar[dict[str, str]] = {
        "normal": "10 mg, normal",
        "mild": "10 mg, mild (CPA)",
        "moderate": "10 mg, moderate (CPB)",
        "severe": "5 mg, severe (CPC)",
    }
    bodyweights: ClassVar[dict[str, float]] = {  # [kg]
        "normal": 83.4,
        "mild": 84.6,
        "moderate": 82.2,
        "severe": 88.1,
    }
    #: the measured creatinine clearance of a group (Table 1) [ml/min], which
    #: `renal_function` of the library puts relative to the healthy rate of
    #: the individual of the simulation (its body weight and its cirrhosis)
    creatinine_clearances: ClassVar[dict[str, float]] = {
        "normal": 99.4,
        "mild": 88.2,
        "moderate": 122.8,
        "severe": 112.0,
    }
    #: a choice of the model: the late means of Fig1 (120-168 h, in pkdb_data)
    #: are read at the resolution of the linear axes of the raster figure
    #: (1 px 0.23 ng/ml total, 0.014 ng/ml free) and are not monotone, the
    #: points after 96 h are not used
    tmax_data = 96  # [hr]

    hepatic_impairment: ClassVar[dict[str, float]] = {
        "normal": LenvatinibSimulationExperiment.cirrhosis_map["Control"],
        "mild": LenvatinibSimulationExperiment.cirrhosis_map["Mild cirrhosis"],
        "moderate": LenvatinibSimulationExperiment.cirrhosis_map["Moderate cirrhosis"],
        "severe": LenvatinibSimulationExperiment.cirrhosis_map["Severe cirrhosis"],
    }

    markers: ClassVar[dict[str, str]] = {  # as in Fig1
        "normal": "s",
        "mild": "*",
        "moderate": "^",
        "severe": "o",
    }

    info_pk: ClassVar[dict[str, str]] = {
        "Carm_lvn": "lenvatinib",
        "Carm_free_uc_lvn": "free_lenvatinib",
    }

    @override
    def datasets(self) -> dict[str, DataSet]:
        dsets = {}
        for fig_id in ["Fig1"]:
            df = self.load_dataframe(fig_id)
            df = df[df.time <= self.tmax_data]
            for label, df_label in df.groupby("label"):
                label = str(label)
                dset = DataSet.from_df(df_label, self.ureg)
                if label.startswith(("LVN10", "LVN5")):
                    dset.unit_conversion("mean", 1 / self.Mr["lvn"])
                dsets[label] = dset

        return dsets

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations: dict[str, Simulation] = {}
        for group in self.groups:
            simulations[group] = Simulation(
                time_unit="hr",
                end=100,
                preinit_changes={
                    **self.default_changes(),
                    "PODOSE_lvn": Q(self.dose[group], "mg"),
                    "BW": Q(self.bodyweights[group], "kg"),
                    "CP_severity": Q(self.hepatic_impairment[group], "dimensionless"),
                    "f_renal_function": self.renal_function(
                        self.creatinine_clearances[group],
                        bw=self.bodyweights[group],
                        cp_severity=self.hepatic_impairment[group],
                    ),
                },
            )

        return simulations

    @override
    def fit_mappings(self) -> dict[str, FitMapping]:
        mappings: dict[str, FitMapping] = {}
        # PK
        for group in self.groups:
            for sid, name in self.info_pk.items():
                if "free" in name:
                    dataset = f"LVN{self.dose[group]}_{group}_free"
                else:
                    dataset = f"LVN{self.dose[group]}_{group}"

                mappings[f"fm_{name}_{group}"] = FitMapping(
                    self,
                    reference=FitData(
                        self,
                        dataset=dataset,
                        xid="time",
                        yid="mean",
                        yid_sd="mean_sd",
                        count="count",
                    ),
                    observable=FitData(
                        self,
                        task=f"task_{group}",
                        xid="time",
                        yid=sid,
                    ),
                    metadata=PKPDMappingMetaData(
                        tissue=Tissue.PLASMA,
                        route=Route.PO,
                        # not stated, the capsules of the programme
                        application_form=ApplicationForm.CAPSULE,
                        dosing=Dosing.SINGLE,
                        health=Health.HEALTHY
                        if group == "normal"
                        else Health.HEPATIC_IMPAIRMENT,
                        fasting=Fasting.FASTED,
                        genotype=Genotype.NR,
                    ),
                )

        return mappings

    @override
    def figures(self) -> dict[str, Figure]:
        return {
            **self._figure_pk(),
        }

    def _figure_pk(self) -> dict[str, Figure]:
        fig = Figure(
            experiment=self,
            sid="Fig1",
            name=f"{self.__class__.__name__}",
            num_cols=2,
            num_rows=1,
            height=self.panel_height,
            width=self.panel_width * 2,
            # one legend right of the panels which share the curves
            settings={"legend_scope": "row"},
        )
        plots = fig.create_plots(
            xaxis=Axis(self.axis_text(self.label_time, self.unit_time)),
            legend=True,
        )
        # Fig1: total and free lenvatinib, means without SD
        for kp, (sid, name) in enumerate(self.info_pk.items()):
            plots[kp].set_xaxis(
                self.axis_text(self.label_time, self.unit_time), min=-2, max=100
            )
            plots[kp].set_yaxis(self.axis_text(self.labels[sid], self.units[sid]))
            for group in self.groups:
                dataset = f"LVN{self.dose[group]}_{group}"
                if "free" in name:
                    dataset = f"{dataset}_free"
                # simulation
                plots[kp].add_data(
                    task=f"task_{group}",
                    xid="time",
                    yid=sid,
                    label=self.legend[group],
                    color=self.colors[group],
                )
                # data
                plots[kp].add_data(
                    dataset=dataset,
                    xid="time",
                    yid="mean",
                    count="count",
                    label=self.legend[group],
                    color=self.colors[group],
                    marker=self.markers[group],
                )

        return self.figures_by_sid(fig)


if __name__ == "__main__":
    MODEL.run_experiments(Shumaker2015, output_dir=Shumaker2015.__name__)
