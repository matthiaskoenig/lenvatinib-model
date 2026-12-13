"""The dose dependency of the biomarkers and of the tumour of the patients.

The panels of the manuscript which follow the daily dose of the patients: the
biomarkers of HCC over the dose (figure 2) and, per disease, the tumour of
the median patient and of all patients, its maximal change, the objective
response and the progression over the dose, and the exposure and the effects
relative to 24 mg (DTC in figure 7, HCC in figure 8).

The biomarkers are fitted to HCC (Finn2021), the tumour to SELECT (figure 7);
the patients of each disease differ in the drug sensitivity of the tumour,
log-normal, estimated from the waterfalls of DTC (SELECT, RECIST 1.1) and of
HCC (Study 202, REFLECT, mRECIST, the viable tumour). The patients of HCC
are in Child-Pugh class A (a mild cirrhosis); the patients of both diseases
have an advanced cancer, the body weight is 75 kg. The grids of the
sensitivity are simulated at the fitted values of the parameters
(`ManuscriptFigure.fitted_values`); in a run over the draws only the
biomarkers carry bands.
"""

from functools import cached_property
from typing import Any, ClassVar

import numpy as np
from sbmlsim import Q
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot, FillStyle, LineType
from sbmlsim.simulation import Change, Scan, Simulation

from pkdb_models.models.lenvatinib.experiments import sensitivity
from pkdb_models.models.lenvatinib.experiments.manuscript.base import (
    DAYS,
    DOSE_SCAN,
    MARKER_SIZE_PATIENTS,
    TIMES_UNCERTAINTY,
    ManuscriptFigure,
)
from pkdb_models.models.lenvatinib.experiments.scans.scan_parameters import ScanSpec
from pkdb_models.models.lenvatinib.experiments.studies import (
    Finn2021,
    Finn2024,
    Ikeda2017,
    Tahara2017,
    Yamashita2020,
)

