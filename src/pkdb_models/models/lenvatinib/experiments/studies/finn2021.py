"""Simulation experiment of the study Finn2021."""

from typing import ClassVar, override

from pkpdsim.metadata import (
    ApplicationForm,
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

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)


class Finn2021(LenvatinibSimulationExperiment):
    """Simulation experiment of Finn2021.

    The serum biomarkers of the REFLECT trial (phase III, lenvatinib against
    sorafenib in unresectable hepatocellular carcinoma): lenvatinib 8 mg daily
    for the patients below 60 kg and 12 mg daily for the patients of 60 kg and
    more, in cycles of 28 days until the disease progresses. Tables S3 and S4
    report the percentage change from baseline of VEGF, ANG2, FGF19 and FGF23
    in serum at C1D15, C2D1, C3D1 and C4D1, i.e. on the days 15, 29, 57 and 85
    of the treatment, as the median with its quartiles of the serum analysis
    set (279 patients of the lenvatinib arm with at least one measurement).

    The patients are of Child-Pugh class A (475 of 478 of the lenvatinib arm),
    which the model simulates as a mild cirrhosis, and are mostly men (230 of
    279 of the serum analysis set), so the experiment runs on the male build.
    The study prints the body weight only as the split of the dose rule (153
    patients below 60 kg and 325 of 60 kg and more of the arm, 86 and 193 of
    the serum analysis set, Table S2), so the 8 mg arm is simulated
    at 60 kg, the upper bound of its group, and the 12 mg arm at the reference
    body weight of the build.

    The readouts are the relative changes of the PD component of the model
    (`PD__<marker>_relchange`, `models/model_pd.py`): one potency for all
    receptors, the IC50 of VEGFR2 in the kinase assay (Matsui2008), the
    maximum effects and the rate constants of FGF19 and
    FGF23 are fitted to the medians of the serum analysis set (fit PD, the
    training data of `fit_mappings`). The data are the medians of the change from
    baseline of the lenvatinib arm with their quartiles (`with_quartiles`),
    fitted as the ratio to the baseline (`with_ratios`, `PD__<marker>_ratio`),
    which the log-normal error model of the fit takes,
    of the serum analysis set (Table S3, `<marker>_LVN_serum`) and of its
    patients with and without an objective response (Table S4,
    `<marker>_LVN_CRPR`, `<marker>_LVN_other`, and the patients of the
    sorafenib arm, `<marker>_SOF_CRPR`, `<marker>_SOF_other`, which Figure 3
    draws as box plots on day 84); the arm pools the doses of 8
    and 12 mg, so the data are drawn with both simulations. The medians of
    the serum analysis set are the training data of the fit of the PD: each
    is mapped on both arms, weighted by the share of the patients of the arm
    (`shares`, 86 and 193 of the 279 patients of the serum analysis set), with the spread of the quartiles
    (`median_sd`). The patients by response are not mapped, the model has no
    response.
    """

    cancer = True

    colors: ClassVar[dict[str, str]] = {
        "LVN8": "tab:blue",
        "LVN12": "tab:red",
    }
    groups: ClassVar[list[str]] = list(colors.keys())

    doses: ClassVar[dict[str, float]] = {
        "LVN8": 8,  # [mg], the patients below 60 kg
        "LVN12": 12,  # [mg], the patients of 60 kg and more
    }
    #: the body weight of the arms: the upper bound of the group below 60 kg
    #: and the reference body weight of the build for the group of 60 kg and
    #: more, the study prints no mean or median weight
    bodyweights: ClassVar[dict[str, float]] = {
        "LVN8": 60,  # [kg]
        "LVN12": 75,  # [kg]
    }
    #: the share of the patients of the serum analysis set of the dose rule,
    #: 86 below 60 kg and 193 of 60 kg and more of 279 patients (Table S2)
    shares: ClassVar[dict[str, float]] = {
        "LVN8": 86 / 279,
        "LVN12": 193 / 279,
    }
    legend: ClassVar[dict[str, str]] = {
        "LVN8": "8 mg/day (< 60 kg)",
        "LVN12": "12 mg/day (>= 60 kg)",
    }

    #: the days of the biomarker measurements: the cycles are 28 days, so C1D15
    #: is day 15 and C2D1, C3D1 and C4D1 are the days 29, 57 and 85
    timepoints: ClassVar[dict[str, int]] = {
        "C1D15": 15,
        "C2D1": 29,
        "C3D1": 57,
        "C4D1": 85,
    }

    #: the days of the treatment which the simulation covers, the last
    #: measurement of the tables (C4D1)
    days = 85

    #: the populations of the data by their table: the serum analysis set of
    #: the lenvatinib arm and the patients of the lenvatinib and the sorafenib
    #: arm with (CR/PR) and without an objective response by mRECIST; the
    #: patients by response at C4D1 (day 84) are the box plots of Figure 3,
    #: the medians and quartiles of Table S4, which the model draws again
    populations: ClassVar[dict[str, str]] = {
        "LVN_serum": "TabS3",
        "LVN_CRPR": "TabS4",
        "LVN_other": "TabS4",
        "SOF_CRPR": "TabS4",
        "SOF_other": "TabS4",
    }
    #: the labels of the populations
    population_labels: ClassVar[dict[str, str]] = {
        "LVN_serum": "lenvatinib arm",
        "LVN_CRPR": "objective response",
        "LVN_other": "no objective response",
        "SOF_CRPR": "sorafenib, objective response",
        "SOF_other": "sorafenib, no objective response",
    }
    #: the day of the box plots of Figure 3, C4D1 (day 84 of the tables)
    day_boxes = 84

    #: the relative changes of the serum biomarkers of the PD component
    infos_pd: ClassVar[dict[str, str]] = {
        f"PD__{marker}_relchange": marker
        for marker in LenvatinibSimulationExperiment.BIOMARKERS
    }

    @override
    def datasets(self) -> dict[str, DataSet]:
        datasets: dict[str, DataSet] = {}
        for source in sorted(set(self.populations.values())):
            df = self.with_quartiles(self.load_dataframe(source))
            for group in self.populations:
                df_group = df[df["group"] == group]
                if df_group.empty:
                    continue
                for marker, df_marker in df_group.groupby("substance"):
                    datasets[self.to_sid(f"{marker}_{group}")] = DataSet.from_df(
                        self.with_ratios(df_marker),
                        self.ureg,
                        udict={
                            "q1": "percent",
                            "q3": "percent",
                            "median_ratio": "dimensionless",
                            "median_ratio_sd": "dimensionless",
                        },
                    )
        return datasets

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations: dict[str, Simulation] = {}
        # one dose every 24 hr over the days of the simulation
        dose_times = [24 * day for day in range(self.days)]
        for group in self.groups:
            dose = Q(self.doses[group], "mg")
            simulations[self.to_sid(group)] = Simulation(
                time_unit="hr",
                end=24 * self.days,
                preinit_changes={
                    **self.default_changes(),
                    "BW": Q(self.bodyweights[group], "kg"),
                    # Child-Pugh class A
                    "CP_severity": Q(
                        self.cirrhosis_map["Mild cirrhosis"], "dimensionless"
                    ),
                },
                changes=[
                    Change(dose_times[:1], {"PODOSE_lvn": dose}),
                    self.add_doses(dose_times[1:], {"PODOSE_lvn": dose}),
                ],
            )
        return simulations

    @override
    def fit_mappings(self) -> dict[str, FitMapping]:
        mappings: dict[str, FitMapping] = {}
        for marker in self.infos_pd.values():
            for group in self.groups:
                mappings[self.to_sid(f"fm_{marker}_LVN_serum_{group}")] = FitMapping(
                    self,
                    reference=FitData(
                        self,
                        dataset=self.to_sid(f"{marker}_LVN_serum"),
                        xid="time",
                        yid="median_ratio",
                        yid_sd="median_ratio_sd",
                        count="count",
                    ),
                    observable=FitData(
                        self,
                        task=self.to_sid(f"task_{group}"),
                        xid="time",
                        yid=f"PD__{marker}_ratio",
                    ),
                    weight=self.shares[group],
                    metadata=PKPDMappingMetaData(
                        tissue=Tissue.SERUM,
                        route=Route.PO,
                        application_form=ApplicationForm.CAPSULE,
                        dosing=Dosing.MULTIPLE,
                        health=Health.HCC,
                        fasting=Fasting.NR,
                        genotype=Genotype.NR,
                        data=PKPDData.PD,
                        data_type=DataType.MEDIAN,
                    ),
                )
        return mappings

    @override
    def figures(self) -> dict[str, Figure]:
        return {
            **self._figure_pd(),
        }

    def _figure_pd(self) -> dict[str, Figure]:
        """Get the figure of the four serum biomarkers over the treatment."""
        fig = Figure(
            experiment=self,
            sid="FigPD",
            name=f"{self.__class__.__name__}",
            num_cols=2,
            num_rows=2,
            height=self.panel_height * 2,
            width=self.panel_width * 2,
        )
        plots = fig.create_plots(
            xaxis=Axis(self.axis_text(self.label_time, "day")), legend=True
        )
        for plot, sid in zip(plots, self.infos_pd, strict=True):
            # the label of the axis names the biomarker, the figure has the
            # one title of the renderer
            plot.set_yaxis(self.axis_text(self.labels[sid], self.unit_relchange))
            marker = self.infos_pd[sid]
            plot.add_data(
                dataset=self.to_sid(f"{marker}_LVN_serum"),
                xid="time",
                yid="median",
                count="count",
                label=f"{self.population_labels['LVN_serum']} (median)",
                color="black",
            )
            for group in self.groups:
                plot.add_data(
                    task=self.to_sid(f"task_{group}"),
                    xid="time",
                    yid=sid,
                    label=self.legend[group],
                    color=self.colors[group],
                )
        return self.figures_by_sid(fig)


if __name__ == "__main__":
    MODEL.run_experiments(Finn2021, output_dir=Finn2021.__name__)
