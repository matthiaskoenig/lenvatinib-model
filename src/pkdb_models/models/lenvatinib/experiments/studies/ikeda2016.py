"""Simulation experiment of the study Ikeda2016."""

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
from sbmlsim.simulation import Change, Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)


class Ikeda2016(LenvatinibSimulationExperiment):
    """Simulation experiment of Ikeda2016.

    Japanese patients with advanced hepatocellular carcinoma (HCC) of
    Child-Pugh class A (12 mg) and B (8 mg), once daily on an empty stomach,
    profiles on day 1 and day 15 of cycle 1. Fig. 1 compares them with
    European patients with solid tumors at 12 and 25 mg of an earlier phase I
    study (Boss2012, ref. 19 of the publication; sampling at 0.25 to 24 hr,
    once daily after an overnight fast, profiles on the days 1, 8, 15 and 22
    of cycle 1, 11 patients of 25 mg took the dose of day 15 or 22 fed in a
    random order; the day of the multiple dose profile is not given in
    Ikeda2016 and is simulated as day 15, fasted). The formulation of
    the HCC study is not reported. The patients are mostly men (the HCC
    study 17 of 20, Child-Pugh A 6 of 9 and Child-Pugh B 11 of 11) and run
    on the male build of the model.
    """

    cancer = True

    colors: ClassVar[dict[str, str]] = {
        "LVN12_CPA_single": "tab:red",
        "LVN8_CPB_single": "tab:blue",
        "LVN12_TUMOR_single": "tab:green",
        "LVN25_TUMOR_single": "tab:grey",
        "LVN12M_CPA_multi": "tab:red",
        "LVN8M_CPB_multi": "tab:blue",
        "LVN12M_TUMOR_multi": "tab:green",
        "LVN25M_TUMOR_multi": "tab:grey",
    }
    groups: ClassVar[list[str]] = list(colors.keys())

    # body weight not reported (Japanese HCC patients, European patients with
    # solid tumors), the reference body weight of the model
    bodyweight = 75  # [kg]

    #: hepatic function of the groups, Child-Pugh A (score 5-6) as mild and B
    #: (score 7-8) as moderate cirrhosis; the solid tumor patients have no
    #: liver disease
    hepatic_impairment: ClassVar[dict[str, float]] = {
        "CPA": LenvatinibSimulationExperiment.cirrhosis_map["Mild cirrhosis"],
        "CPB": LenvatinibSimulationExperiment.cirrhosis_map["Moderate cirrhosis"],
        "TUMOR": LenvatinibSimulationExperiment.cirrhosis_map["Control"],
    }

    doses: ClassVar[dict[str, float]] = {
        "LVN12_CPA_single": 12,  # [mg],
        "LVN8_CPB_single": 8,  # [mg],
        "LVN12_TUMOR_single": 12,  # [mg],
        "LVN25_TUMOR_single": 25,  # [mg],
        "LVN12M_CPA_multi": 12,  # [mg],
        "LVN8M_CPB_multi": 8,  # [mg],
        "LVN12M_TUMOR_multi": 12,  # [mg],
        "LVN25M_TUMOR_multi": 25,  # [mg],
    }
    legend: ClassVar[dict[str, str]] = {
        "LVN12_CPA_single": "12 mg HCC CPA, day 1",
        "LVN8_CPB_single": "8 mg HCC CPB, day 1",
        "LVN12_TUMOR_single": "12 mg solid tumour, day 1",
        "LVN25_TUMOR_single": "25 mg solid tumour, day 1",
        "LVN12M_CPA_multi": "12 mg HCC CPA, day 15",
        "LVN8M_CPB_multi": "8 mg HCC CPB, day 15",
        "LVN12M_TUMOR_multi": "12 mg solid tumour, day 15",
        "LVN25M_TUMOR_multi": "25 mg solid tumour, day 15",
    }
    infos_pk: ClassVar[dict[str, str]] = {
        "Carm_lvn": "lenvatinib",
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
                dsets[label] = dset

        return dsets

    @staticmethod
    def _population(group: str) -> str:
        """The population of a group: CPA, CPB or TUMOR."""
        return group.split("_")[1]

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations: dict[str, Simulation] = {}
        for group in self.groups:
            cp_severity = Q(
                self.hepatic_impairment[self._population(group)], "dimensionless"
            )
            if group.endswith("single"):
                # single dosing
                simulations[group] = Simulation(
                    time_unit="hr",
                    end=24,
                    preinit_changes={
                        **self.default_changes(),
                        "BW": Q(self.bodyweight, "kg"),
                        "CP_severity": cp_severity,
                        "PODOSE_lvn": Q(self.doses[group], "mg"),
                    },
                )
            elif group.endswith("multi"):
                # once daily dosing, the profile of day 15 follows the 15th dose
                # at 336 hr (the pre-dose sample at 336 hr is compared with the
                # state before the dose)
                dose_times = [24 * k for k in range(15)]
                simulations[group] = Simulation(
                    time_unit="hr",
                    end=360,
                    preinit_changes={
                        **self.default_changes(),
                        "BW": Q(self.bodyweight, "kg"),
                        "CP_severity": cp_severity,
                    },
                    changes=[
                        Change(
                            dose_times[:1], {"PODOSE_lvn": Q(self.doses[group], "mg")}
                        ),
                        self.add_doses(
                            dose_times[1:], {"PODOSE_lvn": Q(self.doses[group], "mg")}
                        ),
                    ],
                )

        return simulations

    @override
    def fit_mappings(self) -> dict[str, FitMapping]:
        mappings = {}
        # PK
        for sid in self.infos_pk:
            for group in self.groups:
                name = self.infos_pk[sid]
                hcc = self._population(group) in {"CPA", "CPB"}
                mappings[f"fm_{group}_{name}"] = FitMapping(
                    self,
                    reference=FitData(
                        self,
                        dataset=f"{group}_{name}",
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
                        application_form=ApplicationForm.NR,
                        dosing=Dosing.MULTIPLE
                        if group.endswith("multi")
                        else Dosing.SINGLE,
                        health=Health.HCC if hcc else Health.CANCER,
                        # the HCC patients took lenvatinib on an empty stomach,
                        # the patients of Boss2012 after an overnight fast
                        fasting=Fasting.FASTED,
                        coadministration=Coadministration.NONE,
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
            experiment=self, sid="Fig1", name=f"{self.__class__.__name__}", num_rows=2
        )
        plots = fig.create_plots(
            xaxis=Axis(self.axis_text(self.label_time, self.unit_time)), legend=True
        )
        plots[1].set_xaxis(
            self.axis_text(self.label_time, self.unit_time), min=334, max=362
        )
        for group in self.groups:
            if group.endswith("single"):
                kp = 0
            elif group.endswith("multi"):
                kp = 1

            plots[kp].set_yaxis(self.axis_text(self.label_lvn_plasma, self.unit_lvn))
            for sid in self.infos_pk:
                name = self.infos_pk[sid]

                # simulation
                plots[kp].add_data(
                    task=f"task_{group}",
                    xid="time",
                    yid=sid,
                    label=f"sim: {self.legend[group]}",
                    color=self.colors[group],
                )
                # data
                plots[kp].add_data(
                    dataset=f"{group}_{name}",
                    xid="time",
                    yid="mean",
                    yid_sd="mean_sd",
                    count="count",
                    label=f"exp: {self.legend[group]}",
                    color=self.colors[group],
                )

        return self.figures_by_sid(fig)


if __name__ == "__main__":
    MODEL.run_experiments(Ikeda2016, output_dir=Ikeda2016.__name__)
