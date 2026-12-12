"""Simulation experiment DoseDependencyExperiment."""

from typing import ClassVar, override

from sbmlsim import Q
from sbmlsim.plot import Axis, Figure
from sbmlsim.simulation import Change, Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)


class DoseDependencyExperiment(LenvatinibSimulationExperiment):
    """Dose dependency of the intravenous and the oral, single and multiple dosing."""

    doses: ClassVar[list[int]] = [0, 5, 10, 25, 50]  # [mg]
    colors: ClassVar[list[str]] = [
        "black",
        "tab:orange",
        "tab:blue",
        "tab:red",
        "tab:green",
    ]
    routes: ClassVar[list[str]] = ["IV", "PO"]
    dosing: ClassVar[list[str]] = ["single", "multiple"]

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations: dict[str, Simulation] = {}

        for route in self.routes:
            for dose in self.doses:
                for dosing in self.dosing:
                    # single dosing
                    if dosing == "single":
                        simulations[f"lvn_{route}_{dose}_{dosing}"] = Simulation(
                            time_unit="hr",
                            end=48,
                            preinit_changes={
                                **self.default_changes(),
                                f"{route}DOSE_lvn": Q(dose, "mg"),
                            },
                        )
                    elif dosing == "multiple":
                        # 7 doses, every 24 hours
                        dose_times = [24 * k for k in range(7)]
                        simulations[f"lvn_{route}_{dose}_{dosing}"] = Simulation(
                            time_unit="hr",
                            end=168,
                            preinit_changes=self.default_changes(),
                            changes=[
                                Change(
                                    dose_times[:1], {f"{route}DOSE_lvn": Q(dose, "mg")}
                                ),
                                self.add_doses(
                                    dose_times[1:], {f"{route}DOSE_lvn": Q(dose, "mg")}
                                ),
                                Change(
                                    dose_times[1:],
                                    {
                                        # reset urinary amounts
                                        "Aurine_lvn": Q(0, "mmole"),
                                        "Aurine_lvn_m2": Q(0, "mmole"),
                                        "Aurine_lvn_mx": Q(0, "mmole"),
                                        # reset feces amounts
                                        "Afeces_lvn": Q(0, "mmole"),
                                        "Afeces_lvn_m2": Q(0, "mmole"),
                                        "Afeces_lvn_mx": Q(0, "mmole"),
                                    },
                                ),
                            ],
                        )

        return simulations

    @override
    def figures(self) -> dict[str, Figure]:
        return {
            **self._figure_pk(),
        }

    def _figure_pk(self) -> dict[str, Figure]:
        figures: dict[str, Figure] = {}

        for route in self.routes:
            for dosing in self.dosing:
                fig = Figure(
                    experiment=self,
                    sid=f"Fig_dose_dependency_pk_{route}_{dosing}",
                    num_rows=3,
                    num_cols=4,
                    name=f"Dose dependency lenvatinib ({route}, {dosing})",
                    settings={"legend_scope": "row"},
                )

                plots = fig.create_plots(
                    xaxis=Axis(
                        self.axis_text("time", "hr" if dosing == "single" else "day")
                    ),
                    legend=True,
                )
                infos = [
                    # plasma
                    ("Carm_lvn", 0),
                    ("Carm_lvn_m2", 1),
                    ("Carm_lvn_mx", 2),
                    ("Carm_lvntot", 3),
                    # urine
                    ("Aurine_lvn", 4),
                    ("Aurine_lvn_m2", 5),
                    ("Aurine_lvn_mx", 6),
                    ("Aurine_lvntot", 7),
                    # feces
                    ("Afeces_lvn", 8),
                    ("Afeces_lvn_m2", 9),
                    ("Afeces_lvn_mx", 10),
                    ("Afeces_lvntot", 11),
                ]
                for sid, ksid in infos:
                    if sid:
                        plots[ksid].set_yaxis(
                            self.axis_text(self.labels[sid], self.units[sid])
                        )

                for sid, ksid in infos:
                    if sid:
                        for kval, dose in enumerate(self.doses):
                            plots[ksid].add_data(
                                task=f"task_lvn_{route}_{dose}_{dosing}",
                                xid="time",
                                yid=sid,
                                label=f"{dose} mg",
                                color=self.colors[kval],
                            )

                figures |= self.figures_by_sid(fig)
        return figures


if __name__ == "__main__":
    MODEL.run_experiments(
        DoseDependencyExperiment, output_dir=DoseDependencyExperiment.__name__
    )