#: the daily doses of the biomarkers [mg]
DOSES: tuple[float, ...] = (4, 8, 12, 14, 18, 20, 24)
#: the daily doses of the tumour [mg], each a grid of the sensitivity
TUMOUR_DOSES: tuple[float, ...] = (4.0, 8.0, 12.0, 18.0, 24.0)
#: the body weight of the dose dependency [kg]
BODYWEIGHT = 75.0
#: the color of placebo, no lenvatinib
PLACEBO_COLOR = "tab:gray"
#: the lines of the arms of Finn2021, whose doses have close colors
FINN_LINES: dict[str, LineType] = {"LVN8": "dashed", "LVN12": "solid"}
#: the objective response of RECIST: a maximal change of at most -30 %
RESPONSE = -30.0
#: the range of the change of the SLD and of its maximal change [%], one for
#: all panels of figures 7 and 8, with room for the legends above the data
SLD_RANGE: tuple[float, float] = (-100.0, 70.0)
#: the readouts of the criteria: RECIST 1.1 measures the whole lesions,
#: mRECIST their viable (arterially enhancing) tumour; the waterfalls of
#: HCC are mRECIST, the one of DTC RECIST 1.1
WHOLE = "PD__SLD_relchange"
VIABLE = "PD__SLDv_relchange"
#: the week of the objective response of Study 211 (NCT02702388)
WEEK_211 = 24
#: the objective response as of week 24 of Study 211 (NCT02702388, RECIST
#: 1.1, DTC, `TabOM1` of PK-DB): the daily dose [mg], its group and the 95 %
#: confidence interval of the responders [%] (in the comment of the record)
STUDY_211: tuple[tuple[float, str, float, float], ...] = (
    (24.0, "G24", 46.1, 68.5),
    (18.0, "G18", 29.3, 51.2),
)
#: the diseases: their label, color, labelled daily dose [mg], weeks of the
#: treatment and whether the patients are in Child-Pugh class A
DISEASES: dict[str, tuple[str, str, float, int, bool]] = {
    "thyroid": ("DTC", "tab:blue", 24.0, 96, False),
    "hcc": ("HCC", "tab:orange", 12.0, Finn2024.weeks, True),
}
#: the doses of the tumour in the colors of each disease, the labelled dose
#: marked
TUMOUR_SCANS: dict[str, ScanSpec] = {
    f"dose_{disease}": {
        **DOSE_SCAN,
        "range": np.array(TUMOUR_DOSES),
        "scale": "linear",
        "default": dose,
        "colormap": colormap,
        "label": f"daily dose, {DISEASES[disease][0]} [mg]",
        "ticks": {4.0: "4", 12.0: "12", 24.0: "24"},
    }
    for disease, dose, colormap in (
        ("thyroid", 24.0, "Blues"),
        ("hcc", 12.0, "Oranges"),
    )
}
#: the waterfalls of hepatocellular carcinoma of the pooled distribution, one
#: per trial: the study, the figure, the fraction of the trial the patients
#: are and the fill of their squares (those of figure 8)
HCC_WATERFALLS: dict[str, tuple[str, str, float, FillStyle]] = {
    "Ikeda2017": ("Ikeda2017", "Fig2A", 1.0, "full"),
    "Yamashita2020": ("Yamashita2020", "Fig2C", 1.0, "right"),
    "Finn2024": ("Finn2024", "Fig1B", 194 / 478, "top"),
}
#: the patients of the lenvatinib arm of REFLECT (Finn2024)
REFLECT_PATIENTS = 478
#: the objective response of REFLECT (Finn2024), the responders of the
#: patients of the lenvatinib arm by mRECIST and RECIST 1.1
REFLECT_RESPONSE: dict[str, float] = {
    "mRECIST": 194 / REFLECT_PATIENTS,
    "RECIST 1.1": 90 / REFLECT_PATIENTS,
}
#: the reported medians of the progression-free survival (PFS) of PK-DB: the
#: daily dose [mg], the study, its table, the measurement, the group and the
#: method, the fill of its square and the label. Study 211: NCT02702388 (18
#: mg; 24 mg not reached, with 22.1 the lower limit of its CI). HCC has its
#: Kaplan-Meier curves (`SURVIVAL_CURVES`).
PFS_REPORTED: tuple[tuple[float, str, str, str, str, str, FillStyle, str], ...] = (
    (
        18.0,
        "NCT02702388",
        "TabOM3",
        "progression-free survival",
        "G18",
        "RECIST 1.1 investigator",
        "left",
        "Study 211",
    ),
)
#: the median PFS of SELECT [month] (Schlumberger 2015, cited by
#: Robinson2016), not in PK-DB
SELECT_PFS = 18.3
#: the patients of the lenvatinib arm of SELECT (Tahara2017)
SELECT_PATIENTS = Tahara2017.data_counts["LEN_blood"]
#: the Kaplan-Meier curves of PK-DB of the patients of HCC: the study, the
#: figure, the label of the curve, the fill of its squares and its label;
#: REFLECT, the Japanese patients by the investigators (Yamashita2020,
#: mRECIST), and Study 202, the TTP by the independent review (Ikeda2017,
#: mRECIST)
SURVIVAL_CURVES: tuple[tuple[str, str, str, FillStyle, str], ...] = (
    ("Yamashita2020", "Fig1B", "LVN_PFS", "right", "Yamashita2020 PFS"),
    ("Ikeda2017", "Fig1A", "LVN12_TTP", "full", "Ikeda2017 TTP"),
)
#: the observed objective response at the dose the patients took, the mean
#: or median dose intensity [mg/day]: the disease, the dose intensity, the
#: responders [%], the labelled dose [mg] and the patients. SELECT: 17.2
#: mg/day (Hayato2018, citing Schlumberger 2015), 64.8 % (Tahara2017); Study
#: 211: the median dose intensity 18.7 and 15.4 mg/day (Brose 2022) and the
#: response as of week 24 (NCT02702388); REFLECT: 10.5 mg/day of the
#: patients starting at 12 mg (Yamashita2020) and 40.6 % by mRECIST
#: (Finn2024).
DOSE_INTENSITY: tuple[tuple[str, float, float, float, int], ...] = (
    ("thyroid", 17.2, 64.8, 24.0, 261),
    ("thyroid", 18.7, 57.3, 24.0, 75),
    ("thyroid", 15.4, 40.3, 18.0, 77),
    ("hcc", 10.5, 40.6, 12.0, 478),
)
#: the axis of the daily dose
DOSE_AXIS = ChartAxis(label="daily dose [mg]", min=0.0, max=26.0)


