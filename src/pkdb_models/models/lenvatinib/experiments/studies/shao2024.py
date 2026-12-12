"""Simulation experiment of the study Shao2024."""

from typing import ClassVar, override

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
from pkpdsim.sex import Sex
from sbmlsim import Q
from sbmlsim.data import DataSet
from sbmlsim.fit import FitData, FitMapping
from sbmlsim.plot import Axis, Figure
from sbmlsim.simulation import Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)


class Shao2024(LenvatinibSimulationExperiment):
    """Simulation experiment of Shao2024.

    Bioequivalence of a generic lenvatinib mesylate capsule (TEST) and Lenvima
    (REF, capsule) in healthy Chinese subjects: single 4 mg dose, randomized
    two-period crossover (sequences T-R and R-T, 14-day washout) in two
    separate cohorts, fasted (n=23 completed, 10 h fast, no food 4 h after the
    dose) and fed (n=27, high-fat meal starting 30 min before the dose).
    Sampling up to 120 h fasted and 96 h fed (Figure 1 draws both to 96 h).
    TEST and REF are the same subjects of a cohort: the demographics of the
    curated groups are those of the sequence groups T-R and R-T (Table S2 of
    the supplement), so every simulation of a cohort uses the mean of its two
    sequence groups, weighted equally (Table S2 prints the size of the whole
    trial for each group). Table 1: fasted REF Cmax 59.8 ng/ml, AUCinf 757
    ng*h/ml (CL/F 5.3 l/h), tmax 2.5 h; fed REF Cmax 54.2 ng/ml, AUCinf 727
    ng*h/ml, tmax 5.4 h (food delays the absorption and does not change its
    extent).

    The cohorts are mostly women and run on the female build of the model
    (`sex`): every sequence group of Table S2 is about 40 % men (9 and 10 of
    23 fasted, 10 and 11 of 27 fed), and the study gives 21 men and 29 women
    of the 50 who completed.
    """

    #: the cohorts are mostly women: the female build of the model
    sex: ClassVar[Sex] = Sex.FEMALE

    colors: ClassVar[dict[str, str]] = {
        "fasted_TEST": "black",
        "fasted_REF": "tab:blue",
        "fed_TEST": "black",
        "fed_REF": "tab:purple",
    }
    groups: ClassVar[list[str]] = list(colors.keys())

    #: the cohort of a group
    cohorts: ClassVar[dict[str, str]] = {
        "fasted_TEST": "fasted",
        "fasted_REF": "fasted",
        "fed_TEST": "fed",
        "fed_REF": "fed",
    }
    #: the means of the two sequence groups of a cohort (Table S2)
    bodyweight: ClassVar[dict[str, float]] = {  # [kg]
        "fasted": 66.2,  # 64.3 and 68.1
        "fed": 63.6,  # 65.1 and 62.0
    }
    height: ClassVar[dict[str, float]] = {  # [cm]
        "fasted": 171,  # 171 and 171
        "fed": 169,  # 170 and 168
    }

    legend: ClassVar[dict[str, str]] = {
        "fasted_TEST": "4 mg test, fasted",
        "fasted_REF": "4 mg reference, fasted",
        "fed_TEST": "4 mg test, fed",
        "fed_REF": "4 mg reference, fed",
    }

    markers: ClassVar[dict[str, str]] = {
        "fasted_TEST": "^",
        "fasted_REF": "o",
        "fed_TEST": "^",
        "fed_REF": "o",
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
                if label.startswith("lenvatinib_"):
                    dset.unit_conversion("mean", 1 / self.Mr["lvn"])
                dsets[label] = dset

        return dsets

    @override
    def simulations(self) -> dict[str, Simulation]:
        # TEST and REF are bioequivalent capsules taken by the same subjects:
        # one simulation per cohort
        simulations: dict[str, Simulation] = {}
        for cohort in ("fasted", "fed"):
            simulations[cohort] = Simulation(
                time_unit="hr",
                end=97,
                preinit_changes={
                    **self.default_changes(),
                    "PODOSE_lvn": Q(4, "mg"),
                    "BW": Q(self.bodyweight[cohort], "kg"),
                    "HEIGHT": Q(self.height[cohort], "cm"),
                    "FED": Q(self.fasting_map[cohort], "dimensionless"),
                },
            )
        return simulations

    @override
    def fit_mappings(self) -> dict[str, FitMapping]:
        mappings: dict[str, FitMapping] = {}
        infos = {
            **self.infos_pk,
        }
        for group in self.groups:
            for sid, name in infos.items():
                mappings[f"fm_{name}_{group}"] = FitMapping(
                    self,
                    reference=FitData(
                        self,
                        dataset=f"{name}_{group}",
                        xid="time",
                        yid="mean",
                        yid_sd="mean_sd",
                        count="count",
                    ),
                    observable=FitData(
                        self,
                        task=f"task_{self.cohorts[group]}",
                        xid="time",
                        yid=sid,
                    ),
                    metadata=PKPDMappingMetaData(
                        tissue=Tissue.PLASMA,
                        route=Route.PO,
                        application_form=ApplicationForm.CAPSULE,
                        dosing=Dosing.SINGLE,
                        health=Health.HEALTHY,
                        fasting=Fasting.FASTED
                        if self.cohorts[group] == "fasted"
                        else Fasting.FED,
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
        # rows: fasted and fed cohort; columns: linear scale up to 24 h (the
        # insets of Fig1 A and C) and log scale (Fig1 B and D)
        fig = Figure(
            experiment=self,
            sid="Fig1",
            name=f"{self.__class__.__name__}",
            num_cols=2,
            num_rows=2,
            # one legend per row, right of the panels which share the curves
            settings={"legend_scope": "row"},
        )
        plots = fig.create_plots(
            xaxis=Axis(self.axis_text(self.label_time, self.unit_time)),
            legend=True,
        )
        sid = "Carm_lvn"
        name = self.infos_pk[sid]
        for kp, plot in enumerate(plots):
            if kp % 2 == 0:
                plot.set_xaxis(
                    self.axis_text(self.label_time, self.unit_time), min=-1, max=25
                )
                plot.set_yaxis(self.axis_text(self.labels[sid], self.units[sid]))
            else:
                plot.set_yaxis(
                    self.axis_text(self.labels[sid], self.units[sid]),
                    scale="log",
                    min=0.2,
                )
            plot.title = "fasted" if kp < 2 else "fed"

        for row, cohort in enumerate(("fasted", "fed")):
            for plot in plots[2 * row : 2 * row + 2]:
                # simulation
                plot.add_data(
                    task=f"task_{cohort}",
                    xid="time",
                    yid=sid,
                    label=f"4 mg, {cohort}",
                    color=self.colors[f"{cohort}_REF"],
                )

        for group in self.groups:
            row = 0 if self.cohorts[group] == "fasted" else 1
            for plot in plots[2 * row : 2 * row + 2]:
                # data
                plot.add_data(
                    dataset=f"{name}_{group}",
                    xid="time",
                    yid="mean",
                    yid_sd="mean_sd",
                    count="count",
                    label=self.legend[group],
                    color=self.colors[group],
                    marker=self.markers[group],
                )

        return self.figures_by_sid(fig)


if __name__ == "__main__":
    MODEL.run_experiments(Shao2024, output_dir=Shao2024.__name__)
