"""Simulation experiment of the study Dubbelman2015."""

from typing import ClassVar, NamedTuple, override

from pkpdsim.metadata import (
    ApplicationForm,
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
from sbmlsim.simulation import Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)


class InfoPK(NamedTuple):
    """A measured series, its observable, tissue and panel of the figure."""

    observable: str
    tissue: Tissue
    row: int
    col: int


class Dubbelman2015(LenvatinibSimulationExperiment):
    """Simulation experiment of Dubbelman2015.

    Mass balance study: 6 patients with advanced solid tumors (creatinine
    clearance >= 60 ml/min, mean body weight 95.7 kg, height 179.8 cm), a
    single oral dose of 24 mg 14C-lenvatinib as a solution. Lenvatinib, its
    metabolite M2 and the total radioactivity (TRA, in lenvatinib
    equivalents) in plasma (Fig. 2a), urine (Fig. 3c) and feces (Fig. 3b),
    arithmetic mean and SD. Food intake is not reported. The group is 3 men
    and 3 women of a mean body weight of 95.7 kg and runs on the male build
    of the model.

    pkdb_data reads Fig. 2 and Fig. 3 from the vector paths of the PDF and
    assigns the fecal series of lenvatinib, M1, M2 and M5 of Fig. 3b by the
    legend.
    """

    cancer = True

    dose = 24  # [mg]
    bodyweight = 95.7  # [kg]
    bodyheight = 179.8  # [cm]

    #: the mapped series by dataset; the combined recovery of urine and feces
    #: (`lenvatinib-metabolites_feces_urine`) and the TRA of panels b and c
    #: (`*_feces2`, `*_urine2`, the TRA of panel a again) are the same
    #: subjects and not mapped, M1, M3 and M5 have no observable
    infos_pk: ClassVar[dict[str, InfoPK]] = {
        "lenvatinib_plasma": InfoPK("Carm_lvn", Tissue.PLASMA, 0, 0),
        "m2_plasma": InfoPK("Carm_lvn_m2", Tissue.PLASMA, 0, 1),
        "lenvatinib-metabolites_plasma": InfoPK("Carm_lvntot", Tissue.PLASMA, 0, 2),
        "lenvatinib_urine": InfoPK("Aurine_lvn", Tissue.URINE, 1, 0),
        "m2_urine": InfoPK("Aurine_lvn_m2", Tissue.URINE, 1, 1),
        "lenvatinib-metabolites_urine": InfoPK("Aurine_lvntot", Tissue.URINE, 1, 2),
        "lenvatinib_feces": InfoPK("Afeces_lvn", Tissue.FECES, 2, 0),
        "m2_feces": InfoPK("Afeces_lvn_m2", Tissue.FECES, 2, 1),
        "lenvatinib-metabolites_feces": InfoPK("Afeces_lvntot", Tissue.FECES, 2, 2),
    }
    #: substance, color and lower limit of the plasma axis (log) of the
    #: columns of the figure
    columns: ClassVar[list[tuple[str, str, float]]] = [
        ("lenvatinib", "black", 0.2),
        ("M2", "tab:blue", 0.05),
        ("total radioactivity", "tab:red", 2.0),
    ]

    @override
    def datasets(self) -> dict[str, DataSet]:
        dsets = {}
        for fig_id in ["Fig2", "Fig3"]:
            df = self.load_dataframe(fig_id)
            for label, df_label in df.groupby("label"):
                label = str(label)
                if label.endswith("_blood"):
                    # whole blood is not an observable of the model
                    continue
                dset = DataSet.from_df(df_label, self.ureg)
                if fig_id == "Fig2":
                    # ng/ml; the TRA in ng equivalents of lenvatinib per ml
                    mr = (
                        self.Mr["lvn_m2"] if label.startswith("m2_") else self.Mr["lvn"]
                    )
                    dset.unit_conversion("mean", 1 / mr)
                else:
                    # cumulative recovery of the radioactivity in % of the
                    # (molar) dose
                    dset.unit_conversion(
                        "mean",
                        1 / Q(100, "percent") * Q(self.dose, "mg") / self.Mr["lvn"],
                    )
                dsets[self.to_sid(label)] = dset

        return dsets

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations: dict[str, Simulation] = {}
        simulations["control"] = Simulation(
            time_unit="hr",
            end=250,
            preinit_changes={
                **self.default_changes(),
                # the oral solution of 14C-lenvatinib, not the capsules
                "SOLDOSE_lvn": Q(self.dose, "mg"),
                "BW": Q(self.bodyweight, "kg"),
                "HEIGHT": Q(self.bodyheight, "cm"),
            },
        )
        return simulations

    @override
    def fit_mappings(self) -> dict[str, FitMapping]:
        mappings: dict[str, FitMapping] = {}
        for name, info in self.infos_pk.items():
            mappings[self.to_sid(f"fm_{name}")] = FitMapping(
                self,
                reference=FitData(
                    self,
                    dataset=self.to_sid(name),
                    xid="time",
                    yid="mean",
                    yid_sd="mean_sd",
                    count="count",
                ),
                observable=FitData(
                    self,
                    task="task_control",
                    xid="time",
                    yid=info.observable,
                ),
                metadata=PKPDMappingMetaData(
                    tissue=info.tissue,
                    route=Route.PO,
                    application_form=ApplicationForm.SOLUTION,
                    dosing=Dosing.SINGLE,
                    health=Health.CANCER,
                    fasting=Fasting.NR,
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
            sid="PK",
            name=f"{self.__class__.__name__} ({self.dose} mg solution)",
            num_cols=3,
            num_rows=3,
            height=self.panel_height * 3,
            width=self.panel_width * 3,
        )
        plots = fig.create_plots(
            xaxis=Axis(self.axis_text(self.label_time, self.unit_time)),
            legend=True,
        )
        for name, info in self.infos_pk.items():
            sid = info.observable
            plot = plots[info.row * 3 + info.col]
            substance, color, ymin = self.columns[info.col]
            if info.tissue == Tissue.PLASMA:
                # log scale: the terminal phase
                plot.set_xaxis(
                    self.axis_text(self.label_time, self.unit_time), min=-2, max=170
                )
                plot.set_yaxis(
                    self.axis_text(self.labels[sid], self.units[sid]),
                    scale="log",
                    min=ymin,
                )
            else:
                plot.set_xaxis(
                    self.axis_text(self.label_time, self.unit_time), min=-2, max=250
                )
                plot.set_yaxis(self.axis_text(self.labels[sid], self.units[sid]))

            plot.add_data(
                task="task_control",
                xid="time",
                yid=sid,
                label=f"sim: {substance}",
                color=color,
            )
            plot.add_data(
                dataset=self.to_sid(name),
                xid="time",
                yid="mean",
                yid_sd="mean_sd",
                count="count",
                label=f"exp: {substance}",
                color=color,
            )

        return self.figures_by_sid(fig)


if __name__ == "__main__":
    MODEL.run_experiments(Dubbelman2015, output_dir=Dubbelman2015.__name__)
