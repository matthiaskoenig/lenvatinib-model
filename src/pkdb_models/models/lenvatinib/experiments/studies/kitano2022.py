"""Simulation experiment of the study Kitano2022."""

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
from sbmlsim import Q
from sbmlsim.data import DataSet
from sbmlsim.fit import FitData, FitMapping
from sbmlsim.plot import Axis, Figure
from sbmlsim.simulation import Change, Simulation
from sbmlsim.units import Quantity

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)


class Kitano2022(LenvatinibSimulationExperiment):
    """Simulation experiment of Kitano2022.

    The 6 Japanese patients are 3 men and 3 women and run on the male build
    of the model.

    Figure S3 gives the serum biomarkers of the patients before the treatment
    and after 3 weeks of 20 mg daily (504 hr, before the dose of the cycle 2
    day 1), as the median with its quartiles (`with_quartiles`,
    `<marker>_serum`) and as the values of the patients
    (`<marker>_serum_individuals`). The PD component of the model is
    simulated from the medians of the baselines of the study
    (`PD__<marker>_ref`, simulation `LVN20M_PD`), so its concentrations
    compare with the data. The medians are the validation of the fit of the
    PD (`PD_VALIDATION` of `fitting/mapping_collections.py`), whose training
    data are the changes of Finn2021. The patients receive pembrolizumab 200
    mg IV every 3 weeks as well: an antibody, which does not change the PK of
    lenvatinib, but whose effect on the serum biomarkers the model does not
    have, so the validation of the PD by this study assumes it is small.
    """

    cancer = True

    colors: ClassVar[dict[str, str]] = {
        "LVN20_D1": "tab:blue",
        "LVN20M_D15": "tab:green",
    }
    groups: ClassVar[list[str]] = list(colors.keys())

    bodyweight = 62.5  # [kg], median (42.4-70.5) of the 6 Japanese patients

    doses: ClassVar[dict[str, float]] = {
        "LVN20_D1": 20,  # [mg],
        "LVN20M_D15": 20,  # [mg],
    }
    legend: ClassVar[dict[str, str]] = {
        "LVN20_D1": "20 mg C1D1",
        "LVN20M_D15": "20 mg C1D15",
    }
    infos_pk: ClassVar[dict[str, str]] = {
        "Carm_lvn": "lenvatinib",
    }

    #: the serum biomarkers of Figure S3 which the PD component of the model
    #: has, by their variable
    infos_pd: ClassVar[dict[str, str]] = {
        f"PD__{marker}": marker for marker in LenvatinibSimulationExperiment.BIOMARKERS
    }
    #: the days of daily doses of 20 mg before the second sample of Figure S3
    pd_days = 21

    @override
    def datasets(self) -> dict[str, DataSet]:
        dsets = {}
        for fig_id in ["FigS2"]:
            df = self.load_dataframe(fig_id)
            for label, df_label in df.groupby("label"):
                label = str(label)
                dset = DataSet.from_df(df_label, self.ureg)
                if label.endswith("lenvatinib"):
                    dset.unit_conversion("mean", 1 / self.Mr["lvn"])
                dsets[label] = dset

        # the serum biomarkers, the medians and the patients
        df = self.with_quartiles(self.load_dataframe("FigS3"))
        for marker in self.infos_pd.values():
            df_marker = df[df["substance"] == marker]
            unit = str(df_marker["unit"].iloc[0])
            dsets[f"{marker}_serum"] = DataSet.from_df(
                df_marker[df_marker["individual"].isna()],
                self.ureg,
                udict={"q1": unit, "q3": unit},
            )
            dsets[f"{marker}_serum_individuals"] = DataSet.from_df(
                df_marker[df_marker["individual"].notna()].drop(
                    columns=["q1", "q3", "median_sd"]
                ),
                self.ureg,
            )
        return dsets

    def pd_baselines(self) -> dict[str, Quantity]:
        """Get the medians of the biomarkers before the treatment, by variable."""
        df = self.load_dataframe("FigS3")
        df = df[df["individual"].isna() & (df["time"] == 0)]
        return {
            f"{sid}_ref": Q(
                float(df[df["substance"] == marker]["median"].iloc[0]),
                str(df[df["substance"] == marker]["unit"].iloc[0]),
            )
            for sid, marker in self.infos_pd.items()
        }

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations: dict[str, Simulation] = {}
        for group in self.groups:
            if group.endswith("D1"):
                # single dosing
                simulations[group] = Simulation(
                    time_unit="hr",
                    end=24,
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
                    end=360,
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

        # the serum biomarkers: 21 days of 20 mg daily from the baselines of
        # the study, until the sample before the dose of day 22
        dose_times = [24.0 * k for k in range(self.pd_days)]
        amount = {"PODOSE_lvn": Q(self.doses["LVN20M_D15"], "mg")}
        simulations["LVN20M_PD"] = Simulation(
            time_unit="hr",
            end=24.0 * self.pd_days,
            preinit_changes={
                **self.default_changes(),
                "BW": Q(self.bodyweight, "kg"),
                **self.pd_baselines(),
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
                        fasting=Fasting.NR,
                        # pembrolizumab 200 mg IV every 3 weeks, no
                        # pharmacokinetic interaction expected (antibody)
                        coadministration=Coadministration.PEMBROLIZUMAB,
                        genotype=Genotype.NR,
                    ),
                )
        # PD: the medians of the serum biomarkers on the days 1 and 22
        for sid, marker in self.infos_pd.items():
            mappings[f"fm_pd_{marker}_serum"] = FitMapping(
                self,
                reference=FitData(
                    self,
                    dataset=f"{marker}_serum",
                    xid="time",
                    yid="median",
                    yid_sd="median_sd",
                    count="count",
                ),
                observable=FitData(self, task="task_LVN20M_PD", xid="time", yid=sid),
                metadata=PKPDMappingMetaData(
                    tissue=Tissue.SERUM,
                    route=Route.PO,
                    application_form=ApplicationForm.CAPSULE,
                    dosing=Dosing.MULTIPLE,
                    health=Health.CANCER,
                    fasting=Fasting.NR,
                    coadministration=Coadministration.PEMBROLIZUMAB,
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
        """Get the figure of the serum biomarkers of Figure S3."""
        fig = Figure(
            experiment=self,
            sid="FigS3",
            name=f"{self.__class__.__name__}",
            num_cols=2,
            num_rows=2,
            height=self.panel_height * 2,
            width=self.panel_width * 2,
        )
        plots = fig.create_plots(
            xaxis=Axis(self.axis_text(self.label_time, "day")), legend=True
        )
        for plot, (sid, marker) in zip(plots, self.infos_pd.items(), strict=True):
            plot.set_yaxis(self.axis_text(self.labels[sid], self.unit_biomarker))
            plot.add_data(
                task="task_LVN20M_PD",
                xid="time",
                yid=sid,
                label="sim: 20 mg daily",
                color="tab:green",
            )
            plot.add_data(
                dataset=f"{marker}_serum",
                xid="time",
                yid="median",
                count="count",
                label="exp: median",
                color="tab:green",
            )
        return self.figures_by_sid(fig)

    def _figure_pk(self) -> dict[str, Figure]:
        fig = Figure(
            experiment=self, sid="FigS2", name=f"{self.__class__.__name__}", num_rows=2
        )
        plots = fig.create_plots(
            xaxis=Axis(self.axis_text(self.label_time, self.unit_time)), legend=True
        )
        plots[1].set_xaxis(
            self.axis_text(self.label_time, self.unit_time), min=334, max=362
        )
        for group in self.groups:
            if group.endswith("D1"):
                kp = 0
            elif group.endswith("D15"):
                kp = 1

            plots[kp].set_yaxis(self.axis_text(self.label_lvn_plasma, self.unit_lvn))
            for sid, name in self.infos_pk.items():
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
    MODEL.run_experiments(Kitano2022, output_dir=Kitano2022.__name__)
