"""Simulation experiment of the study Backes2021."""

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
from pkpdsim.pbpk import Sex
from sbmlsim import Q
from sbmlsim.data import DataSet
from sbmlsim.fit import FitData, FitMapping
from sbmlsim.plot import Axis, Figure
from sbmlsim.simulation import Change, Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)


class Backes2021(LenvatinibSimulationExperiment):
    """Simulation experiment of Backes2021.

    All 26 patients are women (endometrial or ovarian cancer), so every
    simulation runs on the female build of the model (`sex`).
    """

    cancer = True

    #: every subject is a woman: the female build of the model
    sex: ClassVar[Sex] = Sex.FEMALE

    colors: ClassVar[dict[str, str]] = {
        "LVN_8_D1": "tab:red",
        "LVN_12_D1": "tab:green",
        "LVN_16_D1": "tab:grey",
        "LVN_20_D1": "tab:blue",
        "LVN_8_D15": "tab:red",
        "LVN_12_D15": "tab:green",
        "LVN_16_D15": "tab:grey",
        "LVN_20_D15": "tab:blue",
    }
    groups: ClassVar[list[str]] = list(colors.keys())

    # body weight not reported (26 women with endometrial or ovarian cancer),
    # the reference body weight of the model
    bodyweight = 75  # [kg]

    doses: ClassVar[dict[str, float]] = {
        "LVN_8_D1": 8,  # [mg],
        "LVN_12_D1": 12,  # [mg],
        "LVN_16_D1": 16,  # [mg],
        "LVN_20_D1": 20,  # [mg],
        "LVN_8_D15": 8,  # [mg],
        "LVN_12_D15": 12,  # [mg],
        "LVN_16_D15": 16,  # [mg],
        "LVN_20_D15": 20,  # [mg],
    }
    legend: ClassVar[dict[str, str]] = {
        "LVN_8_D1": "8 mg C1D1",
        "LVN_12_D1": "12 mg C1D1",
        "LVN_16_D1": "16 mg C1D1",
        "LVN_20_D1": "20 mg C1D1",
        "LVN_8_D15": "8 mg C1D15",
        "LVN_12_D15": "12 mg C1D15",
        "LVN_16_D15": "16 mg C1D15",
        "LVN_20_D15": "20 mg C1D15",
    }
    infos_pk: ClassVar[dict[str, str]] = {
        "Carm_lvn": "lenvatinib",
    }

    @override
    def datasets(self) -> dict[str, DataSet]:
        dsets = {}
        for fig_id in ["FigS1"]:
            df = self.load_dataframe(fig_id)
            for label, df_label in df.groupby("label"):
                label = str(label)
                dset = DataSet.from_df(df_label, self.ureg)
                dsets[label] = dset

        return dsets

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations: dict[str, Simulation] = {}
        for group in self.groups:
            if group.endswith("D1"):
                # single dosing
                simulations[group] = Simulation(
                    time_unit="hr",
                    end=8,
                    preinit_changes={
                        **self.default_changes(),
                        "BW": Q(self.bodyweight, "kg"),
                        "PODOSE_lvn": Q(self.doses[group], "mg"),
                    },
                )

            elif group.endswith("D15"):
                # once daily dosing, the profile of cycle 1 day 15 follows the
                # 15th dose at 336 hr (the pre-dose sample at 336 hr is
                # compared with the state before the dose)
                dose_times = [24 * k for k in range(15)]
                simulations[group] = Simulation(
                    time_unit="hr",
                    end=344,
                    preinit_changes={
                        **self.default_changes(),
                        "BW": Q(self.bodyweight, "kg"),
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
                        application_form=ApplicationForm.CAPSULE,
                        dosing=Dosing.MULTIPLE
                        if group.endswith("D15")
                        else Dosing.SINGLE,
                        health=Health.CANCER,
                        fasting=Fasting.NR,
                        # weekly paclitaxel 80 mg/m^2 IV (no pharmacokinetic
                        # interaction known); the premedication (corticosteroid,
                        # diphenhydramine, H2 antagonist) is part of the regimen
                        coadministration=Coadministration.PACLITAXEL,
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
            experiment=self, sid="FigS1", name=f"{self.__class__.__name__}", num_rows=2
        )
        plots = fig.create_plots(
            xaxis=Axis(self.axis_text(self.label_time, self.unit_time)), legend=True
        )
        plots[1].set_xaxis(
            self.axis_text(self.label_time, self.unit_time), min=334, max=344
        )
        for group in self.groups:
            if group.endswith("D1"):
                kp = 0
            elif group.endswith("D15"):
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
    MODEL.run_experiments(Backes2021, output_dir=Backes2021.__name__)
