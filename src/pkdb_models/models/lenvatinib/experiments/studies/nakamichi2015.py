"""Simulation experiment of the study Nakamichi2015."""

from typing import ClassVar, override

from pkpdsim.metadata import (
    ApplicationForm,
    Coadministration,
    DataType,
    Dosing,
    Fasting,
    Genotype,
    Health,
    PKPDData,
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


class Nakamichi2015(LenvatinibSimulationExperiment):
    """Simulation experiment of Nakamichi2015.

    Phase 1 dose escalation (3+3) in Japanese patients with advanced solid
    tumors (mostly sarcoma): lenvatinib capsules 20 mg (n=3, all female, median
    BW 48 kg) or 24 mg (n=6, median BW 60 kg) once daily in the morning,
    continuously in 28-day cycles. On the PK days (day 1 and day 15 of cycle 1)
    the dose was taken fasted; samples predose and 1, 2, 4, 8 and 24 h after
    the dose. Day 15 is the 15th daily dose (steady state by day 8). Table 3:
    CLss/F 6.2 l/h, accumulation ratio of the AUC 1.3-1.4. The patients are
    mostly women (7 of 9: the 20 mg cohort is all female, the 24 mg cohort has
    4 women of 6), so every simulation runs on the female build of the model
    (`sex`).

    The plasma VEGF of the pooled cohort (Fig. 3d, box plots, median and range
    of the 9 patients) rises from 25.4 ng/l before the first dose to 89.8 ng/l
    on day 15. It is simulated from the median baseline of the study
    (`PD__VEGF_ref`) with the dose of the cohort averaged over its patients
    (`pd_dose`, 22.7 mg daily) and their body weight (`pd_bodyweight`). The
    PD component was fitted to serum VEGF (Finn2021), whose relative rise is
    smaller (serum carries the VEGF released by the platelets on clotting), so
    the plasma VEGF is a validation of the PD component, not training data.
    """

    cancer = True

    #: most patients are women: the female build of the model
    sex: ClassVar[Sex] = Sex.FEMALE

    colors: ClassVar[dict[str, str]] = {
        "LVN_20_D1": "tab:red",
        "LVN_24_D1": "tab:blue",
        "LVN_20_D15": "tab:red",
        "LVN_24_D15": "tab:blue",
    }
    groups: ClassVar[list[str]] = list(colors.keys())

    bodyweights: ClassVar[dict[str, float]] = {
        "LVN_20_D1": 48,  # [kg],
        "LVN_24_D1": 60,  # [kg]
        "LVN_20_D15": 48,  # [kg],
        "LVN_24_D15": 60,  # [kg]
    }
    doses: ClassVar[dict[str, float]] = {
        "LVN_20_D1": 20,  # [mg],
        "LVN_24_D1": 24,  # [mg]
        "LVN_20_D15": 20,  # [mg],
        "LVN_24_D15": 24,  # [mg]
    }
    legend: ClassVar[dict[str, str]] = {
        "LVN_20_D1": "20 mg",
        "LVN_24_D1": "24 mg",
        "LVN_20_D15": "20 mg",
        "LVN_24_D15": "24 mg",
    }
    infos_pk: ClassVar[dict[str, str]] = {
        "Carm_lvn": "lenvatinib",
    }

    #: the plasma VEGF of the pooled cohort: the mean daily dose [mg] and body
    #: weight [kg] of its 9 patients, its days of treatment until the sample
    #: of day 15 and the label of its data
    pd_dose = (3 * 20 + 6 * 24) / 9
    pd_bodyweight = (3 * 48 + 6 * 60) / 9
    pd_days = 14
    pd_label = "concentration_VEGF_plasma_LVN20_24_all"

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
        df = self.load_dataframe("Fig3")
        dsets["VEGF_plasma"] = DataSet.from_df(
            df[df["label"] == self.pd_label], self.ureg
        )

        return dsets

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations: dict[str, Simulation] = {}
        for group in self.groups:
            if group.endswith("D1"):
                # single dosing
                simulations[group] = Simulation(
                    time_unit="hr",
                    end=25,
                    preinit_changes={
                        **self.default_changes(),
                        "PODOSE_lvn": Q(self.doses[group], "mg"),
                        "BW": Q(self.bodyweights[group], "kg"),
                    },
                )
            elif group.endswith("D15"):
                # multiple dosing: day 15 of cycle 1 is the 15th daily dose at
                # 336 hr, which the data of the profile follow (336 to 360 hr;
                # the pre-dose sample at 336 hr is compared with the state
                # before the dose)
                dose_times = [24 * k for k in range(15)]
                simulations[group] = Simulation(
                    time_unit="hr",
                    end=14 * 24 + 25,
                    preinit_changes={
                        **self.default_changes(),
                        "BW": Q(self.bodyweights[group], "kg"),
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

        # the plasma VEGF: daily doses from the median baseline of the cohort
        # until the sample before the dose of day 15
        df = self.load_dataframe("Fig3")
        baseline = df[(df["label"] == self.pd_label) & (df["time"] == 0)].iloc[0]
        dose_times = [24.0 * k for k in range(self.pd_days)]
        amount = {"PODOSE_lvn": Q(self.pd_dose, "mg")}
        simulations["LVN_PD"] = Simulation(
            time_unit="hr",
            end=24.0 * self.pd_days,
            preinit_changes={
                **self.default_changes(),
                "BW": Q(self.pd_bodyweight, "kg"),
                "PD__VEGF_ref": Q(float(baseline["median"]), str(baseline["unit"])),
            },
            changes=[
                Change(dose_times[:1], amount),
                self.add_doses(dose_times[1:], amount),
            ],
        )
        return simulations

    @override
    def fit_mappings(self) -> dict[str, FitMapping]:
        mappings = {}
        # PK
        for sid, name in self.infos_pk.items():
            for group in self.groups:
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
                        fasting=Fasting.FASTED,
                        coadministration=Coadministration.NONE,
                        genotype=Genotype.NR,
                    ),
                )

        mappings["fm_pd_VEGF_plasma"] = FitMapping(
            self,
            reference=FitData(
                self,
                dataset="VEGF_plasma",
                xid="time",
                yid="median",
                count="count",
            ),
            observable=FitData(self, task="task_LVN_PD", xid="time", yid="PD__VEGF"),
            metadata=PKPDMappingMetaData(
                tissue=Tissue.PLASMA,
                route=Route.PO,
                application_form=ApplicationForm.CAPSULE,
                dosing=Dosing.MULTIPLE,
                health=Health.CANCER,
                fasting=Fasting.FASTED,
                coadministration=Coadministration.NONE,
                genotype=Genotype.NR,
                data=PKPDData.PD,
                data_type=DataType.MEDIAN,
            ),
        )
        return mappings

    @override
    def figures(self) -> dict[str, Figure]:
        return {
            **self._figure_pk(),
            **self._figure_pd(),
        }

    def _figure_pd(self) -> dict[str, Figure]:
        """Get the figure of the plasma VEGF of Figure 3d."""
        fig = Figure(
            experiment=self,
            sid="Fig3",
            name=f"{self.__class__.__name__}",
            height=self.panel_height,
            width=self.panel_width,
        )
        plot = fig.create_plots(
            xaxis=Axis(self.axis_text(self.label_time, "day")), legend=True
        )[0]
        plot.set_yaxis(self.axis_text("plasma VEGF", self.unit_biomarker))
        plot.add_data(
            task="task_LVN_PD",
            xid="time",
            yid="PD__VEGF",
            label=f"sim: {self.pd_dose:.1f} mg daily",
            color="tab:green",
        )
        plot.add_data(
            dataset="VEGF_plasma",
            xid="time",
            yid="median",
            count="count",
            label="exp: median",
            color="tab:green",
        )
        return self.figures_by_sid(fig)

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
        # rows: day 1 (single dose), day 15 (15th daily dose); columns: linear
        # and log scale
        for kp, plot in enumerate(plots):
            # day 15 follows the 15th dose at 336 hr
            start = 0 if kp < 2 else 336
            plot.set_xaxis(
                self.axis_text(self.label_time, self.unit_time),
                min=start - 1,
                max=start + 25,
            )
            if kp % 2 == 0:
                plot.set_yaxis(self.axis_text(self.label_lvn_plasma, self.unit_lvn))
            else:
                plot.set_yaxis(
                    self.axis_text(self.label_lvn_plasma, self.unit_lvn),
                    scale="log",
                    min=10,
                )
            plot.title = "day 1" if kp < 2 else "day 15"

        for group in self.groups:
            row = 0 if group.endswith("D1") else 1
            for plot in plots[2 * row : 2 * row + 2]:
                for sid, name in self.infos_pk.items():
                    # simulation
                    plot.add_data(
                        task=f"task_{group}",
                        xid="time",
                        yid=sid,
                        label=self.legend[group],
                        color=self.colors[group],
                    )
                    # data
                    plot.add_data(
                        dataset=f"{group}_{name}",
                        xid="time",
                        yid="mean",
                        yid_sd="mean_sd",
                        count="count",
                        label=self.legend[group],
                        color=self.colors[group],
                    )

        return self.figures_by_sid(fig)


if __name__ == "__main__":
    MODEL.run_experiments(Nakamichi2015, output_dir=Nakamichi2015.__name__)
