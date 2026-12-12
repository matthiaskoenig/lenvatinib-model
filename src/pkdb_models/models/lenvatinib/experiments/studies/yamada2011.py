"""Simulation experiment of the study Yamada2011."""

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


class Yamada2011(LenvatinibSimulationExperiment):
    """Simulation experiment of Yamada2011.

    Phase 1 dose escalation in Japanese patients with advanced solid tumors
    (n=27, 10 M, 17 F, body weight not reported), lenvatinib (E7080),
    formulation and food not reported. Cycle 0: a single dose on
    day 1, PK up to 168 h; cycle 1, seven days later: twice daily on days 1-14
    and only the morning dose on day 14, PK up to 12 h after it. Dose levels
    0.5, 1, 2, 4, 6, 9, 13, 16 and 20 mg twice daily (n=3 each, 6 mg n=4, 20
    mg n=2 single and n=1 multiple). Table 3: Cmax and AUC dose-proportional,
    t1/2 mostly 25-36 h. The patients are mostly women (17 of 27), so every
    simulation runs on the female build of the model (`sex`).
    """

    cancer = True

    #: most patients are women: the female build of the model
    sex: ClassVar[Sex] = Sex.FEMALE

    colors: ClassVar[dict[str, str]] = {
        "LVN0_5": "black",
        "LVN1": "tab:blue",
        "LVN2": "tab:orange",
        "LVN4": "tab:green",
        "LVN6": "tab:red",
        "LVN9": "tab:brown",
        "LVN13": "tab:purple",
        "LVN16": "darkred",
        "LVN20": "darkgreen",
    }
    groups: ClassVar[list[str]] = list(colors.keys())

    doses: ClassVar[dict[str, float]] = {  # [mg] twice daily
        "LVN0_5": 0.5,
        "LVN1": 1,
        "LVN2": 2,
        "LVN4": 4,
        "LVN6": 6,
        "LVN9": 9,
        "LVN13": 13,
        "LVN16": 16,
        "LVN20": 20,
    }
    infos_pk: ClassVar[dict[str, str]] = {
        "Carm_lvn": "lenvatinib",
    }
    #: not reported: Japanese patients with solid tumors, mostly women
    #: (Nakamichi2015, the same population: median 48 and 60 kg)
    bodyweight = 60  # [kg]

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
                dsets[label] = dset

        return dsets

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations: dict[str, Simulation] = {}
        for group in self.groups:
            # single dosing
            simulations[f"single_{group}"] = Simulation(
                time_unit="hr",
                end=170,
                preinit_changes={
                    **self.default_changes(),
                    "PODOSE_lvn": Q(self.doses[group], "mg"),
                    "BW": Q(self.bodyweight, "kg"),
                },
            )

            # multiple dosing: twice daily on days 1-14 of cycle 1 and only the
            # morning dose on day 14 (27 doses every 12 h), the data are
            # reported after the last dose; the single dose of cycle 0 a week
            # before is left out (less than 0.1 % of Cmax remains)
            dose_times = [12 * k for k in range(27)]
            simulations[f"multiple_{group}"] = Simulation(
                time_unit="hr",
                end=26 * 12 + 24,
                time_shift=-26 * 12,
                preinit_changes={
                    **self.default_changes(),
                    "BW": Q(self.bodyweight, "kg"),
                },
                changes=[
                    Change(dose_times[:1], {"PODOSE_lvn": Q(self.doses[group], "mg")}),
                    self.add_doses(
                        dose_times[1:], {"PODOSE_lvn": Q(self.doses[group], "mg")}
                    ),
                ],
            )

        return simulations

    @override
    def fit_mappings(self) -> dict[str, FitMapping]:
        mappings: dict[str, FitMapping] = {}
        # PK
        for sid, name in self.infos_pk.items():
            for group in self.groups:
                for dosing in ["single", "multiple"]:
                    mappings[f"fm_{dosing}_{group}_{name}"] = FitMapping(
                        self,
                        reference=FitData(
                            self,
                            dataset=f"{dosing}_{group}_{name}",
                            xid="time",
                            yid="mean",
                            yid_sd="mean_sd",
                            count="count",
                        ),
                        observable=FitData(
                            self,
                            task=f"task_{dosing}_{group}",
                            xid="time",
                            yid=sid,
                        ),
                        metadata=PKPDMappingMetaData(
                            tissue=Tissue.PLASMA,
                            route=Route.PO,
                            application_form=ApplicationForm.NR,
                            dosing=Dosing.SINGLE
                            if dosing == "single"
                            else Dosing.MULTIPLE,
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
            experiment=self,
            sid="Fig1",
            name=f"{self.__class__.__name__}",
            num_rows=2,
            num_cols=2,
            # one legend per row, right of the panels which share the curves
            settings={"legend_scope": "row"},
        )
        plots = fig.create_plots(
            xaxis=Axis(self.axis_text(self.label_time, self.unit_time)), legend=True
        )
        # rows: single dose (Fig1A, up to 168 h) and the last dose of twice
        # daily dosing (Fig1B, up to 12 h); columns: linear and log scale
        for kp, plot in enumerate(plots):
            if kp % 2 == 0:
                plot.set_yaxis(self.axis_text(self.label_lvn_plasma, self.unit_lvn))
            else:
                plot.set_yaxis(
                    self.axis_text(self.label_lvn_plasma, self.unit_lvn),
                    scale="log",
                    min=0.2 if kp == 1 else 4,
                )
        plots[0].set_xaxis(
            self.axis_text(self.label_time, self.unit_time), min=-1, max=25
        )
        plots[1].set_xaxis(
            self.axis_text(self.label_time, self.unit_time), min=-2, max=170
        )
        for plot in plots[2:]:
            plot.set_xaxis(
                self.axis_text(self.label_time, self.unit_time), min=-0.5, max=12.5
            )
        plots[0].title = plots[1].title = "single dose"
        plots[2].title = plots[3].title = "twice daily, day 14"

        for row, dosing in enumerate(["single", "multiple"]):
            for plot in plots[2 * row : 2 * row + 2]:
                for group in self.groups:
                    label = f"{self.doses[group]:g} mg"
                    for sid, name in self.infos_pk.items():
                        # simulation
                        plot.add_data(
                            task=f"task_{dosing}_{group}",
                            xid="time",
                            yid=sid,
                            label=label,
                            color=self.colors[group],
                        )
                        # data
                        plot.add_data(
                            dataset=f"{dosing}_{group}_{name}",
                            xid="time",
                            yid="mean",
                            yid_sd="mean_sd",
                            count="count",
                            label=label,
                            color=self.colors[group],
                        )

        return self.figures_by_sid(fig)


if __name__ == "__main__":
    MODEL.run_experiments(Yamada2011, output_dir=Yamada2011.__name__)
