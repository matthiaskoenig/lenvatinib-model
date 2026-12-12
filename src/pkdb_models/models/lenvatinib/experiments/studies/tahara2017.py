"""Simulation experiment of the study Tahara2017."""

from typing import ClassVar, override

import pandas as pd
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
from sbmlsim.data import DataSet
from sbmlsim.fit import FitData, FitMapping
from sbmlsim.plot import Axis, Figure
from sbmlsim.simulation import Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments import tumor_charts
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
    sd_from_se,
)


class Tahara2017(LenvatinibSimulationExperiment):
    """Simulation experiment of Tahara2017.

    The serum biomarkers of the SELECT trial (phase III, lenvatinib against
    placebo in radioiodine-refractory differentiated thyroid cancer, Tahara2017
    Figure 3): lenvatinib 24 mg or placebo once daily in continuous cycles of
    28 days until the disease progresses. The figure draws the mean percentage
    change from baseline with its 95 % confidence interval of the blood
    biomarker population (387 of the 392 patients) at C1D15 and at day 1 of
    the cycles 2 to 9, i.e. on the days 14, 28, ..., 224 after the first dose
    (`timepoints`); the point after the end of the treatment has no time and
    is not simulated. The paper prints no number of patients per visit and no
    body weight, so the simulations run at the reference individual of the
    build; the blood biomarker population is mixed (189 women of 387), so the
    experiment runs on the male build. The dose reductions of the trial are
    not simulated (TODO.md).

    The data are the mean changes from baseline of thyroglobulin (Figure 3A,
    lenvatinib and placebo; 3B, the lenvatinib arm by its objective response,
    complete or partial response against the others), of VEGF (3C) and of
    FGF23 (3D, lenvatinib and placebo). The confidence intervals are read
    from the comments of the rows (`with_ci`). The paper prints no number of
    patients per visit: the SD of the patients, the error bar of the figures,
    is the standard error of the interval times the root of the patients of
    the group at randomisation (`data_counts`), an upper bound, as fewer
    patients come to the later visits. The fits take the ratios of the means
    to the baseline (`with_ratios`, `PD__<x>_ratio`) without the SD, so their
    noise is the estimated one of the error model.

    Thyroglobulin of both arms is fitted with the tumour (fit TUMOR); the
    thyroglobulin by the objective response (Figure 3B) has no typical patient
    and is drawn against the scan of the drug sensitivity of the tumour in
    figure 7 of the manuscript. VEGF
    and FGF23 validate the biomarkers of the PD component, fitted to the
    hepatocellular carcinoma of Finn2021, in a second population.
    """

    cancer = True

    #: the arms of the trial and their daily dose [mg]
    doses: ClassVar[dict[str, float]] = {
        "LEN24": 24,
        "PBO": 0,
    }
    groups: ClassVar[list[str]] = list(doses)
    colors: ClassVar[dict[str, str]] = {
        "LEN24": "black",
        "PBO": "tab:gray",
    }
    legend: ClassVar[dict[str, str]] = {
        "LEN24": "lenvatinib 24 mg/day",
        "PBO": "placebo",
    }
    #: the patients of the arms (the blood biomarker population are 387 of
    #: the 392), the weights of the fit mappings
    counts: ClassVar[dict[str, int]] = {
        "LEN24": 261,
        "PBO": 131,
    }
    #: the groups of the lenvatinib arm by the objective response (Figure 3B)
    response_groups: ClassVar[dict[str, str]] = {
        "LEN_CRPR": "CRPR",
        "LEN_other": "other",
    }
    response_labels: ClassVar[dict[str, str]] = {
        "CRPR": "complete or partial response",
        "other": "no objective response",
    }
    response_styles: ClassVar[dict[str, tuple[str, str]]] = {
        "CRPR": (tumor_charts.RESPONSE_DARK, "square"),
        "other": (tumor_charts.PROGRESSION, "square"),
    }
    #: the groups of the data of the arms (the blood biomarker population)
    data_groups: ClassVar[dict[str, str]] = {
        "LEN24": "LEN_blood",
        "PBO": "PBO_blood",
    }
    #: the patients of the groups of the data at randomisation, the numbers of
    #: the SDs of the figures: the arms (261 and 131 of the 392 patients) and
    #: the lenvatinib arm by its objective response (64.8 %, 169 of the 261
    #: patients with a complete or partial response in SELECT)
    data_counts: ClassVar[dict[str, int]] = {
        "LEN_blood": 261,
        "PBO_blood": 131,
        "LEN_CRPR": 169,
        "LEN_other": 92,
    }
    #: the units of the columns which `with_ci` and `with_ratios` add
    column_units: ClassVar[dict[str, str]] = {
        "ci_lower": "percent",
        "ci_upper": "percent",
        "mean_ratio": "dimensionless",
        "mean_ratio_sd": "dimensionless",
        "mean_ratio_se": "dimensionless",
    }
    #: the days of the visits: C1D15 and day 1 of the cycles 2 to 9 of 28 days
    timepoints: ClassVar[dict[str, int]] = {
        "C1D15": 14,
        **{f"C{cycle}D1": 28 * (cycle - 1) for cycle in range(2, 10)},
    }
    #: the days of the treatment which the simulation covers, the last visit
    days = 224
    #: the figures of the biomarkers and their readouts of the PD component
    sources: ClassVar[dict[str, str]] = {
        "Tg": "Fig3A",
        "VEGF": "Fig3C",
        "FGF23": "Fig3D",
    }
    #: the readouts by biomarker: the ratio to the baseline (fit) and the
    #: change in percent (figures)
    ratios: ClassVar[dict[str, str]] = {
        "Tg": "PD__Tg_ratio",
        "VEGF": "PD__VEGF_ratio",
        "FGF23": "PD__FGF23_ratio",
    }
    relchanges: ClassVar[dict[str, str]] = {
        "Tg": "PD__Tg_relchange",
        "VEGF": "PD__VEGF_relchange",
        "FGF23": "PD__FGF23_relchange",
    }

    def _table(self, source: str) -> pd.DataFrame:
        """Get the data of a figure with the limits of the intervals and the SDs.

        The point after the end of the treatment has no time and is left out.
        """
        df = self.with_ci(self.load_dataframe(source))
        df = df[df["time"].notna()]
        count = df["group"].map(self.data_counts)
        df = df.assign(count=count, sd=sd_from_se(df["se"], count))
        return self.with_ratios(df)

    @override
    def datasets(self) -> dict[str, DataSet]:
        datasets: dict[str, DataSet] = {}
        for marker, source in self.sources.items():
            df = self._table(source)
            for arm, group in self.data_groups.items():
                df_group = df[df["group"] == group]
                if df_group.empty:
                    continue
                datasets[self.to_sid(f"{marker}_{arm}")] = DataSet.from_df(
                    df_group, self.ureg, udict=self.column_units
                )
        # Tg of the lenvatinib arm by the objective response (Figure 3B):
        # no typical patient, drawn against the scan of the drug sensitivity
        df = self._table("Fig3B")
        for group, key in self.response_groups.items():
            datasets[self.to_sid(f"Tg_{key}")] = DataSet.from_df(
                df[df["group"] == group], self.ureg, udict=self.column_units
            )
        return datasets

    @override
    def simulations(self) -> dict[str, Simulation]:
        return {
            self.to_sid(arm): self.daily_simulation(dose, self.days)
            for arm, dose in self.doses.items()
        }

    @staticmethod
    def metadata(arm: str) -> PKPDMappingMetaData:
        """Get the metadata of the mappings of an arm."""
        return PKPDMappingMetaData(
            tissue=Tissue.SERUM,
            route=Route.PO,
            application_form=ApplicationForm.CAPSULE,
            dosing=Dosing.MULTIPLE,
            health=Health.DTC,
            fasting=Fasting.NR,
            genotype=Genotype.NR,
            coadministration=Coadministration.NONE,
            data=PKPDData.PD,
            data_type=DataType.MEAN,
        )

    @override
    def fit_mappings(self) -> dict[str, FitMapping]:
        mappings: dict[str, FitMapping] = {}
        for marker, yid in self.ratios.items():
            for arm in self.groups:
                mappings[self.to_sid(f"fm_{marker}_{arm}")] = FitMapping(
                    self,
                    reference=FitData(
                        self,
                        dataset=self.to_sid(f"{marker}_{arm}"),
                        xid="time",
                        yid="mean_ratio",
                    ),
                    observable=FitData(
                        self, task=self.to_sid(f"task_{arm}"), xid="time", yid=yid
                    ),
                    metadata=self.metadata(arm),
                    # the visits print no number of patients: the arm
                    weight=self.counts[arm],
                )
        return mappings

    @override
    def figures(self) -> dict[str, Figure]:
        fig = Figure(
            experiment=self,
            sid="FigPD",
            name=self.__class__.__name__,
            num_cols=len(self.sources),
            num_rows=1,
            height=self.panel_height,
            width=self.panel_width * len(self.sources),
        )
        plots = fig.create_plots(
            xaxis=Axis(self.axis_text(self.label_time, "day")), legend=True
        )
        for plot, (marker, sid) in zip(plots, self.relchanges.items(), strict=True):
            plot.set_yaxis(self.axis_text(self.labels[sid], self.unit_relchange))
            for arm in self.groups:
                plot.add_data(
                    dataset=self.to_sid(f"{marker}_{arm}"),
                    xid="time",
                    yid="mean",
                    yid_sd="mean_sd",
                    label=f"{self.legend[arm]} (mean, SD)",
                    color=self.colors[arm],
                )
                plot.add_data(
                    task=self.to_sid(f"task_{arm}"),
                    xid="time",
                    yid=sid,
                    label=self.legend[arm],
                    color=self.colors[arm],
                )
        return self.figures_by_sid(fig)


if __name__ == "__main__":
    MODEL.run_experiments(Tahara2017, output_dir=Tahara2017.__name__)
