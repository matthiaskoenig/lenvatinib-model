"""Simulation experiment of the study Hong2015a."""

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


class Hong2015a(LenvatinibSimulationExperiment):
    """Simulation experiment of Hong2015a.

    Patients with advanced solid tumors (schedule 2: 8 and 12 mg twice daily)
    and the expanded melanoma cohort (10 mg twice daily), lenvatinib tablets.
    On cycle 1 day 1 and cycle 2 day 1 (day 29) a single morning dose was
    given, twice daily dosing on the other days. Fig. 2 shows the mean without
    SD; the 10 mg series are swapped in the legend of the publication (the
    filled triangles start at the steady state pre-dose level), the data
    follow the markers. The cohorts are men and women (the whole study 40
    men of 77, the melanoma cohort 16 of 26) and run on the male build of
    the model.
    """

    cancer = True

    colors: ClassVar[dict[str, str]] = {
        "LVN8_sched2_single": "tab:red",
        "LVN10_melanoma_single": "tab:blue",
        "LVN12_sched2_single": "tab:green",
        "LVN8M_sched2_multi": "tab:red",
        "LVN10M_melanoma_multi": "tab:blue",
    }
    groups: ClassVar[list[str]] = list(colors.keys())

    # body weight not reported, the reference body weight of the model
    bodyweight = 75  # [kg]

    doses: ClassVar[dict[str, float]] = {
        "LVN8_sched2_single": 8,  # [mg],
        "LVN10_melanoma_single": 10,  # [mg],
        "LVN12_sched2_single": 12,  # [mg],
        "LVN8M_sched2_multi": 8,  # [mg],
        "LVN10M_melanoma_multi": 10,  # [mg],
    }
    legend: ClassVar[dict[str, str]] = {
        "LVN8_sched2_single": "8 mg C1D1",
        "LVN10_melanoma_single": "10 mg C1D1",
        "LVN12_sched2_single": "12 mg C1D1",
        "LVN8M_sched2_multi": "8 mg bid, C2D1",
        "LVN10M_melanoma_multi": "10 mg bid, C2D1",
    }
    infos_pk: ClassVar[dict[str, str]] = {
        "Carm_lvn": "lenvatinib",
    }

    @override
    def datasets(self) -> dict[str, DataSet]:
        dsets = {}
        for fig_id in ["Fig2"]:
            df = self.load_dataframe(fig_id)
            for label, df_label in df.groupby("label"):
                label = str(label)
                dset = DataSet.from_df(df_label, self.ureg)
                if label.endswith("lenvatinib"):
                    dset.unit_conversion("mean", 1 / self.Mr["lvn"])
                dsets[label] = dset

        return dsets

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations: dict[str, Simulation] = {}
        for group in self.groups:
            if group.endswith("single"):
                # single dosing
                simulations[group] = Simulation(
                    time_unit="hr",
                    end=25,
                    preinit_changes={
                        **self.default_changes(),
                        "BW": Q(self.bodyweight, "kg"),
                        "PODOSE_lvn": Q(self.doses[group], "mg"),
                    },
                )
            elif group.endswith("multi"):
                # the C2D1 schedule of the interventions LVN8M and LVN10M: a
                # single dose on day 1, twice daily from day 2 to day 28 (24 to
                # 660 hr), the single dose of cycle 2 day 1 at 672 hr
                dose_times = [0] + [24 + 12 * k for k in range(54)] + [672]
                simulations[group] = Simulation(
                    time_unit="hr",
                    end=697,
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
                        application_form=ApplicationForm.TABLET,
                        dosing=Dosing.MULTIPLE
                        if group.endswith("multi")
                        else Dosing.SINGLE,
                        health=Health.CANCER,
                        fasting=Fasting.NR,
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
            experiment=self, sid="Fig2", name=f"{self.__class__.__name__}", num_rows=2
        )
        plots = fig.create_plots(
            xaxis=Axis(self.axis_text(self.label_time, self.unit_time)), legend=True
        )
        plots[1].set_xaxis(
            self.axis_text(self.label_time, self.unit_time), min=670, max=698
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
    MODEL.run_experiments(Hong2015a, output_dir=Hong2015a.__name__)
