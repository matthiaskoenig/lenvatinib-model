"""Figure 3 of the manuscript: the dependency of lenvatinib on the body weight.

The organs of the model scale with the body weight, its clearance with the
liver, so a fixed dose gives a lighter patient more exposure. Body weights of
40 to 120 kg (black: the reference individual of 73 kg). A, B: Cmax and AUC of
a single dose of 24 mg over the body weight (dashed: 73 kg) with the reported
values of the studies which report the body weight of their arms (normalized to
24 mg, SD of the parameter and of the body weight). C, D: the REFLECT dosing in
HCC (Child-Pugh A, 12 mg once daily from 60 kg, 8 mg below, 85 days). C: plasma
lenvatinib on the last day. D: the AUC over the dosing interval at steady state
(circles: the simulated body weights; dotted: the dose step at 60 kg) with the
individual AUC of the population PK model of Tamai2017 (HCC of Study 202, Japan
and Korea, orange; solid tumours of four phase 1 studies, mostly Caucasian,
grey), scaled from 12 mg to the REFLECT dose of each body weight; the
population of Tamai2017 includes patients on CYP3A inhibitors and inducers.
E-H: the predictions of the patients over 52 weeks, HCC at the REFLECT dosing
and DTC at 24 mg: the biomarkers of HCC on day 85 (E), the tumour size of HCC
(F, viable SLD of mRECIST) and of DTC (G, SLD of RECIST 1.1) and its maximal
change (H).
"""

from collections.abc import Mapping
from typing import ClassVar, override

import numpy as np
from sbmlsim import Q
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot, LineType
from sbmlsim.simulation import Change, Scan, Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments.base_experiment import CANCER_SEVERITY
from pkdb_models.models.lenvatinib.experiments.manuscript.base import (
    DAYS,
    PD_WEEKS,
    TIMES_UNCERTAINTY,
    ManuscriptFigure,
    PDPoint,
)
from pkdb_models.models.lenvatinib.experiments.manuscript.reported import (
    ARMS_BY_SID,
    Value,
    group_bodyweight,
    reported_values,
)
from pkdb_models.models.lenvatinib.experiments.misc.pk_parameters import (
    COLORS,
    PKParametersExperiment,
)
from pkdb_models.models.lenvatinib.experiments.scans.scan_parameters import (
    LenvatinibParameterScan,
    ScanSpec,
)

#: the body weights of the scan and of the daily doses [kg], with the
#: reference individual of the model (73 kg) and the limit of the dosing of
#: REFLECT (60 kg)
BODYWEIGHTS: tuple[float, ...] = (40.0, 50.0, 60.0, 73.0, 90.0, 105.0, 120.0)
#: the body weight below which REFLECT doses 8 mg instead of 12 mg [kg]
LIMIT = 60.0
#: the single dose of the scan of the body weight [mg]
SCAN_DOSE = float(LenvatinibParameterScan.dose_lvn)
#: the daily doses of REFLECT [mg]
DOSE_HIGH, DOSE_LOW = 12.0, 8.0
#: the populations of Tamai2017 Figure 1: their label, color and marker
TAMAI: dict[str, tuple[str, str]] = {
    "solid_tumor": ("Tamai2017 solid tumours", "tab:gray"),
    "HCC": ("Tamai2017 HCC", "tab:orange"),
}

#: the arms of `PKParametersExperiment` whose study reports the body weight
#: of the group: the study and its groups (both sequences of the fasted
#: cohort of Shao2024, pooled)
BW_ARMS: dict[str, tuple[str, tuple[str, ...]]] = {
    "Kitano2022": ("Kitano2022", ("all",)),
    "Li2020a_CC": ("Li2020a", ("CC",)),
    "Li2020a_CT_TT": ("Li2020a", ("CT+TT",)),
    "Nakamichi2015_20": ("Nakamichi2015", ("LVN_20",)),
    "Nakamichi2015_24": ("Nakamichi2015", ("LVN_24",)),
    "Shao2024_fasted_REF": ("Shao2024", ("fasted_RT", "fasted_TR")),
    "Shumaker2015_normal": ("Shumaker2015", ("normal",)),
    "Shumaker2015a_LVN5": ("Shumaker2015a", ("all",)),
}

BW_SCAN: ScanSpec = {
    "parameters": ("BW",),
    "default": 73.0,
    "range": np.array(BODYWEIGHTS),
    "scale": "linear",
    "units": "kg",
    "label": "body weight [kg]",
    "reference": "73 kg",
    "colormap": "YlGnBu",
    "ticks": {40.0: "40", 73.0: "73", 120.0: "120"},
}


