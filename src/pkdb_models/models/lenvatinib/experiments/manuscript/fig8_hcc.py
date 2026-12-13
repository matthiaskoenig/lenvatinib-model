"""Figure 8 of the manuscript: hepatocellular carcinoma (HCC).

Child-Pugh A on the dose rule of REFLECT (12 mg from 60 kg, solid; 8 mg
below, dashed). The biomarkers are fitted to Finn2021; the tumour is the
tumour of figure 7 with a distribution of the drug sensitivity of HCC.
mRECIST reads the viable (enhancing) tumour, RECIST 1.1 the whole lesions:
the waterfalls by mRECIST are compared with the viable tumour of the model,
the one by RECIST 1.1 with the whole lesions. Orange: the predicted patients
of HCC; black: the typical patient (12 mg). Biomarkers are drawn at the
daily trough.

A-D: VEGF, ANG2, FGF19 and FGF23 in REFLECT: all patients of the lenvatinib
arm (black) and the patients with (CR/PR, green) and without (grey) an
objective response (median, SD). E-I: the waterfalls of the maximal change
of Study 202 (E, mRECIST), of the Japanese REFLECT patients by the
investigators (F) and by the masked review (G, mRECIST), and of the REFLECT
responders by RECIST 1.1 (H, 90 of 478) and mRECIST (I, 194 of 478), with
the predicted patients and the typical patient; the bars are colored by
their maximal change, one definition for all trials on the target lesions
alone (dark green: -100 %, green: at most -30 %, grey: stable, red: at
least +20 %). The distribution of the sensitivity is fitted to E, G and I.
J: the maximal change over the sensitivity, whole lesions (solid) and
viable tumour (dashed), the sensitivities of 5-95 % of the patients
(shaded) and the median patient (circle); the colored circles are the
sensitivities of N (colorbar). K: the sensitivities of the patients of the
waterfalls and the fitted distribution, 0.27 [0.016, 4.4] (median, 90 %
range). L, M: the SLD of the REFLECT responders (grey; squares: mean and SD
every 8 weeks) and of the predicted responders (mean and SD). N: the SLD of
the typical patient (black; dashed: viable tumour) and of 0.1- to 10-fold
its sensitivity.

O-T: the dose, 4 to 24 mg once daily (colors), in the patients of HCC
(Child-Pugh A, advanced cancer, 75 kg) with the distribution of K. O: the
SLD of the median patient per dose; no trial reports the SLD of all its
patients over the time (REFLECT draws its responders, L and M). P: the SLD
of all patients at 12 mg (median, bands of 25-75 % and 5-95 %). Q: the
maximal change of the viable tumour (mRECIST) of the median patient and of
25-75 % of the patients. R: the exposure, the kinase inhibition, VEGF, the
shrinkage of the median patient and the response, relative to 24 mg. S: the
objective response by mRECIST (solid) and RECIST 1.1 (dashed) with REFLECT,
Study 202 (Ikeda2017) and the Japanese REFLECT patients (Yamashita2020);
dotted to the small open square: the response at the dose intensity of
REFLECT. T: the patients without a progression at 12 mg: the progression of
the viable target lesions (20 % above the nadir, dotted) with a constant
hazard of the events the model does not describe (new lesions, non-target
progression, deaths), fitted to the PFS of the Japanese REFLECT patients
(Yamashita2020) and validated by the TTP of Study 202 (Ikeda2017).
"""

import dataclasses
from collections.abc import Mapping
from functools import cached_property
from typing import ClassVar, override

import numpy as np
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot, FillStyle
from sbmlsim.simulation import Scan, Simulation

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.experiments import sensitivity, tumor_charts
from pkdb_models.models.lenvatinib.experiments.manuscript.base import (
    SEPARATOR,
)
from pkdb_models.models.lenvatinib.experiments.manuscript.dose_response import (
    FINN_LINES,
    SLD_RANGE,
    TUMOUR_SCANS,
    DoseResponseFigure,
)
from pkdb_models.models.lenvatinib.experiments.manuscript.fig7_thyroid import (
    KD_FACTORS,
    KD_SCAN,
)
from pkdb_models.models.lenvatinib.experiments.scans.scan_parameters import ScanSpec
from pkdb_models.models.lenvatinib.experiments.studies import (
    Finn2021,
    Finn2024,
    Ikeda2017,
    Yamashita2020,
)

