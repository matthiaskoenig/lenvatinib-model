"""Simulation experiment of the study Shumaker2014a."""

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


class Shumaker2014a(LenvatinibSimulationExperiment):
    """Simulation experiment of Shumaker2014a.

    Open-label sequential drug interaction study in 15 healthy subjects (11 M,
    4 F, BMI 24.2, body weight not reported): lenvatinib mesylate 24 mg
    (capsules) after a 10 h fast, alone (day 1), with a single dose of
    rifampicin 600 mg (day 15) and after 14 days of rifampicin 600 mg daily
    (day 43, n=14). Total and free (unbound) plasma lenvatinib up to 72 h in
    Fig1. Table 2 (geometric means): alone Cmax 274 ng/ml, AUCinf 2370
    ng*h/ml, t1/2 22 h, CL/F 10.1 l/h; single rifampicin AUC x1.31, Cmax
    x1.33 (P-gp and OATP inhibition); multiple rifampicin AUC x0.82, Cmax x1.00
    (induction). Free/total AUC 2.5 %. The subjects are mostly men (11 of
    15) and run on the male build of the model.
    """

    colors: ClassVar[dict[str, str]] = {
        "alone": "black",
        "single": "tab:blue",
        "multi": "tab:green",
    }
    groups: ClassVar[list[str]] = list(colors.keys())

    #: not reported, the reference body weight (BMI 24.2)
    bodyweight = 75  # [kg]

    dose: ClassVar[dict[str, float]] = {  # [mg]
        "alone": 24,
        "single": 24,
        "multi": 24,
    }
    interventions: ClassVar[dict[str, str]] = {
        "alone": "LVN24",
        "single": "LVN24_RMP600",
        "multi": "LVN24_RMP600M",
    }

    #: the hepatic CYP3A4 activity with rifampicin, literature values of the
    #: base experiment (not fitted). The single dose inhibits P-gp and OATP,
    #: which the model does not have (no change of CYP3A4, the arm is a
    #: limitation); 14 days of rifampicin induce CYP3A4.
    f_cyp3a4: ClassVar[dict[str, float]] = {
        "alone": LenvatinibSimulationExperiment.cyp3a4_interaction["none"],
        "single": LenvatinibSimulationExperiment.cyp3a4_interaction[
            "rifampicin single"
        ],
        "multi": LenvatinibSimulationExperiment.cyp3a4_interaction[
            "rifampicin multiple"
        ],
    }

    legend: ClassVar[dict[str, str]] = {
        "alone": "24 mg",
        "single": "24 mg + rifampicin 600 mg single dose",
        "multi": "24 mg + rifampicin 600 mg for 14 days",
    }

    info_pk: ClassVar[dict[str, str]] = {
        "Carm_lvn": "lenvatinib",
        "Carm_free_lvn": "free_lenvatinib",
    }

    @override
    def datasets(self) -> dict[str, DataSet]:
        dsets = {}
        for fig_id in ["Fig1"]:
            df = self.load_dataframe(fig_id)
            for label, df_label in df.groupby("label"):
                label = str(label)
                dset = DataSet.from_df(df_label, self.ureg)
                if label.startswith("LVN24"):
                    dset.unit_conversion("mean", 1 / self.Mr["lvn"])
                dsets[self.to_sid(label)] = dset

        return dsets

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations: dict[str, Simulation] = {}
        for group in self.groups:
            simulations[self.to_sid(group)] = Simulation(
                time_unit="hr",
                end=72,
                preinit_changes={
                    **self.default_changes(),
                    "PODOSE_lvn": Q(self.dose[group], "mg"),
                    "BW": Q(self.bodyweight, "kg"),
                    # interaction with rifampicin
                    "LI__f_cyp3a4": Q(self.f_cyp3a4[group], "dimensionless"),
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
                    dataset = f"{self.interventions[group]}_{group}_free"
                else:
                    dataset = f"{self.interventions[group]}_{group}"

                mappings[self.to_sid(f"fm_{name}_{group}")] = FitMapping(
                    self,
                    reference=FitData(
                        self,
                        dataset=self.to_sid(dataset),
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
                        coadministration=Coadministration.NONE
                        if group == "alone"
                        else Coadministration.RIFAMPICIN,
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
        # Fig1b total lenvatinib, Fig1a free lenvatinib
        for kp, (sid, name) in enumerate(self.info_pk.items()):
            plots[kp].set_xaxis(
                self.axis_text(self.label_time, self.unit_time), min=-1, max=73
            )
            plots[kp].set_yaxis(self.axis_text(self.labels[sid], self.units[sid]))
            for group in self.groups:
                dataset = f"{self.interventions[group]}_{group}"
                if "free" in name:
                    dataset = f"{dataset}_free"
                # simulation
                plots[kp].add_data(
                    task=self.to_sid(f"task_{group}"),
                    xid="time",
                    yid=sid,
                    label=self.legend[group],
                    color=self.colors[group],
                )
                # data
                plots[kp].add_data(
                    dataset=self.to_sid(dataset),
                    xid="time",
                    yid="mean",
                    yid_sd="mean_sd",
                    count="count",
                    label=self.legend[group],
                    color=self.colors[group],
                )

        return self.figures_by_sid(fig)


if __name__ == "__main__":
    MODEL.run_experiments(Shumaker2014a, output_dir=Shumaker2014a.__name__)
