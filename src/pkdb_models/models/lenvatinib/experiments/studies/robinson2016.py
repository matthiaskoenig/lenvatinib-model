"""Simulation experiment of the study Robinson2016."""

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
from sbmlsim.data import DataSet
from sbmlsim.fit import FitData, FitMapping
from sbmlsim.plot import Axis, Figure
from sbmlsim.simulation import Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments import tumor_charts
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)


class Robinson2016(LenvatinibSimulationExperiment):
    """Simulation experiment of Robinson2016.

    The tumour response of the lenvatinib arm of the SELECT trial (phase III,
    lenvatinib 24 mg once daily in radioiodine-refractory differentiated
    thyroid cancer, Robinson2016): the median percentage change from baseline
    of the sum of the target lesion diameters (SLD, Figure 2A, with its
    quartiles, weeks 0 to 88) and of serum thyroglobulin (Figure 2C, weeks 0
    to 96). The simulation is the typical patient of the arm at the reference
    individual of the male build (the arm is mixed, 48 % women), without the
    dose reductions of the trial (TODO.md). Figure 1, the maximal change of the
    SLD of the responders and the nonresponders, has no typical patient and
    is drawn against a scan of the tumour kill in figure 7 of the manuscript.

    The fits take the
    ratios of the medians to the baseline (`with_ratios`, `PD__SLD_ratio`,
    `PD__Tg_ratio`) without a known SD.
    """

    cancer = True

    #: the daily dose of the arm [mg]
    dose = 24.0
    #: the patients of the lenvatinib arm, the weight of the fit mappings
    count = 261
    #: the weeks of the treatment which the simulation covers
    weeks = 96
    #: the medians of the maximal change of the SLD of Figure 1 [%]: complete
    #: or partial response of at least 24 weeks, of less, no response
    maximal_change_medians: ClassVar[dict[str, float]] = {
        "R24": -52.9,
        "Rlt24": -48.6,
        "nonR": -19.6,
    }
    response_labels: ClassVar[dict[str, str]] = {
        "R24": "response >= 24 weeks",
        "Rlt24": "response < 24 weeks",
        "nonR": "no response",
    }
    response_colors: ClassVar[dict[str, str]] = {
        "R24": tumor_charts.RESPONSE_DARK,
        "Rlt24": tumor_charts.RESPONSE_LIGHT,
        "nonR": tumor_charts.PROGRESSION,
    }
    #: the figures and their readouts: the ratio (fit), the change (figures)
    sources: ClassVar[dict[str, tuple[str, str, str]]] = {
        "SLD": ("Fig2A", "PD__SLD_ratio", "PD__SLD_relchange"),
        "Tg": ("Fig2C", "PD__Tg_ratio", "PD__Tg_relchange"),
    }

    #: the SDs of the patients of the figures: of the quartiles of the SLD
    #: (`with_quartiles`) and of the standard errors of Tg with the 261
    #: patients
    sd_columns: ClassVar[dict[str, str]] = {"SLD": "median_sd", "Tg": "mean_sd"}

    @override
    def datasets(self) -> dict[str, DataSet]:
        datasets: dict[str, DataSet] = {}
        for marker, (source, _, _) in self.sources.items():
            df = self.with_ratios(self.with_quartiles(self.load_dataframe(source)))
            datasets[self.to_sid(f"{marker}_LEN24")] = DataSet.from_df(
                df,
                self.ureg,
                udict={"median_ratio": "dimensionless"},
            )
        return datasets

    @override
    def simulations(self) -> dict[str, Simulation]:
        return {"LEN24": self.daily_simulation(self.dose, 7 * self.weeks)}

    @staticmethod
    def metadata(marker: str) -> PKPDMappingMetaData:
        """Get the metadata of the mapping of a readout."""
        return PKPDMappingMetaData(
            tissue=Tissue.SERUM if marker == "Tg" else Tissue.NONE,
            route=Route.PO,
            application_form=ApplicationForm.CAPSULE,
            dosing=Dosing.MULTIPLE,
            health=Health.DTC,
            fasting=Fasting.NR,
            genotype=Genotype.NR,
            coadministration=Coadministration.NONE,
            data=PKPDData.PD,
            data_type=DataType.MEDIAN,
        )

    @override
    def fit_mappings(self) -> dict[str, FitMapping]:
        return {
            self.to_sid(f"fm_{marker}_LEN24"): FitMapping(
                self,
                reference=FitData(
                    self,
                    dataset=self.to_sid(f"{marker}_LEN24"),
                    xid="time",
                    yid="median_ratio",
                ),
                observable=FitData(self, task="task_LEN24", xid="time", yid=ratio),
                metadata=self.metadata(marker),
                weight=self.count,
            )
            for marker, (_, ratio, _) in self.sources.items()
        }

    @override
    def figures(self) -> dict[str, Figure]:
        fig = Figure(
            experiment=self,
            sid="FigTumor",
            name=self.__class__.__name__,
            num_cols=len(self.sources),
            num_rows=1,
            height=self.panel_height,
            width=self.panel_width * len(self.sources),
        )
        plots = fig.create_plots(
            xaxis=Axis(self.axis_text(self.label_time, "week")), legend=True
        )
        for plot, (marker, (_, _, sid)) in zip(
            plots, self.sources.items(), strict=True
        ):
            plot.set_yaxis(self.axis_text(self.labels[sid], self.unit_relchange))
            plot.add_data(
                dataset=self.to_sid(f"{marker}_LEN24"),
                xid="time",
                yid="median",
                yid_sd=self.sd_columns[marker],
                label="lenvatinib 24 mg/day (median, SD)",
                color="black",
            )
            plot.add_data(
                task="task_LEN24",
                xid="time",
                yid=sid,
                label="lenvatinib 24 mg/day",
                color="black",
            )
        return self.figures_by_sid(fig)


if __name__ == "__main__":
    MODEL.run_experiments(Robinson2016, output_dir=Robinson2016.__name__)