#: the dose of the scan of the sensitivity [mg]
DOSE = 12.0
#: the patients of the lenvatinib arm of REFLECT
REFLECT_PATIENTS = 478
#: the color of hepatocellular carcinoma, of its patients and its predictions
HCC_COLOR = "tab:orange"
#: the label of the typical patient, the fitted tumour at 12 mg
TYPICAL_LABEL = "typical patient, 12 mg"
#: the waterfalls of the patients: the study (Ikeda2017 without), the figure,
#: the fraction of the trial the patients are (the responders of Finn2024, 90
#: and 194 of the 478 patients) and the fill of the squares of their patients
WATERFALLS: dict[str, tuple[type[Finn2024] | None, str, float, FillStyle]] = {
    "Ikeda2017": (None, "Fig2A", 1.0, "full"),
    "Yamashita2020 investigator": (Yamashita2020, "Fig2A", 1.0, "left"),
    "Yamashita2020 masked review": (Yamashita2020, "Fig2C", 1.0, "right"),
    "Finn2024 RECIST 1.1": (Finn2024, "Fig1A", 90 / REFLECT_PATIENTS, "bottom"),
    "Finn2024 mRECIST": (Finn2024, "Fig1B", 194 / REFLECT_PATIENTS, "top"),
}
#: the waterfalls of the pooled distribution, one per trial: the masked
#: review of Yamashita2020 and mRECIST of Finn2024 (the response rate of the
#: trial), the investigator and RECIST 1.1 rank the same patients again
POOLED: tuple[str, ...] = (
    "Ikeda2017",
    "Yamashita2020 masked review",
    "Finn2024 mRECIST",
)
#: the readouts of the criteria: RECIST 1.1 measures the whole lesions,
#: mRECIST their viable (arterially enhancing) tumour
WHOLE = "PD__SLD_relchange"
VIABLE = "PD__SLDv_relchange"
#: the readout of every waterfall, by its criterion
READOUTS: dict[str, str] = {
    "Ikeda2017": VIABLE,
    "Yamashita2020 investigator": VIABLE,
    "Yamashita2020 masked review": VIABLE,
    "Finn2024 RECIST 1.1": WHOLE,
    "Finn2024 mRECIST": VIABLE,
}
#: the short labels of the waterfalls in the legends
SHORT: dict[str, str] = {
    "Ikeda2017": "Ikeda2017",
    "Yamashita2020 investigator": "Yamashita inv.",
    "Yamashita2020 masked review": "Yamashita masked",
    "Finn2024 RECIST 1.1": "Finn RECIST",
    "Finn2024 mRECIST": "Finn mRECIST",
}
#: the objective response of RECIST: a maximal change of at most -30 %
RESPONSE = -30.0
#: the colors and markers of the populations of the data of Finn2021, the
#: day offsets keep the error bars of the response groups apart
POPULATIONS: dict[str, tuple[str, str, float]] = {
    "LVN_serum": ("black", "square", 0.0),
    "LVN_CRPR": (tumor_charts.RESPONSE_DARK, "square", -1.0),
    "LVN_other": (tumor_charts.STABLE, "square", 1.0),
}
#: the short labels of the patients of Finn2021 in the legends
RESPONSE_LABELS: dict[str, str] = {
    "LVN_serum": "all patients",
    "LVN_CRPR": "CR/PR",
    "LVN_other": "non-CR/PR",
}
#: the range of the change of VEGF over time [%], with room for the legend
#: above the data
VEGF_RANGE: tuple[float, float] = (-60.0, 300.0)