class DoseResponseFigure(ManuscriptFigure):
    """A figure with the panels of the dose dependency of the biomarkers or the tumour.

    `dose_biomarkers` simulates the biomarkers of HCC over the doses
    (`biomarker_panels`), `dose_diseases` the grids of the sensitivity of the
    tumour of each disease over the doses and its daily doses (the
    `add_*` panels of a disease).
    """

    #: whether the figure has the biomarkers of HCC over the dose
    dose_biomarkers: ClassVar[bool] = False
    #: the diseases whose tumour the figure draws over the dose
    dose_diseases: ClassVar[tuple[str, ...]] = ()

    @staticmethod
    def _grid_key(disease: str, dose: float) -> str:
        return f"grid_{disease}_{dose:g}"

    @staticmethod
    def _daily_key(disease: str, dose: float) -> str:
        return f"daily_{disease}_{dose:g}"

    def _disease_changes(self, disease: str) -> dict[str, Any]:
        """Get the changes of the patients of a disease: the cancer, Child-Pugh A for HCC."""
        return {
            **self.disease_changes(disease),
            **(self.hcc_changes(BODYWEIGHT) if DISEASES[disease][4] else {}),
            "BW": Q(BODYWEIGHT, "kg"),
        }

    def _daily(self, dose: float, changes: dict[str, Any]) -> Simulation:
        """Get the daily doses over `DAYS` days, with bands in a run over the draws."""
        times = [24.0 * day for day in range(DAYS)]
        amount = {"PODOSE_lvn": Q(dose, "mg")}
        return Simulation(
            time_unit="hr",
            end=24.0 * DAYS,
            preinit_changes={**self.default_changes(), **changes},
            changes=[Change(times[:1], amount), self.add_doses(times[1:], amount)],
            times=None if self.uncertainty is None else TIMES_UNCERTAINTY,
        )

    def dose_simulations(self) -> dict[str, Scan | Simulation]:
        """Get the simulations of the dose dependency of the figure."""
        simulations: dict[str, Scan | Simulation] = {}
        if self.dose_biomarkers:
            for dose in (0.0, *DOSES):
                simulations[self.to_sid(f"daily_{dose:g}")] = self._daily(
                    dose, self._disease_changes("hcc")
                )
        for disease in self.dose_diseases:
            changes = self._disease_changes(disease)
            weeks = DISEASES[disease][3]
            for dose in TUMOUR_DOSES:
                simulations[self.to_sid(self._daily_key(disease, dose))] = self._daily(
                    dose, changes
                )
                simulations.update(
                    self.sensitivity_grid(
                        dose,
                        7 * weeks,
                        changes,
                        key=self.to_sid(self._grid_key(disease, dose)),
                    )
                )
        return simulations

    # --- the grids and the distributions ----------------------------------
    @staticmethod
    def dose_weeks(disease: str) -> np.ndarray:
        """Get the weeks of the treatment of a disease."""
        weeks = DISEASES[disease][3]
        return np.linspace(0.0, weeks, 4 * weeks + 1)

    def dose_grid(self, disease: str, dose: float, sid: str) -> np.ndarray:
        """Get a readout of the grid of a disease and dose [%], one row per factor."""
        return self.grid_readout(
            sid,
            self.dose_weeks(disease),
            unit="percent",
            key=self.to_sid(self._grid_key(disease, dose)),
        )

    def dose_maxima(
        self, disease: str, dose: float, sid: str = WHOLE, *, week: float | None = None
    ) -> np.ndarray:
        """Get the maximal change of a readout of the grid of a disease and dose.

        Until the end of the treatment, or until `week` (the objective
        response as of a week).
        """
        weeks = self.dose_weeks(disease)
        grid = self.dose_grid(disease, dose, sid)
        if week is not None:
            shown = weeks <= week
            weeks, grid = weeks[shown], grid[:, shown]
        return sensitivity.maximal_changes(weeks, grid)

    def dose_rate(
        self, disease: str, dose: float, sid: str = WHOLE, *, week: float | None = None
    ) -> float:
        """Get the predicted objective response rate [%] of a disease and dose."""
        return 100.0 * sensitivity.response_rate(
            self.dose_distributions[disease],
            self.dose_maxima(disease, dose, sid, week=week),
            threshold=RESPONSE,
        )

    def thyroid_waterfall(self) -> tuple[np.ndarray, np.ndarray]:
        """Get the grid until the end of the treatment of every patient of SELECT and its maximal changes."""
        df = self.load_dataframe("Fig3B", study="Robinson2016")
        weeks = self.Q_(df["x"].to_numpy(dtype=float), "month").to("week").magnitude
        end = float(DISEASES["thyroid"][3])
        changes = sensitivity.maximal_changes(
            self.dose_weeks("thyroid"),
            self.dose_grid("thyroid", DISEASES["thyroid"][2], WHOLE),
            ends=np.minimum(weeks, end),
        )
        return changes, df["y"].to_numpy(dtype=float)

    def hcc_waterfalls(self) -> dict[str, tuple[np.ndarray, np.ndarray, float]]:
        """Get the maximal changes of the grid and of the patients of every HCC waterfall.

        The waterfalls are mRECIST, the viable tumour.
        """
        changes = self.dose_maxima("hcc", DISEASES["hcc"][2], VIABLE)
        waterfalls: dict[str, tuple[np.ndarray, np.ndarray, float]] = {}
        for key, (_, fig_id, selected, _) in HCC_WATERFALLS.items():
            if key == "Ikeda2017":
                values, _ = Ikeda2017.waterfall_data(self)
            elif key == "Yamashita2020":
                values, _ = Yamashita2020.waterfall_data(self, fig_id)
            else:
                values, _ = Finn2024.waterfall_data(self, fig_id)
            waterfalls[key] = (changes, values, selected)
        return waterfalls

    @cached_property
    def dose_distributions(self) -> dict[str, sensitivity.Distribution]:
        """Get the distribution of the sensitivity of each disease of the figure."""
        distributions: dict[str, sensitivity.Distribution] = {}
        if "thyroid" in self.dose_diseases:
            distributions["thyroid"] = sensitivity.fit(*self.thyroid_waterfall())
        if "hcc" in self.dose_diseases:
            distributions["hcc"] = sensitivity.fit_pooled(
                list(self.hcc_waterfalls().values())
            )
        return distributions

    def dose_patients(self, disease: str, grid: np.ndarray) -> np.ndarray:
        """Get a readout of the patients of a disease from its grid, one row per patient."""
        return sensitivity.population(self.dose_distributions[disease], grid)

    def reported_value(
        self,
        study: str,
        fig_id: str,
        measurement: str,
        group: str,
        method: str | None = None,
        *,
        column: str = "mean",
    ) -> float:
        """Get a reported value of a group of a table of PK-DB, e.g. a response rate."""
        df = self.load_dataframe(fig_id, study=study)
        rows = df[(df["measurement_type"] == measurement) & (df["group"] == group)]
        if method is not None:
            rows = rows[rows["method"] == method]
        if len(rows) != 1:
            msg = (
                f"{study} {fig_id} has {len(rows)} rows of {measurement!r} of the "
                f"group {group!r}, not one."
            )
            raise ValueError(msg)
        return float(rows[column].iloc[0])

    def _criterion(self, disease: str) -> str:
        """Get the readout of the criterion of a disease: the viable tumour of HCC."""
        return VIABLE if DISEASES[disease][4] else WHOLE

    # --- the biomarkers -------------------------------------------------------
    @staticmethod
    def _biomarker_axis(sid: str) -> ChartAxis:
        """Get the axis of the change of a biomarker from its baseline.

        One span for every biomarker, so that they compare: 0 to 100 % for the
        increases, -100 to 0 % for ANG2, which falls.
        """
        marker = sid.removeprefix("PD__").removesuffix("_relchange")
        low, high = (-100.0, 0.0) if marker == "ANG2" else (0.0, 100.0)
        return ChartAxis(label=f"{marker} change [%]", min=low, max=high)

    def biomarker_panels(self, chart: Chart, row: int) -> None:
        """Draw the biomarkers of HCC per dose over the days and on the last day over the dose.

        Row `row`: VEGF, ANG2, FGF19 and FGF23 at the daily trough for 4 to 24
        mg (colors of the dose) and placebo (grey); row `row + 1`: their
        change on the last day over the dose, the doses of REFLECT vertical.
        """
        colors = dict(
            zip(DOSES, self._colors(DOSE_SCAN, np.asarray(DOSES)), strict=True)
        )
        finn_doses = {group: Finn2021.doses[group] for group in Finn2021.groups}
        finn_colors = self._colors(DOSE_SCAN, np.asarray(list(finn_doses.values())))
        markers = tuple(Finn2021.infos_pd)
        for column, sid in enumerate(markers):
            marker = sid.removeprefix("PD__").removesuffix("_relchange")
            plot = chart.plot(
                row,
                column,
                title=f"{marker}, HCC, once daily",
                x=self.time_axis(DAYS, 14, unit="day"),
                y=self._biomarker_axis(sid),
                legend=column == 2,
                legend_loc="lower right",
            )
            plot.rule(0.0, color="grey", line="dotted", width=1.0)
            self.simulation_curve(
                plot,
                self.to_sid("daily_0"),
                sid,
                color=PLACEBO_COLOR,
                time_unit="day",
                width=1.5,
                label="placebo",
            )
            for dose in DOSES:
                self.simulation_curve(
                    plot,
                    self.to_sid(f"daily_{dose:g}"),
                    sid,
                    color=colors[dose],
                    time_unit="day",
                    width=1.5,
                )
            if marker == "ANG2":
                # below the curves of ANG2, which fall by at most half
                self.scan_colorbar(plot, "dose_scan", loc="lower right")
            self.letter(plot, "A")

        for column, sid in enumerate(markers):
            marker = sid.removeprefix("PD__").removesuffix("_relchange")
            changes = [
                self.last_day_mean(self.to_sid(f"daily_{dose:g}"), sid, DAYS)
                for dose in (0, *DOSES)
            ]
            plot = chart.plot(
                row + 1,
                column,
                title=f"{marker}, HCC, day {DAYS}",
                x=ChartAxis(label="daily dose [mg]", min=-1.0, max=26.0),
                y=self._biomarker_axis(sid),
                legend=column == 0,
                legend_loc="upper left",
            )
            plot.rule(0.0, color="grey", line="dotted", width=1.0)
            plot.curve([0.0, *DOSES], changes, color="black", width=2.0)
            self.prediction_point(plot, 0.0, changes[0], color=PLACEBO_COLOR)
            for dose, change in zip(DOSES, changes[1:], strict=True):
                self.prediction_point(plot, dose, change, color=colors[dose])
            for (group, dose), color in zip(
                finn_doses.items(), finn_colors, strict=True
            ):
                plot.rule(
                    float(dose),
                    orientation="vertical",
                    color=color,
                    line=FINN_LINES[group],
                    width=1.5,
                    label=Finn2021.legend[group],
                )
            self.letter(plot, "A")

    # --- the tumour of a disease ----------------------------------------------
    def add_median_patient(
        self, chart: Chart, row: int, column: int, disease: str
    ) -> ChartPlot:
        """Draw the SLD of the median patient of a disease over the treatment per dose.

        DTC with the median SLD of SELECT (Robinson2016 Figure 2A, with its
        interquartile range): the patients of SELECT still on treatment, fewer
        and more and more the responders over the weeks, which the median of
        the predicted patients still on treatment at 24 mg (dash-dotted,
        `select_on_treatment`) matches.
        """
        label, color, _, weeks, _ = DISEASES[disease]
        plot = chart.plot(
            row,
            column,
            title=f"median patient, {label}",
            x=self.time_axis(weeks, 24, unit="week"),
            y=ChartAxis(label="SLD change [%]", min=SLD_RANGE[0], max=SLD_RANGE[1]),
            # the legend of DTC below the curves, the colorbar above them
            legend=disease == "thyroid",
            legend_loc="lower left",
            legend_tuples=["select"],
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        scan = f"dose_{disease}"
        colors = dict(
            zip(TUMOUR_DOSES, self.scan_colors(scan, TUMOUR_DOSES), strict=True)
        )
        t = self.dose_weeks(disease)
        for d in TUMOUR_DOSES:
            plot.curve(
                t,
                np.median(
                    self.dose_patients(disease, self.dose_grid(disease, d, WHOLE)),
                    axis=0,
                ),
                color=colors[d],
                width=1.5,
            )
        if disease == "thyroid":
            # the median of the predicted patients still on treatment at 24
            # mg, one entry with the medians of SELECT
            weeks, medians, _ = self.select_on_treatment()
            plot.curve(
                weeks,
                medians,
                color="black",
                width=2.0,
                line="dashdot",
                legend="select",
            )
            df = self.with_quartiles(self.load_dataframe("Fig2A", study="Robinson2016"))
            df = df[df["measurement_type"] == "tumor size change"]
            median = df["median"].to_numpy(dtype=float)
            self.mark_fit(plot)
            plot.curve(
                df["time"].to_numpy(dtype=float),
                median,
                yerr=(
                    np.nan_to_num(median - df["q1"].to_numpy(dtype=float)),
                    np.nan_to_num(df["q3"].to_numpy(dtype=float) - median),
                ),
                error_cap=self.error_cap,
                error_width=1.0,
                line="none",
                marker="square",
                color=color,
                marker_edge="black",
                label=self.with_n("on treatment, SELECT", df["count"]),
                legend="select",
            )
        if disease == "thyroid":
            self.scan_colorbar(plot, scan, loc="upper left", length=0.5)
        else:
            self.scan_colorbar(plot, scan, loc="lower left")
        self.letter(plot, "A")
        return plot

    def add_all_patients(
        self, chart: Chart, row: int, column: int, disease: str
    ) -> ChartPlot:
        """Draw the SLD of all patients of a disease at its labelled dose: median and bands."""
        label, color, dose, weeks, _ = DISEASES[disease]
        plot = chart.plot(
            row,
            column,
            title=f"all patients, {label}, {dose:g} mg",
            x=self.time_axis(weeks, 24, unit="week"),
            y=ChartAxis(label="SLD change [%]", min=SLD_RANGE[0], max=SLD_RANGE[1]),
            legend=True,
            legend_loc="upper left",
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        self.population_bands(
            plot,
            self.dose_weeks(disease),
            self.dose_patients(disease, self.dose_grid(disease, dose, WHOLE)),
            color=color,
            label="median patient",
        )
        self.letter(plot, "A")
        return plot

    def add_maximal_change(
        self, chart: Chart, row: int, column: int, disease: str
    ) -> ChartPlot:
        """Draw the maximal change over the dose: the median patient and 25 to 75 % of the patients.

        By the criterion of the disease, RECIST 1.1 for DTC and mRECIST for HCC.
        """
        label, color, _, _, hcc = DISEASES[disease]
        plot = chart.plot(
            row,
            column,
            title=f"maximal change, {label}, {'mRECIST' if hcc else 'RECIST 1.1'}",
            x=DOSE_AXIS,
            y=ChartAxis(
                label="maximal SLD change [%]", min=SLD_RANGE[0], max=SLD_RANGE[1]
            ),
            legend=True,
            legend_loc="upper right",
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        plot.rule(
            RESPONSE, color="grey", line="dashed", width=1.0, label="response, -30 %"
        )
        sid = self._criterion(disease)
        values = [
            self.dose_patients(disease, self.dose_maxima(disease, d, sid)[:, None])[
                :, 0
            ]
            for d in TUMOUR_DOSES
        ]
        quartiles = np.array([np.quantile(v, [0.25, 0.5, 0.75]) for v in values])
        plot.band(
            list(TUMOUR_DOSES),
            quartiles[:, 0],
            quartiles[:, 2],
            color=color,
            fill_opacity=0.25,
            line="none",
            label="25 to 75 % of patients",
        )
        plot.curve(
            list(TUMOUR_DOSES),
            quartiles[:, 1],
            color=color,
            width=2.0,
            marker="circle",
            label="median patient",
        )
        self.letter(plot, "A")
        return plot

    def _steady_state(self, simulation: str) -> dict[str, float]:
        """Get the AUC [nM*h], the kinase inhibition [%] and the VEGF change [%] of the last day."""
        return {
            "auc": 24.0 * self.last_day_mean(simulation, "Carm_lvn", DAYS),
            "inhibition": 100.0 * self.last_day_mean(simulation, "PD__I_lvn", DAYS),
            "vegf": self.last_day_mean(simulation, "PD__VEGF_relchange", DAYS),
        }

    def add_dose_response(
        self, chart: Chart, row: int, column: int, disease: str
    ) -> ChartPlot:
        """Draw the effects of a disease over the dose relative to their effect at 24 mg.

        The exposure grows with the dose, the kinase inhibition, VEGF and
        the tumour saturate: half the dose keeps most of the effect.
        """
        label, color, _, _, _ = DISEASES[disease]
        plot = chart.plot(
            row,
            column,
            title=f"dose-response, {label} / 24 mg",
            x=DOSE_AXIS,
            # room above the curves, which stay below 100 %, for the legend
            y=ChartAxis(
                label="effect / effect at 24 mg [%]",
                min=0.0,
                max=200.0,
                ticks=[0, 50, 100, 150, 200],
            ),
            legend=True,
            legend_loc="upper left",
            legend_columns=2,
        )
        plot.rule(100.0, color="grey", line="dotted", width=1.0)
        doses = list(TUMOUR_DOSES)
        daily = [
            self._steady_state(self.to_sid(self._daily_key(disease, d))) for d in doses
        ]
        sid = self._criterion(disease)
        curves: list[tuple[list[float], str, LineType, str]] = [
            ([v["auc"] for v in daily], "black", "dotted", "AUC"),
            ([v["inhibition"] for v in daily], "black", "solid", "kinase inhibition"),
            ([v["vegf"] for v in daily], "black", "dashed", "VEGF"),
            (
                [
                    -float(
                        np.median(
                            self.dose_patients(
                                disease, self.dose_maxima(disease, d, sid)[:, None]
                            )
                        )
                    )
                    for d in doses
                ],
                color,
                "solid",
                "shrinkage",
            ),
            (
                [self.dose_rate(disease, d, sid) for d in doses],
                color,
                "dashed",
                "response",
            ),
        ]
        for values, line_color, line, name in curves:
            reference = values[-1]
            plot.curve(
                doses,
                [100.0 * v / reference for v in values],
                color=line_color,
                line=line,
                width=2.0,
                marker="circle",
                size=5.0,
                label=name,
            )
        self.letter(plot, "A")
        return plot

    def add_response_rate(
        self, chart: Chart, row: int, column: int, disease: str
    ) -> ChartPlot:
        """Draw the objective response rate over the dose, predicted and observed.

        DTC by RECIST 1.1 until the end of the treatment (solid) and as of
        week 24 (dashed) with Study 211 (18 against 24 mg); HCC by mRECIST
        (solid, the viable tumour, the criterion of its waterfalls) and by
        RECIST 1.1 (dashed, the whole lesions). Dotted to the small open
        squares: the observed response at the dose intensity of the trial
        (no entry of the legend).
        The predictions and the data have a legend each, in the room of the
        panel which their curves and markers leave free.
        """
        label, color, _, _, _ = DISEASES[disease]
        hcc = disease == "hcc"
        plot = chart.plot(
            row,
            column,
            title=f"objective response, {label}",
            x=DOSE_AXIS,
            y=ChartAxis(label="patients with a response [%]", min=0.0, max=100.0),
            legend=True,
            # the data above the curves, left (DTC) or right (HCC) of the
            # markers, the predictions below the curves
            legend_loc="upper right" if hcc else "upper left",
            legends=[{"groups": ["predicted_0", "predicted_1"], "loc": "lower right"}],
        )
        lines: tuple[tuple[str, LineType, float | None, str], ...] = (
            (
                (WHOLE, "solid", None, "to the end"),
                (WHOLE, "dashed", float(WEEK_211), "as of week 24"),
            )
            if disease == "thyroid"
            else (
                (VIABLE, "solid", None, "mRECIST"),
                (WHOLE, "dashed", None, "RECIST 1.1"),
            )
        )
        for k, (sid, line, week, name) in enumerate(lines):
            plot.curve(
                list(TUMOUR_DOSES),
                [self.dose_rate(disease, d, sid, week=week) for d in TUMOUR_DOSES],
                color=color,
                width=2.0,
                line=line,
                label=f"predicted, {name}",
                legend=f"predicted_{k}",
            )
        observed: list[tuple[float, float, FillStyle, str, float]] = []
        if disease == "thyroid":
            crpr = (
                Tahara2017.data_counts["LEN_CRPR"] / Tahara2017.data_counts["LEN_blood"]
            )
            _, values = self.thyroid_waterfall()
            observed += [
                (24.0, 100.0 * crpr, "full", "SELECT", SELECT_PATIENTS),
                (
                    24.0,
                    100.0 * np.mean(values <= RESPONSE),
                    "left",
                    "Robinson2016",
                    values.size,
                ),
            ]
        else:
            for name, rate in REFLECT_RESPONSE.items():
                fill_style: FillStyle = "top" if name == "mRECIST" else "bottom"
                observed.append(
                    (
                        12.0,
                        100.0 * rate,
                        fill_style,
                        f"REFLECT {name}",
                        REFLECT_PATIENTS,
                    )
                )
            for key, (_, values, selected) in self.hcc_waterfalls().items():
                if key == "Finn2024":
                    continue
                # the patients of the trial, of whom the waterfall draws a part
                observed.append(
                    (
                        12.0,
                        100.0 * selected * np.mean(values <= RESPONSE),
                        HCC_WATERFALLS[key][3],
                        key,
                        round(values.size / selected),
                    )
                )
        self.mark_validation(plot)
        for x, y, fill_style, name, count in observed:
            plot.curve(
                [x],
                [y],
                line="none",
                marker="square",
                color=color,
                marker_fill_style=fill_style,
                marker_fill_alt="white",
                marker_edge="black",
                label=self.with_n(name, count),
            )
        if disease == "thyroid":
            # the dose-response of Study 211: 18 against 24 mg, as of week 24
            counts = [
                self.reported_value(
                    "NCT02702388",
                    "TabOM1",
                    "objective response rate",
                    group,
                    column="count",
                )
                for _, group, _, _ in STUDY_211
            ]
            for k, (dose, group, low, high) in enumerate(STUDY_211):
                rate = self.reported_value(
                    "NCT02702388", "TabOM1", "objective response rate", group
                )
                plot.curve(
                    [dose],
                    [rate],
                    yerr=([rate - low], [high - rate]),
                    error_cap=self.error_cap,
                    error_width=1.0,
                    line="none",
                    marker="square",
                    color="white",
                    marker_edge=color,
                    marker_edge_width=2.0,
                    label=self.with_n("Study 211, 95 % CI", counts) if k == 0 else None,
                )
        intensities = [row for row in DOSE_INTENSITY if row[0] == disease]
        for _, intensity, rate, labelled, _ in intensities:
            plot.curve(
                [labelled, intensity],
                [rate, rate],
                color=color,
                line="dotted",
                width=1.5,
            )
            plot.curve(
                [intensity],
                [rate],
                line="none",
                marker="square",
                size=6.0,
                color="white",
                marker_edge=color,
                marker_edge_width=1.5,
                # the patients of the trials of the legend, no entry of their
                # own (no room above the data, the caption names them)
            )
        self.letter(plot, "A")
        return plot

    def select_on_treatment(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Get the median SLD change of the SELECT patients still on treatment at 24 mg.

        Every patient of the waterfall of Robinson2016 (Figure 3B) takes the
        sensitivity of its own maximal change and stays in the median until
        the end of its treatment, so the median leans to the responders as
        the others leave, like the medians of Robinson2016 Figure 2A.

        Returns:
            The weeks, the medians [%] and the numbers of the patients.
        """
        df = self.load_dataframe("Fig3B", study="Robinson2016")
        ends = np.minimum(
            self.Q_(df["x"].to_numpy(dtype=float), "month").to("week").magnitude,
            float(DISEASES["thyroid"][3]),
        )
        t = self.dose_weeks("thyroid")
        grid = self.dose_grid("thyroid", DISEASES["thyroid"][2], WHOLE)
        changes = sensitivity.maximal_changes(t, grid, ends=ends)
        curves = sensitivity.patient_curves(
            changes, df["y"].to_numpy(dtype=float), grid
        )
        return sensitivity.on_treatment_median(t, curves, ends)

    def add_progression(
        self, chart: Chart, row: int, column: int, disease: str, *, legend_loc: str
    ) -> ChartPlot:
        """Draw the patients without a progression over the time.

        The progression of the target lesions (`sensitivity.progression_free`,
        20 % above the nadir) of the patients at the labelled dose (DTC: 18 mg
        dashed), RECIST 1.1 for DTC and mRECIST for HCC (dotted), and with an
        empirical constant hazard of the events the model does not describe,
        new lesions, the progression of non-target lesions and deaths
        (`sensitivity.with_other_events`): fitted to the median PFS of SELECT
        (DTC) and to the Kaplan-Meier curve of the PFS of Yamashita2020 (HCC),
        validated by the median of Study 211 (18 mg) and the TTP of Ikeda2017.
        """
        label, color, dose, _, _ = DISEASES[disease]
        doses: tuple[tuple[float, LineType], ...] = (
            ((24.0, "solid"), (18.0, "dashed"))
            if disease == "thyroid"
            else ((dose, "solid"),)
        )
        months = self.Q_(self.dose_weeks(disease), "week").to("month").magnitude
        free = {
            d: sensitivity.progression_free(
                self.dose_patients(
                    disease, self.dose_grid(disease, d, self._criterion(disease))
                )
            )
            for d, _ in doses
        }

        # the data: the medians of DTC, the Kaplan-Meier curves of HCC
        curves: list[tuple[np.ndarray, np.ndarray, FillStyle, str, bool]] = []
        medians: list[tuple[float, FillStyle, str, bool]] = []
        if disease == "hcc":
            for k, (study, fig_id, curve, fill_style, name) in enumerate(
                SURVIVAL_CURVES
            ):
                df = self.load_dataframe(fig_id, study=study)
                df = df[df["label"] == curve]
                t = self.Q_(df["time"].to_numpy(dtype=float), df["time_unit"].iloc[0])
                curves.append(
                    (
                        t.to("month").magnitude,
                        df["mean"].to_numpy(dtype=float),
                        fill_style,
                        self.with_n(name, df["count"]),
                        k == 0,
                    )
                )
            fitted_months, fitted_free = curves[0][0], curves[0][1]
            inside = fitted_months <= months[-1]
            hazard = sensitivity.fit_hazard(
                months, free[dose], fitted_months[inside], fitted_free[inside]
            )
        else:
            medians.append(
                (
                    SELECT_PFS,
                    "full",
                    self.with_n("SELECT", SELECT_PATIENTS),
                    True,
                )
            )
            for (
                _,
                study,
                fig_id,
                measurement,
                group,
                method,
                fill,
                name,
            ) in PFS_REPORTED:
                median = self.reported_value(
                    study, fig_id, measurement, group, method, column="median"
                )
                count = self.reported_value(
                    study, fig_id, measurement, group, method, column="count"
                )
                medians.append((median, fill, self.with_n(name, count), False))
            hazard = sensitivity.hazard_of_median(months, free[dose], SELECT_PFS)

        plot = chart.plot(
            row,
            column,
            title=f"progression-free, {label}",
            # beyond the curves of DTC (96 weeks) and the data of HCC (36
            # months), the room of the legend
            x=ChartAxis(
                label="time [month]",
                min=0.0,
                max=60.0,
                ticks=[0, 12, 24, 36, 48, 60],
            ),
            y=ChartAxis(label="progression-free [%]", min=0.0, max=105.0),
            legend=True,
            # the fitted hazard of the other events
            legend_title=f"hazard {hazard:.3f} / month",
            legend_loc=legend_loc,
            # the medians of DTC in a legend of their own below the curves
            legends=[
                {
                    "groups": [f"median_{k}" for k in range(len(medians))],
                    "loc": "lower left",
                }
            ]
            if medians
            else None,
        )
        plot.curve(
            months,
            100.0 * free[dose],
            color=color,
            line="dotted",
            width=1.5,
            label=f"target lesions, {dose:g} mg",
        )
        for d, line in doses:
            plot.curve(
                months,
                100.0 * sensitivity.with_other_events(free[d], months, hazard),
                color=color,
                line=line,
                width=2.0,
                label=f"predicted, {d:g} mg",
            )
        for x, y, fill_style, name, fitted in curves:
            element = plot.curve(
                x,
                100.0 * y,
                line="none",
                marker="square",
                size=MARKER_SIZE_PATIENTS,
                color=color,
                marker_fill_style=fill_style,
                marker_fill_alt="white",
                marker_edge="black",
                marker_edge_width=0.5,
                label=name,
            )
            self._mark_kind(plot, element, fitted=fitted)
        for k, (median, fill_style, name, fitted) in enumerate(medians):
            element = plot.curve(
                [median],
                [50.0],
                line="none",
                marker="square",
                color=color,
                marker_fill_style=fill_style,
                marker_fill_alt="white",
                marker_edge="black",
                label=name,
                legend=f"median_{k}",
            )
            self._mark_kind(plot, element, fitted=fitted)
        self.letter(plot, "A")
        return plot

    def _mark_kind(self, plot: ChartPlot, element: str, *, fitted: bool) -> None:
        """Register data without a dataset as fitted (its label gets `(fit)`) or validation."""
        if fitted:
            self.mark_fit(plot, element)
        else:
            self.mark_validation(plot)