class Fig3BodyWeight(ManuscriptFigure):
    """Figure 3: the exposure and the biomarkers over the body weight."""

    figure_id = "Fig3"
    scan_map: ClassVar[dict[str, ScanSpec]] = {"bw_scan": BW_SCAN}
    #: the body weight, the scanned parameter, besides the variables
    selections = (*ManuscriptFigure.selections, "BW")

    @staticmethod
    def _dose(bodyweight: float) -> float:
        """Get the daily dose of REFLECT of a body weight [mg]."""
        return DOSE_HIGH if bodyweight >= LIMIT else DOSE_LOW

    def _daily(self, bodyweight: float) -> str:
        """Get the key of the daily doses of REFLECT of a body weight."""
        return f"daily_{bodyweight:g}kg_{self._dose(bodyweight):g}mg".replace(".", "p")

    @override
    def own_simulations(self) -> Mapping[str, Scan | Simulation]:
        """Get the daily doses of REFLECT over 85 days, 8 mg below 60 kg and 12 mg from it."""
        times = [24.0 * day for day in range(DAYS)]
        grid = None if self.uncertainty is None else TIMES_UNCERTAINTY
        simulations: dict[str, Simulation] = {}
        severity = self.cirrhosis_map["Mild cirrhosis"]
        for bodyweight in BODYWEIGHTS:
            amount = {"PODOSE_lvn": Q(self._dose(bodyweight), "mg")}
            simulations[self._daily(bodyweight)] = Simulation(
                time_unit="hr",
                end=24.0 * DAYS,
                preinit_changes={
                    **self.default_changes(),
                    "BW": Q(bodyweight, "kg"),
                    "CP_severity": Q(severity, "dimensionless"),
                    "CA_severity": Q(CANCER_SEVERITY, "dimensionless"),
                },
                changes=[
                    Change(times[:1], amount),
                    self.add_doses(times[1:], amount),
                ],
                times=grid,
            )
        for bodyweight in BODYWEIGHTS:
            for disease, dose in (("hcc", self._dose(bodyweight)), ("dtc", 24.0)):
                simulations[self._pd(disease, bodyweight)] = self.daily_simulation(
                    dose,
                    7 * PD_WEEKS,
                    {
                        **self.fitted_values(),
                        **self.disease_changes(disease),
                        "BW": Q(bodyweight, "kg"),
                    },
                    drawn=False,
                )
        return simulations

    @staticmethod
    def _pd(disease: str, bodyweight: float) -> str:
        """Get the key of the daily doses of the patients of a disease and a body weight."""
        return f"pd_{disease}_{bodyweight:g}kg"

    def _points(self) -> dict[str, list[PDPoint]]:
        """Get the daily doses of the patients over the body weight, by the disease."""
        colors = self.scan_colors("bw_scan", BODYWEIGHTS)
        return {
            disease: [
                PDPoint(
                    bw,
                    "black" if np.isclose(bw, BW_SCAN["default"]) else color,
                    self._pd(disease, bw),
                    {},
                )
                for bw, color in zip(BODYWEIGHTS, colors, strict=True)
            ]
            for disease in ("dtc", "hcc")
        }

    def _over_bodyweight(self, plot_sid: str, factor: float = 1.0) -> list[float]:
        """Get the mean of the last day over the body weight, the dosing of REFLECT."""
        return [
            factor * self.last_day_mean(self._daily(bw), plot_sid, DAYS)
            for bw in BODYWEIGHTS
        ]

    def _steady_state(
        self,
        plot: ChartPlot,
        plot_sid: str,
        *,
        color: str = "black",
        line: LineType = "solid",
        label: str | None = None,
    ) -> None:
        """Draw a variable on the last day over the body weight, the dosing of REFLECT."""
        # the AUC over the dosing interval [nM*hr] of the mean of a day
        factor = (
            float(self.Q_(24.0, f"{self.units[plot_sid]}*hr").to("nM*hr").magnitude)
            if plot_sid == "Carm_lvn"
            else 1.0
        )
        values = self._over_bodyweight(plot_sid, factor)
        plot.curve(
            list(BODYWEIGHTS), values, color=color, width=2.0, line=line, label=label
        )
        colors = self.scan_colors("bw_scan", BODYWEIGHTS)
        for bw, value, point in zip(BODYWEIGHTS, values, colors, strict=True):
            self.prediction_point(plot, bw, value, color=point)

    def _limit(self, plot: ChartPlot) -> None:
        """Draw the body weight at which REFLECT changes the dose, labelled."""
        plot.rule(
            LIMIT,
            orientation="vertical",
            color="grey",
            line="dotted",
            width=1.5,
            label=f"{LIMIT:g} kg: {DOSE_LOW:g} to {DOSE_HIGH:g} mg",
        )

    def _tamai(self, plot: ChartPlot) -> None:
        """Draw the individual steady-state AUC of Tamai2017 over the body weight.

        The points are the individual AUC of the population PK model of
        Tamai2017 (Figure 1, 12 mg / CL/F), scaled to the dose of REFLECT of
        their body weight (8 mg below 60 kg), the dose of the simulations.
        """
        df = self.load_dataframe("Fig1", study="Tamai2017")
        self.mark_validation(plot)
        for group, (label, color) in TAMAI.items():
            rows = df[df["group"] == group]
            bw = (
                self.Q_(rows["x"].to_numpy(dtype=float), rows["x_unit"].iloc[0])
                .to("kg")
                .magnitude
            )
            dose = np.where(bw >= LIMIT, DOSE_HIGH, DOSE_LOW)
            auc = self.lvn_molar(rows["y"], rows["y_unit"].iloc[0], "nM*hr")
            plot.curve(
                bw,
                auc * dose / DOSE_HIGH,
                line="none",
                marker="square",
                color=color,
                opacity=0.7,
                # one point per patient
                label=self.with_n(label, len(rows)),
            )

    def _bodyweight(self, experiment: PKParametersExperiment, sid: str) -> Value:
        """Get the body weight of an arm, the groups of its study pooled."""
        study, groups = BW_ARMS[sid]
        values = [group_bodyweight(experiment, study, group) for group in groups]
        if len(values) == 1:
            return values[0]
        # groups of equal size: the mean of the means, the spread of the
        # mixture of the groups
        mean = float(np.mean([v.value for v in values]))
        half = [(v.high - v.low) / 2.0 for v in values]
        sd = float(
            np.sqrt(np.mean(np.square(half)) + np.var([v.value for v in values]))
        )
        return Value(mean, mean - sd, mean + sd)

    def _reported(self, plot: ChartPlot, parameter: str, *, labels: bool) -> None:
        """Draw the reported parameters of the arms over their body weight, labelled in the legend of the studies."""
        experiment = PKParametersExperiment(
            sid=PKParametersExperiment.__name__,
            data_path=self.data_path,
            ureg=self.ureg,
        )
        values = reported_values(experiment)
        counts: dict[str, list[float]] = {}
        for sid in BW_ARMS:
            if parameter in values[sid]:
                counts.setdefault(ARMS_BY_SID[sid].study, []).append(
                    values[sid][parameter].count
                )
        labelled: set[str] = set()
        for sid in BW_ARMS:
            arm = ARMS_BY_SID[sid]
            if parameter not in values[sid]:
                continue
            self.reported_point(
                plot,
                self._bodyweight(experiment, sid),
                values[sid][parameter].scaled(SCAN_DOSE / arm.dose),
                color=COLORS[arm.study],
                label=None
                if not labels or arm.study in labelled
                else self.with_n(arm.study, counts[arm.study]),
            )
            labelled.add(arm.study)

    @override
    def chart(self) -> Chart:
        chart = self.new_chart(2, 4)
        scan = "bw_scan"

        # B, C: Cmax and AUC over the body weight with the reported ones
        for column, (parameter, pk_key) in enumerate(
            (("cmax", "cmax"), ("auc_inf", "auc_inf_obs"))
        ):
            # the legend of the studies of both, all of which B draws
            plot = chart.plot(
                0,
                column,
                title=f"{self.pk_labels[pk_key]}, 24 mg",
                x=self.scan_axis(scan),
                y=self.parameter_axis(pk_key, high=1800.0 if column == 0 else None),
                legend=True,
                legend_loc="upper right",
            )
            self.scan_parameter(plot, scan, pk_key)
            self._reported(plot, parameter, labels=column == 0)
            self.letter(plot, "AB"[column])

        # C: the last day of the dosing of REFLECT, the colorbar of the body
        # weight above the curves
        plot = chart.plot(
            0,
            2,
            title=f"REFLECT dosing, HCC, day {DAYS}",
            x=self.time_axis(24, 4),
            y=self.y_axis("Carm_lvn", high=700.0),
            legend=False,
        )
        self.scan_colorbar(plot, scan)
        for bw, color in zip(
            BODYWEIGHTS, self.scan_colors(scan, BODYWEIGHTS), strict=True
        ):
            self.simulation_curve(
                plot,
                self._daily(bw),
                "Carm_lvn",
                color="black" if np.isclose(bw, BW_SCAN["default"]) else color,
                offset=24.0 * (DAYS - 1),
                start=0.0,
                end=24.0,
                width=1.5,
            )
        self.letter(plot, "C")

        # D: the AUC at steady state over the body weight with Tamai2017
        plot = chart.plot(
            0,
            3,
            title=f"AUC(0-24), day {DAYS}",
            x=ChartAxis(label="body weight [kg]", min=35.0, max=125.0),
            y=ChartAxis(label="AUC(0-24) [nM·h]", min=0.0),
            legend=True,
            legend_loc="upper right",
        )
        self._limit(plot)
        self._tamai(plot)
        self._steady_state(plot, "Carm_lvn", label="model")
        self.letter(plot, "D")

        # E-H: the biomarkers and the tumour of the patients
        bodyweight = ChartAxis(label="body weight [kg]", min=35.0, max=125.0)
        plots = self.pd_panels(
            chart,
            None,
            [(1, 0), (1, 1), (1, 2), (1, 3)],
            kinds=("biomarkers_hcc", "tumour_hcc", "tumour_dtc", "maximal"),
            points=self._points(),
            x=bodyweight,
            doses={"hcc": "8 or 12 mg", "dtc": "24 mg"},
        )
        for plot in (plots[0], plots[3]):
            self._limit(plot)
        return chart


if __name__ == "__main__":
    MODEL.run_experiments(Fig3BodyWeight, output_dir=Fig3BodyWeight.__name__)
