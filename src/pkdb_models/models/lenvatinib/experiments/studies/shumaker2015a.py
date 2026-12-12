"""Simulation experiment of the study Shumaker2015a."""

from typing import ClassVar, override

from pkpdsim.metadata import (
    ApplicationForm,
    Coadministration,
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


class Shumaker2015a(LenvatinibSimulationExperiment):
    """Simulation experiment of Shumaker2015a.

    Randomized two-period crossover in healthy subjects (16 in the PK set,
    median BW 78.5 kg): ketoconazole 400 mg or placebo daily for 18 days and
    lenvatinib 5 mg (capsules) on day 5 of each period after a 10 h fast, no
    food for 4 h; 14-day washout. Fig1: semilog means, placebo -SE,
    ketoconazole +SE. Table 1: placebo Cmax 45.1 ng/ml, AUCinf 584 ng*h/ml,
    t1/2 28 h, CL/F 8.8 l/h; ketoconazole AUC x1.15, Cmax x1.19, t1/2 and tmax
    unchanged. The subjects are mostly men (15 of 18) and run on the male
    build of the model.
    """

    colors: ClassVar[dict[str, str]] = {
        "LVN5": "black",
        "KTZ400_LVN5": "tab:red",
    }
    groups: ClassVar[list[str]] = list(colors.keys())

    bodyweight = 78.5  # [kg] median

    dose: ClassVar[dict[str, float]] = {  # [mg]
        "LVN5": 5,
        "KTZ400_LVN5": 5,
    }
    legend: ClassVar[dict[str, str]] = {
        "LVN5": "5 mg + placebo",
        "KTZ400_LVN5": "5 mg + ketoconazole 400 mg",
    }
    infos_pk: ClassVar[dict[str, str]] = {
        "Carm_lvn": "lenvatinib",
    }
    #: the hepatic CYP3A4 activity with ketoconazole, the literature value of
    #: the base experiment (not fitted)
    cyp3a4_activities: ClassVar[dict[str, float]] = {
        "LVN5": LenvatinibSimulationExperiment.cyp3a4_interaction["none"],
        "KTZ400_LVN5": LenvatinibSimulationExperiment.cyp3a4_interaction[
            "ketoconazole"
        ],
    }

    @override
    def datasets(self) -> dict[str, DataSet]:
        dsets = {}
        for fig_id in ["Fig1"]:
            df = self.load_dataframe(fig_id)
            for label, df_label in df.groupby("label"):
                label = str(label)
                dset = DataSet.from_df(df_label, self.ureg)
                if label.endswith("lenvatinib"):
                    dset.unit_conversion("mean", 1 / self.Mr["lvn"])
                dsets[self.to_sid(label)] = dset

        return dsets

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations: dict[str, Simulation] = {}
        for group in self.groups:
            simulations[self.to_sid(group)] = Simulation(
                time_unit="hr",
                end=121,
                preinit_changes={
                    **self.default_changes(),
                    "PODOSE_lvn": Q(self.dose[group], "mg"),
                    "BW": Q(self.bodyweight, "kg"),
                    "LI__f_cyp3a4": Q(self.cyp3a4_activities[group], "dimensionless"),
                },
            )
        return simulations

    @override
    def fit_mappings(self) -> dict[str, FitMapping]:
        mappings: dict[str, FitMapping] = {}
        infos = {
            **self.infos_pk,
        }
        for sid, name in infos.items():
            for group in self.groups:
                mappings[self.to_sid(f"fm_{group}_{name}")] = FitMapping(
                    self,
                    reference=FitData(
                        self,
                        dataset=self.to_sid(f"{group}_{name}"),
                        xid="time",
                        yid="mean",
                        yid_sd="mean_sd",
                        count="count",
                    ),
                    observable=FitData(
                        self,
                        task=self.to_sid(f"task_{group}"),
                        xid="time",
                        yid=sid,
                    ),
                    metadata=PKPDMappingMetaData(
                        tissue=Tissue.PLASMA,
                        route=Route.PO,
                        application_form=ApplicationForm.CAPSULE,
                        dosing=Dosing.SINGLE,
                        health=Health.HEALTHY,
                        fasting=Fasting.FASTED,
                        coadministration=Coadministration.KETOCONAZOLE
                        if "KTZ400" in group
                        else Coadministration.NONE,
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
            xaxis=Axis(self.axis_text(self.label_time, self.unit_time)), legend=True
        )
        # linear scale and log scale (Fig1)
        plots[0].set_xaxis(
            self.axis_text(self.label_time, self.unit_time), min=-1, max=49
        )
        plots[0].set_yaxis(self.axis_text(self.label_lvn_plasma, self.unit_lvn))
        plots[1].set_yaxis(
            self.axis_text(self.label_lvn_plasma, self.unit_lvn), scale="log", min=0.5
        )
        for plot in plots:
            for sid, name in self.infos_pk.items():
                for group in self.groups:
                    # simulation
                    plot.add_data(
                        task=self.to_sid(f"task_{group}"),
                        xid="time",
                        yid=sid,
                        label=self.legend[group],
                        color=self.colors[group],
                    )
                    # data
                    plot.add_data(
                        dataset=self.to_sid(f"{group}_{name}"),
                        xid="time",
                        yid="mean",
                        yid_sd="mean_sd",
                        count="count",
                        label=self.legend[group],
                        color=self.colors[group],
                    )

        return self.figures_by_sid(fig)


if __name__ == "__main__":
    MODEL.run_experiments(Shumaker2015a, output_dir=Shumaker2015a.__name__)