class Fig8Hcc(DoseResponseFigure):
    """Figure 8: the tumour response of hepatocellular carcinoma."""

    cancer = True

    figure_id = "Fig8"
    pk_of_scans = False
    studies = (Finn2021, Finn2024)
    #: the biomarkers, the relative changes of the PD component
    markers: ClassVar[tuple[str, ...]] = tuple(Finn2021.infos_pd)
    scan_map: ClassVar[dict[str, ScanSpec]] = {
        "kd_scan": KD_SCAN,
        "dose_hcc": TUMOUR_SCANS["dose_hcc"],
    }
    dose_diseases = ("hcc",)
    #: the readouts of the figure, which keep the many points of the grids of
    #: the dose small
    selections = (
        "time",
        "Carm_lvn",
        *Finn2021.infos_pd,
        "PD__SLD_relchange",
        "PD__SLDv_relchange",
        "PD__I_lvn",
    )

    @override
    def simulations(self) -> Mapping[str, Scan | Simulation]:
        # the scan of the sensitivity only colors the factors, it is not simulated
        return {
            key: simulation
            for key, simulation in super().simulations().items()
            if not key.startswith("scan_po_")
        }

    @override
    def own_simulations(self) -> dict[str, Scan | Simulation]:
        """Get the scan of the sensitivity and its grid at 12 mg and 75 kg.

        The fitted tumour is the arm of Finn2024.
        """
        kd, emax = self.fitted_tumour()
        changes = self.hcc_changes(self.hcc_bodyweights[DOSE])
        simulations: dict[str, Scan | Simulation] = {
            self.to_sid(f"kd_{factor:g}"): self.daily_simulation(
                DOSE,
                7 * Finn2024.weeks,
                {
                    **self.fitted_values(),
                    **changes,
                    "PD__kd_tumor": self.Q_(kd * factor, "1/min"),
                    "PD__Emax_growth_tumor": self.Q_(emax * factor, "dimensionless"),
                },
                drawn=False,
            )
            for factor in KD_FACTORS
            if factor != 1.0
        }
        simulations.update(self.sensitivity_grid(DOSE, 7 * Finn2024.weeks, changes))
        simulations.update(self.dose_simulations())
        return simulations

    @staticmethod
    def _study(study: type, key: str) -> str:
        return f"{study.__name__}{SEPARATOR}{key}"

    @staticmethod
    def _weeks() -> np.ndarray:
        return np.linspace(0.0, Finn2024.weeks, 2 * Finn2024.weeks + 1)

    @cached_property
    def _grids(self) -> dict[str, tuple[np.ndarray, np.ndarray]]:
        """Get the change [%] of the grid on `_weeks` and its maximal changes per readout.

        The whole lesions of RECIST 1.1 (`WHOLE`) and the viable tumour of
        mRECIST (`VIABLE`).
        """
        grids = {}
        for sid in (WHOLE, VIABLE):
            values = self.grid_readout(sid, self._weeks(), unit="percent")
            grids[sid] = (values, sensitivity.maximal_changes(self._weeks(), values))
        return grids

    def _grid(self, key: str) -> tuple[np.ndarray, np.ndarray]:
        """Get the grid of the readout of the criterion of a waterfall."""
        return self._grids[READOUTS[key]]

    def _waterfall_data(self, key: str) -> tuple[np.ndarray, list[str]]:
        """Get the maximal change of the patients of a waterfall and their colors."""
        study, fig_id, _, _ = WATERFALLS[key]
        if study is None:
            return Ikeda2017.waterfall_data(self)
        return study.waterfall_data(self, fig_id)

    def _values(self, key: str) -> np.ndarray:
        """Get the maximal change of the patients of a waterfall."""
        return self._waterfall_data(key)[0]

    @cached_property
    def _pooled(self) -> sensitivity.Distribution:
        """Get the one distribution of the sensitivity of the waterfalls of `POOLED`."""
        return sensitivity.fit_pooled(
            [
                (self._grid(key)[1], self._values(key), WATERFALLS[key][2])
                for key in POOLED
            ]
        )

    def _distribution(self, key: str) -> sensitivity.Distribution:
        """Get the pooled distribution with the share of the trial of a waterfall."""
        return dataclasses.replace(self._pooled, selected=WATERFALLS[key][2])

    def _waterfall(
        self, plot: ChartPlot, key: str, typical: str, *, label: bool, categories: bool
    ) -> None:
        """Draw a waterfall with the typical patient and the predicted patients.

        `label` names the simulations in the legend, `categories` the colors
        of the bars.
        """
        values = self._values(key)
        patients = tumor_charts.change_waterfall(plot, values, labels=categories)
        study, fig_id, _, _ = WATERFALLS[key]
        self.mark_data(plot, study.__name__ if study else "Ikeda2017", fig_id)
        _, changes = self._grid(key)
        self.predicted_waterfall(
            plot,
            self._distribution(key),
            changes,
            values.size,
            color=HCC_COLOR,
            label="HCC patients, predicted" if label else None,
        )
        self.minimum_rule(
            plot,
            typical,
            xmax=patients,
            label=TYPICAL_LABEL if label else None,
            sid=READOUTS[key],
        )

    def _responders(self, plot: ChartPlot, key: str, *, label: bool) -> None:
        """Draw the mean and SD of the predicted responders of a distribution."""
        sld, changes = self._grid(key)
        distribution = self._distribution(key)
        patients = sensitivity.population(distribution, sld)
        maxima = sensitivity.population(distribution, changes[:, None])[:, 0]
        responders = patients[maxima <= RESPONSE]
        if responders.shape[0] < 2:
            return
        mean, sd = responders.mean(axis=0), responders.std(axis=0, ddof=1)
        color = HCC_COLOR
        weeks = self._weeks()
        plot.band(
            weeks,
            mean - sd,
            mean + sd,
            color=color,
            fill_opacity=0.2,
            line="none",
        )
        plot.curve(
            weeks,
            mean,
            color=color,
            width=2.5,
            label="predicted, mean, SD" if label else None,
        )

    def _finn_curves(self, plot: ChartPlot, sid: str, *, label: bool) -> None:
        """Draw the simulations of both arms of Finn2021."""
        colors = dict(zip(Finn2021.groups, ("black", "black"), strict=True))
        for group in Finn2021.groups:
            self.simulation_curve(
                plot,
                self._study(Finn2021, self.to_sid(group)),
                sid,
                color=colors[group],
                time_unit="day",
                line=FINN_LINES[group],
                label=Finn2021.legend[group] if label else None,
            )

    def _finn_data(
        self, plot: ChartPlot, marker: str, group: str, *, label: bool
    ) -> None:
        """Draw the medians of a population of Finn2021 with their SDs."""
        color, symbol, offset = POPULATIONS[group]
        self.data_points(
            plot,
            self._study(Finn2021, self.to_sid(f"{marker}_{group}")),
            color=color,
            marker=symbol,
            label=RESPONSE_LABELS.get(group, Finn2021.population_labels[group])
            if label
            else None,
            unit="percent",
            time_unit="day",
            offset=offset,
        )

    @staticmethod
    def _time_change_axis(marker: str) -> ChartAxis:
        """Get the axis of the change of a biomarker over time, VEGF with room for the legend."""
        if marker == "VEGF":
            low, high = VEGF_RANGE
            return ChartAxis(label=f"{marker} change [%]", min=low, max=high)
        return ChartAxis(label=f"{marker} change [%]")

    @override
    def chart(self) -> Chart:
        chart = self.new_chart(5, 4)
        # the panels in the order of reading (lettered by `lettered`): the
        # biomarkers (A to D), the waterfalls (E to I), the sensitivity (J,
        # K), the responders (L, M), the scan of the sensitivity (N) and the
        # dose dependency (O to T); every legend inside its panel

        def letter(plot: ChartPlot) -> None:
            self.letter(plot, "A")

        maximal = ChartAxis(
            label="maximal SLD change [%]", min=SLD_RANGE[0], max=SLD_RANGE[1]
        )
        change = ChartAxis(label="SLD change [%]", min=SLD_RANGE[0], max=SLD_RANGE[1])
        patients = ChartAxis(label="patients", min=0.0)
        sensitivity_axis = ChartAxis(
            label="drug sensitivity of the tumour (fold)",
            scale="log",
            min=0.01,
            max=100.0,
        )
        # the typical patient: the fitted tumour at 12 mg and 75 kg
        typical = self._study(Finn2024, "LVN12")

        # A to D: the serum biomarkers of REFLECT (Finn2021): the lenvatinib
        # arm and its patients with and without an objective response (the
        # legend of the data in A), the doses by the body weight (the legend
        # of the lines in D)
        last = len(self.markers) - 1
        for column, sid in enumerate(self.markers):
            marker = sid.removeprefix("PD__").removesuffix("_relchange")
            plot = chart.plot(
                0,
                column,
                title=f"{marker}, HCC, Finn2021",
                x=self.time_axis(Finn2021.days, 14, unit="day"),
                y=self._time_change_axis(marker),
                legend=column in (0, last),
                legend_loc="upper right" if column == 0 else "upper left",
            )
            plot.rule(0.0, color="grey", line="dotted", width=1.0)
            self._finn_curves(plot, sid, label=column == last)
            for group in POPULATIONS:
                self._finn_data(plot, marker, group, label=column == 0)
            letter(plot)

        # E to I: the waterfalls of all patients and of the responders
        waterfalls = (
            ("Ikeda2017", "HCC, Ikeda2017, mRECIST"),
            ("Yamashita2020 investigator", "HCC, Yamashita2020, inv."),
            ("Yamashita2020 masked review", "HCC, Yamashita2020, masked"),
            ("Finn2024 RECIST 1.1", "HCC, Finn2024, RECIST 1.1"),
            ("Finn2024 mRECIST", "HCC, Finn2024, mRECIST"),
        )
        for k, (key, title) in enumerate(waterfalls):
            plot = chart.plot(
                1 + k // 4,
                k % 4,
                title=title,
                x=patients,
                y=maximal,
                # the simulations in E below the bars, the colors of the bars
                # in I above them
                legend=k in (0, 4),
                legend_loc="lower left" if k == 0 else "upper left",
            )
            self._waterfall(
                plot, key, typical, label=k == 0, categories=k == len(waterfalls) - 1
            )
            # the patients of the waterfall, whose bars have no legend entry
            plot.text(
                0.97,
                0.92,
                f"n={self._values(key).size}",
                coordinates="axes",
                anchor="end",
                size=13.0,
            )
            letter(plot)

        # J: the maximal change over the drug sensitivity, the colorbar of the
        # scan of N
        plot = chart.plot(
            2,
            1,
            title="maximal change by sensitivity, HCC",
            x=sensitivity_axis,
            y=maximal,
            legend=True,
            # above the curves of the sensitive tumours
            legend_loc="upper right",
        )
        plot.rule(
            RESPONSE, color="grey", line="dotted", width=1.0, label="response, -30 %"
        )
        plot.rule(1.0, orientation="vertical", color="grey", line="dotted", width=1.0)
        for sid, line, name in (
            (WHOLE, "solid", "RECIST 1.1, whole lesions"),
            (VIABLE, "dashed", "mRECIST, viable tumour"),
        ):
            plot.curve(
                np.asarray(sensitivity.FACTORS),
                self._grids[sid][1],
                color="black",
                width=2.0,
                line=line,
                label=name,
            )
        # the patients of HCC: the 90 % of their sensitivities shaded, the
        # median patient on the curve of the viable tumour (mRECIST)
        low, median, high = self._pooled.factors([0.05, 0.5, 0.95])
        plot.band(
            [low, high],
            [SLD_RANGE[0], SLD_RANGE[0]],
            [SLD_RANGE[1], SLD_RANGE[1]],
            color=HCC_COLOR,
            fill_opacity=0.15,
            line="none",
            label="HCC patients, 5-95 %",
        )
        factors = np.log(np.asarray(sensitivity.FACTORS))
        # the factors of the scan of N on the whole lesions, in its colors
        colors = self.scan_colors("kd_scan", KD_FACTORS)
        for factor, color in zip(KD_FACTORS, colors, strict=True):
            plot.curve(
                [factor],
                [float(np.interp(np.log(factor), factors, self._grids[WHOLE][1]))],
                line="none",
                marker="circle",
                size=7.0,
                color="black" if factor == 1.0 else color,
                marker_edge="black",
                marker_edge_width=0.5,
            )
        self.prediction_point(
            plot,
            median,
            float(np.interp(np.log(median), factors, self._grids[VIABLE][1])),
            color=HCC_COLOR,
            label=f"HCC median patient ({median:.2g})",
        )
        # left of the steep part of the curves
        self.scan_colorbar(
            plot, "kd_scan", loc="lower left", label="sensitivity (fold)", length=0.4
        )
        letter(plot)

        # K: the one distribution of the drug sensitivity of all waterfalls
        plot = chart.plot(
            2,
            2,
            title="sensitivity of the patients, HCC",
            x=sensitivity_axis,
            y=ChartAxis(label="fraction of patients", min=0.0, max=1.0),
            legend=True,
            # right of the patients, below the distribution
            legend_loc="lower right",
        )
        plot.rule(1.0, orientation="vertical", color="grey", line="dotted", width=1.0)
        for k, (key, (_, _, _, fill_style)) in enumerate(WATERFALLS.items()):
            self.distribution_points(
                plot,
                self._grid(key)[1],
                self._values(key),
                self._distribution(key),
                color=HCC_COLOR,
                fill_style=fill_style,
                # the distribution is described by J (its median) and the
                # caption, the legend names the patients
                label=None,
                line=k == 0,
                points_label=SHORT[key],
            )
        letter(plot)

        # L, M: the SLD of the responders of Finn2024
        for k, (title, (spider, _)) in enumerate(Finn2024.assessments.items()):
            plot = chart.plot(
                2 + (k + 3) // 4,
                (k + 3) % 4,
                title=f"responders, HCC, {title}",
                x=self.time_axis(Finn2024.weeks, 24, unit="week"),
                y=change,
                legend=True,
                legend_loc="upper right",
                legend_tuples=["finn"],
            )
            Finn2024.draw_spider(self, plot, spider, legend="finn")
            self._responders(plot, f"Finn2024 {title}", label=True)
            letter(plot)

        # N: the SLD over the drug sensitivity, the colors of the colorbar of J
        plot = chart.plot(
            3,
            1,
            title="SLD by sensitivity, HCC, 12 mg",
            x=self.time_axis(Finn2024.weeks, 24, unit="week"),
            y=change,
            legend=True,
            legend_loc="upper left",
        )
        plot.rule(0.0, color="grey", line="dotted", width=1.0)
        for factor, color in zip(KD_FACTORS, colors, strict=True):
            self.band_curve(
                plot,
                typical if factor == 1.0 else self.to_sid(f"kd_{factor:g}"),
                WHOLE,
                unit="percent",
                color="black" if factor == 1.0 else color,
                width=2.0 if factor == 1.0 else 1.5,
                bands=False,
                label="typical patient, whole lesions" if factor == 1.0 else None,
            )
        self.band_curve(
            plot,
            typical,
            VIABLE,
            unit="percent",
            color="black",
            line="dashed",
            width=2.0,
            bands=False,
            label="typical patient, viable tumour",
        )
        letter(plot)

        # O to T: the dose dependency of the tumour of the patients
        self.add_median_patient(chart, 3, 2, "hcc")
        self.add_all_patients(chart, 3, 3, "hcc")
        self.add_maximal_change(chart, 4, 0, "hcc")
        self.add_dose_response(chart, 4, 1, "hcc")
        self.add_response_rate(chart, 4, 2, "hcc")
        self.add_progression(chart, 4, 3, "hcc", legend_loc="upper right")
        return chart


if __name__ == "__main__":
    MODEL.run_experiments(Fig8Hcc, output_dir=Fig8Hcc.__name__)
