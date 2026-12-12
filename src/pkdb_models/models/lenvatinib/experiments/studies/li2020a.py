"""Simulation experiment of the study Li2020a."""

from collections.abc import Mapping
from types import MappingProxyType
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
from sbmlsim.simulation import Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)


class Li2020a(LenvatinibSimulationExperiment):
    """Simulation experiment of Li2020a.

    Healthy Chinese volunteers, a single dose of 8 mg lenvatinib (capsules).
    The groups CC and CT+TT are the ABCB1 genotypes of c.3435C>T (13 and 19
    subjects, see TabGroups), not those of c.1236C>T, whose pharmacokinetic
    parameters Tab2S reports as well.

    Each group mixes fasted subjects and subjects with a high fat meal 30 min
    before the dose (CC 9 fasted/4 fed, CT+TT 7 fasted/12 fed); the
    publication reports the profiles only by genotype. The groups are
    simulated fasted (`Fasting.NR`, no mixture of the fasted and the fed
    profiles), food delays tmax by 2-3 hr without a significant change of the
    exposure (Tab. 4). The difference between the genotypes is confounded by
    the food (tmax 5.0 vs 2.5 hr is the food effect), so the model has no
    effect of the ABCB1 genotype; the genotype is metadata only. The exposure
    is 2-3 fold lower than in all other studies (CL/F 9.5-13.6 l/hr).

    The CT+TT group is mostly women (11 of 19) and runs on the female build of
    the model (`simulation_sexes`), the CC group is men (12 of 13) and runs on
    the male build.
    """

    simulation_sexes: ClassVar[Mapping[str, Sex]] = MappingProxyType(
        {"CT_TT": Sex.FEMALE}
    )

    colors: ClassVar[dict[str, str]] = {
        "CC": "tab:red",
        "CT+TT": "tab:blue",
    }
    groups: ClassVar[list[str]] = list(colors.keys())
    bodyweight: ClassVar[dict[str, float]] = {  # [kg]
        "CC": 63,
        "CT+TT": 60,
    }
    bodyheight: ClassVar[dict[str, float]] = {  # [cm]
        "CC": 169,
        "CT+TT": 165,
    }
    dose: ClassVar[dict[str, float]] = {  # [mg]
        "CC": 8,
        "CT+TT": 8,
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
                if label.endswith("_lenvatinib"):
                    dset.unit_conversion("mean", 1 / self.Mr["lvn"])
                dsets[self.to_sid(label)] = dset

        return dsets

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations: dict[str, Simulation] = {}
        for group in self.groups:
            simulations[self.to_sid(group)] = Simulation(
                time_unit="hr",
                end=120,
                preinit_changes={
                    **self.default_changes(),
                    "PODOSE_lvn": Q(self.dose[group], "mg"),
                    "BW": Q(self.bodyweight[group], "kg"),
                    "HEIGHT": Q(self.bodyheight[group], "cm"),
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
                mappings[self.to_sid(f"fm_{name}_{group}")] = FitMapping(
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
                        # mixed fasted and fed subjects in each group
                        fasting=Fasting.NR,
                        coadministration=Coadministration.NONE,
                        genotype=Genotype.ABCB1_3435CC
                        if group == "CC"
                        else Genotype.ABCB1_3435CT_OR_TT,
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
        )
        plots = fig.create_plots(
            xaxis=Axis(self.axis_text(self.label_time, self.unit_time)), legend=True
        )
        plots[0].set_yaxis(self.axis_text(self.label_lvn_plasma, self.unit_lvn))
        for ks, (sid, name) in enumerate(self.infos_pk.items()):
            for group in self.groups:
                # simulation
                plots[ks].add_data(
                    task=self.to_sid(f"task_{group}"),
                    xid="time",
                    yid=sid,
                    label=f"sim: {self.dose[group]} mg {group}",
                    color=self.colors[group],
                )
                # data
                plots[ks].add_data(
                    dataset=self.to_sid(f"{group}_{name}"),
                    xid="time",
                    yid="mean",
                    yid_sd="mean_sd",
                    count="count",
                    label=f"exp: {self.dose[group]} mg {group}",
                    color=self.colors[group],
                )

        return self.figures_by_sid(fig)


if __name__ == "__main__":
    MODEL.run_experiments(Li2020a, output_dir=Li2020a.__name__)
