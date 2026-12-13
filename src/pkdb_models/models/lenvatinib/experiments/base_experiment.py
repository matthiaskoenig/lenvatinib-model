"""Base class of the lenvatinib simulation experiments.

The studies measure lenvatinib in plasma (`Carm_lvn`, the default fit target,
the arm vein the studies sample), its unbound fraction by ultracentrifugation
(`Carm_free_lvn`), the O-desmethyl metabolite M2 (`Carm_lvn_m2`) and the total
radioactivity of a dose of 14C-lenvatinib (`Carm_lvntot`, the observer of the
definition) with the amounts in urine and feces (`Aurine_*`, `Afeces_*`). The
perpetrators of the studies inhibit or induce hepatic CYP3A4, which the
experiments set as the activity of the library (`LI__f_cyp3a4`,
`cyp3a4_interaction`); food is the fed state of the library (`FED`,
`fasting_map`) and the oral solution of Dubbelman2015 is the route
`SOLDOSE_lvn`.

The PD component of the model (`models/model_pd.py`) gives the four serum
biomarkers VEGF, ANG2, FGF19 and FGF23 (`PD__<marker>`) with their change from
the baseline of the subjects without lenvatinib, absolute (`PD__<marker>_change`)
and relative (`PD__<marker>_relchange`, the percentage change from baseline
which Finn2021 reports), and their ratio to the baseline (`PD__<marker>_ratio`),
which the fits take. It also gives the thyroid tumour of differentiated
thyroid cancer, as its viable and dead volume relative to the baseline
(`PD__V_viable_tumor`, `PD__D_tumor`, `PD__V_tumor`), the sum of its target
lesion diameters (`PD__SLD_ratio`, `PD__SLD_relchange`) and its marker
thyroglobulin (`PD__Tg_ratio`, `PD__Tg_relchange`).
"""

import json
from collections.abc import Callable, Iterable, Mapping, Sequence
from functools import cache
from statistics import NormalDist
from typing import Any, ClassVar, override

import numpy as np
import pandas as pd
from numpy.typing import ArrayLike
from pkpdsim.pbpk import PBPKSimulationExperiment, molecular_weights
from sbmlsim.plot import Axis
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot, LineType
from sbmlsim.plot.plotting import short_unit
from sbmlsim.result.scan import point_timecourse
from sbmlsim.simulation import Change, Simulation
from sbmlsim.units import Quantity

from pkdb_models.models.lenvatinib import MODEL
from pkdb_models.models.lenvatinib.lenvatinib_pk import calculate_lenvatinib_pk
from pkdb_models.models.lenvatinib.models.definition import DEFINITION

#: the interquartile range of a normal distribution in standard deviations
IQR_PER_SD = 1.349

#: the quantile of the standard normal distribution of a two-sided 95 %
#: confidence interval
Z_95 = 1.96


def _normal_quantiles(p: ArrayLike) -> np.ndarray:
    """Get the quantiles of the standard normal distribution, `NaN` outside (0, 1)."""
    p = np.asarray(p, dtype=float)
    valid = np.isfinite(p) & (p > 0.0) & (p < 1.0)
    quantiles = np.full(p.shape, np.nan)
    quantiles[valid] = [NormalDist().inv_cdf(float(q)) for q in p[valid]]
    return quantiles


def sd_from_se(se: ArrayLike, count: ArrayLike) -> np.ndarray:
    """Get the SD of a sample from the standard error of its mean, `SE * sqrt(n)`.

    Every error bar of the figures is an SD: a study which reports the
    standard error of a mean (or its 95 % confidence interval, see
    `with_ci`) gives the SD of its patients with their number.

    Args:
        se: the standard errors.
        count: the numbers of subjects, `NaN` for an unknown one.

    Returns:
        The SDs, `NaN` where the number is unknown.
    """
    return np.asarray(se, dtype=float) * np.sqrt(np.asarray(count, dtype=float))


def sd_from_range(low: ArrayLike, high: ArrayLike, count: ArrayLike) -> np.ndarray:
    """Get the SD of a sample from its range, the estimate of Wan2014.

    `SD = (max - min) / xi(n)` with `xi(n) = 2 Phi^-1((n - 0.375)/(n + 0.25))`
    (Wan X et al., BMC Med Res Methodol 14:135, 2014), the expected range of
    `n` normal values in SDs: a study which reports a median with its range
    gives the SD of its patients with their number.

    Args:
        low: the smallest values.
        high: the largest values.
        count: the numbers of subjects, `NaN` for an unknown one.

    Returns:
        The SDs, `NaN` where the number is unknown or below 2.
    """
    n = np.asarray(count, dtype=float)
    xi = 2.0 * _normal_quantiles((n - 0.375) / (n + 0.25))
    xi = np.where(n >= 2, xi, np.nan)
    return (np.asarray(high, dtype=float) - np.asarray(low, dtype=float)) / xi


#: the columns of the errors of a change from baseline in percent and of its
#: ratio to the baseline, see `with_ratios`
RATIO_COLUMNS: Mapping[str, str] = {
    "sd": "mean_ratio_sd",
    "se": "mean_ratio_se",
    "median_sd": "median_ratio_sd",
}

#: the size of a panel in pixels (72 per inch)
PANEL_WIDTH = 330.0
PANEL_HEIGHT = 270.0

#: the fonts of the figures
FONTS: Mapping[str, float | str] = {
    "title": 20,
    "title_weight": "bold",
    "plot_title": 14,
    "plot_title_weight": "bold",
    "label": 13,
    "label_weight": "bold",
    "tick": 11,
    "legend": 9,
    "colorbar_label": 12,
    "colorbar_tick": 10,
}
#: the size of the letters of the panels
LETTER_SIZE = 20.0

#: the time points of a daily dosing over the draws of the fitted parameters
#: [hr]: every hour of the first 57 days (the troughs, the AUC of a day of week
#: 8), then every 12 hours; the output of the integrator of 152 weeks of
#: daily doses over 100 draws exhausts the memory
HOURLY_DAYS = 57
#: the number of the draws of the noise of the error model per draw of the
#: fitted parameters of a predictive band
NOISE_DRAWS = 20
#: the opacity of the band of the fitted parameters and of the predictive band
BAND_ALPHA = 0.3
PREDICTIVE_ALPHA = 0.12


@cache
def noise_sigmas() -> dict[str, float]:
    """Get the SD of the logarithm of the log-normal noise of the adopted fits by observable.

    The fits of the likelihood estimate the noise of their mappings by the
    error model `log` (`sigma_s__<observable>`, the SD of the logarithm which
    the SD of the data does not cover: the variability between the studies and
    the error of the model). sbmlsim gives the records of the adopted fits
    without their noise parameters, so they are read from the parameters of
    the record (TODO.md, sbmlsim#940).
    """
    records = MODEL.fit_records()
    sigmas: dict[str, float] = {}
    for fit_id in records.records:
        path = records.directory / fit_id / "parameters.json"
        values = json.loads(path.read_text(encoding="utf-8"))["sets"][0]["values"]
        for pid, value in values.items():
            if pid.startswith("sigma_s__"):
                sigmas[pid.removeprefix("sigma_s__")] = float(value)
    return sigmas


#: the severity of an advanced solid cancer of the PBPK library
#: (`pkpdsim.impairment.CANCER`, `CA_severity`)
CANCER_SEVERITY = 1.0


class LenvatinibSimulationExperiment(PBPKSimulationExperiment):
    """Base class of the lenvatinib simulation experiments."""

    pkpd_model = MODEL
    selections = (
        "time",
        # dosing
        "IVDOSE_lvn",
        "PODOSE_lvn",
        "SOLDOSE_lvn",
        # arm vein plasma
        "Carm_lvn",
        "Carm_free_lvn",
        "Carm_free_uc_lvn",
        "Carm_lvn_m2",
        "Carm_lvn_mx",
        "Carm_lvntot",
        # urine
        "Aurine_lvn",
        "Aurine_lvn_m2",
        "Aurine_lvn_mx",
        "Aurine_lvntot",
        # feces
        "Afeces_lvn",
        "Afeces_lvn_m2",
        "Afeces_lvn_mx",
        "Afeces_lvntot",
        # serum biomarkers (the PD component)
        "PD__VEGF",
        "PD__ANG2",
        "PD__FGF19",
        "PD__FGF23",
        "PD__VEGF_relchange",
        "PD__ANG2_relchange",
        "PD__FGF19_relchange",
        "PD__FGF23_relchange",
        "PD__VEGF_ratio",
        "PD__ANG2_ratio",
        "PD__FGF19_ratio",
        "PD__FGF23_ratio",
        # thyroid tumour and thyroglobulin (the PD component)
        "PD__I_lvn",
        "PD__Vs_tumor",
        "PD__Vr_tumor",
        "PD__D_tumor",
        "PD__V_viable_tumor",
        "PD__V_tumor",
        "PD__SLD_ratio",
        "PD__SLD_relchange",
        "PD__SLDv_ratio",
        "PD__SLDv_relchange",
        "PD__Tg_ratio",
        "PD__Tg_relchange",
        # cases
        "f_renal_function",
        "CP_severity",
        "FED",
        "LI__f_cyp3a4",
        # covariates
        "BW",
    )

    #: the serum biomarkers of the PD component by their name in the studies
    BIOMARKERS: ClassVar[Mapping[str, str]] = {
        "VEGF": "VEGF",
        "ANG2": "ANG2",
        "FGF19": "FGF19",
        "FGF23": "FGF23",
    }

    font: ClassVar[dict[str, Any]] = {"weight": "bold", "size": 22}
    scan_font: ClassVar[dict[str, Any]] = {"weight": "bold", "size": 15}
    tick_font_size = 15
    legend_font_size = 9
    suptitle_font_size = 25

    panel_width = 7.7
    panel_height = 5.7

    # labels
    label_time = "time"
    label_lvn = "lenvatinib"
    label_free_lvn = "free lenvatinib"
    label_m2 = "M2"
    label_mx = "other metabolites"
    label_tot = "total radioactivity"

    # the labels of the axes: the matrix first, then the substance
    label_lvn_plasma = "plasma " + label_lvn
    label_free_lvn_plasma = "unbound " + label_lvn
    # the unbound lenvatinib of the centrifugal filtration of the studies, the
    # assay is in the legends
    label_free_uc_lvn_plasma = "unbound " + label_lvn
    label_m2_plasma = "plasma " + label_m2
    label_mx_plasma = "plasma " + label_mx
    label_tot_plasma = "plasma radioactivity"

    label_lvn_urine = label_lvn + " in urine"
    label_m2_urine = label_m2 + " in urine"
    label_mx_urine = label_mx + " in urine"
    label_tot_urine = "radioactivity in urine"

    label_lvn_feces = label_lvn + " in feces"
    label_m2_feces = label_m2 + " in feces"
    label_mx_feces = label_mx + " in feces"
    label_tot_feces = "radioactivity in feces"

    label_change = "change"
    label_ratio = "/ baseline"

    labels: ClassVar[Mapping[str, str]] = {
        "time": "time",
        "Carm_lvn": label_lvn_plasma,
        "Carm_free_lvn": label_free_lvn_plasma,
        "Carm_free_uc_lvn": label_free_uc_lvn_plasma,
        "Carm_lvn_m2": label_m2_plasma,
        "Carm_lvn_mx": label_mx_plasma,
        "Carm_lvntot": label_tot_plasma,
        "Aurine_lvn": label_lvn_urine,
        "Aurine_lvn_m2": label_m2_urine,
        "Aurine_lvn_mx": label_mx_urine,
        "Aurine_lvntot": label_tot_urine,
        "Afeces_lvn": label_lvn_feces,
        "Afeces_lvn_m2": label_m2_feces,
        "Afeces_lvn_mx": label_mx_feces,
        "Afeces_lvntot": label_tot_feces,
        "PD__VEGF": "VEGF serum",
        "PD__ANG2": "ANG2 serum",
        "PD__FGF19": "FGF19 serum",
        "PD__FGF23": "FGF23 serum",
        "PD__VEGF_relchange": "VEGF " + label_change,
        "PD__ANG2_relchange": "ANG2 " + label_change,
        "PD__FGF19_relchange": "FGF19 " + label_change,
        "PD__FGF23_relchange": "FGF23 " + label_change,
        "PD__VEGF_ratio": "VEGF " + label_ratio,
        "PD__ANG2_ratio": "ANG2 " + label_ratio,
        "PD__FGF19_ratio": "FGF19 " + label_ratio,
        "PD__FGF23_ratio": "FGF23 " + label_ratio,
        "PD__I_lvn": "kinase inhibition",
        "PD__Vs_tumor": "viable tumour (sensitive)",
        "PD__Vr_tumor": "viable tumour (resistant)",
        "PD__D_tumor": "dead tumour tissue",
        "PD__V_viable_tumor": "viable tumour",
        "PD__V_tumor": "tumour volume",
        "PD__SLD_ratio": "SLD " + label_ratio,
        "PD__SLD_relchange": "SLD " + label_change,
        "PD__SLDv_ratio": "viable SLD " + label_ratio,
        "PD__SLDv_relchange": "viable SLD " + label_change,
        "PD__Tg_ratio": "Tg " + label_ratio,
        "PD__Tg_relchange": "Tg " + label_change,
    }

    # units
    unit_time = "hr"
    unit_metabolite = "nM"
    unit_metabolite_urine = "µmol"
    unit_metabolite_feces = "µmol"

    unit_lvn = unit_metabolite
    unit_free_lvn = unit_metabolite
    unit_m2 = unit_metabolite
    unit_mx = unit_metabolite
    unit_tot = unit_metabolite

    unit_lvn_urine = unit_metabolite_urine
    unit_m2_urine = unit_metabolite_urine
    unit_mx_urine = unit_metabolite_urine
    unit_tot_urine = unit_metabolite_urine

    unit_lvn_feces = unit_metabolite_feces
    unit_m2_feces = unit_metabolite_feces
    unit_mx_feces = unit_metabolite_feces
    unit_tot_feces = unit_metabolite_feces

    #: the serum biomarkers and their change from baseline: the studies report
    #: the concentration in ng/l and the change in percent (Finn2021)
    unit_biomarker = "ng/l"
    unit_relchange = "percent"
    #: the ratios to the baseline, which the fits under the log-normal error
    #: model take (a change of -100 % or below has no logarithm)
    unit_ratio = "dimensionless"

    units: ClassVar[Mapping[str, str]] = {
        "time": unit_time,
        "Carm_lvn": unit_lvn,
        "Carm_free_lvn": unit_free_lvn,
        "Carm_free_uc_lvn": unit_free_lvn,
        "Carm_lvn_m2": unit_m2,
        "Carm_lvn_mx": unit_mx,
        "Carm_lvntot": unit_tot,
        "Aurine_lvn": unit_lvn_urine,
        "Aurine_lvn_m2": unit_m2_urine,
        "Aurine_lvn_mx": unit_mx_urine,
        "Aurine_lvntot": unit_tot_urine,
        "Afeces_lvn": unit_lvn_feces,
        "Afeces_lvn_m2": unit_m2_feces,
        "Afeces_lvn_mx": unit_mx_feces,
        "Afeces_lvntot": unit_tot_feces,
        "PD__VEGF": unit_biomarker,
        "PD__ANG2": unit_biomarker,
        "PD__FGF19": unit_biomarker,
        "PD__FGF23": unit_biomarker,
        "PD__VEGF_relchange": unit_relchange,
        "PD__ANG2_relchange": unit_relchange,
        "PD__FGF19_relchange": unit_relchange,
        "PD__FGF23_relchange": unit_relchange,
        "PD__VEGF_ratio": unit_ratio,
        "PD__ANG2_ratio": unit_ratio,
        "PD__FGF19_ratio": unit_ratio,
        "PD__FGF23_ratio": unit_ratio,
        "PD__I_lvn": unit_ratio,
        "PD__Vs_tumor": unit_ratio,
        "PD__Vr_tumor": unit_ratio,
        "PD__D_tumor": unit_ratio,
        "PD__V_viable_tumor": unit_ratio,
        "PD__V_tumor": unit_ratio,
        "PD__SLD_ratio": unit_ratio,
        "PD__SLD_relchange": unit_relchange,
        "PD__SLDv_ratio": unit_ratio,
        "PD__SLDv_relchange": unit_relchange,
        "PD__Tg_ratio": unit_ratio,
        "PD__Tg_relchange": unit_relchange,
    }

    # ----------- Multiple dosing -----
    admin_colors: ClassVar[dict[str, str]] = {
        "single": "black",
        "multiple": "tab:olive",
    }

    # ----------- Food effect --------------
    #: the fed state of the library (`FED`): it slows the gastric emptying, and
    #: the lag time of the dissolution of the capsule is longer in the fed state
    #: (`f_lag_fed_lvn` of the definition, the time of half dissolution does not
    #: change); the fraction absorbed does not change either (Shao2024: AUC
    #: fed/fasted 0.96, tmax 2.5 -> 5.4-6.1 hr)
    fasting_map: ClassVar[dict[str, float]] = {
        "not reported": 0.0,  # assuming fasted state if nothing is reported
        "fasted": 0.0,
        "fed": 1.0,
    }
    fasting_colors: ClassVar[dict[str, str]] = {
        "fasted": "black",
        "fed": "tab:purple",
    }

    # ----------- Interactions --------------
    #: the activity of hepatic CYP3A4 (`LI__f_cyp3a4`) with a coadministered
    #: drug; it changes the CYP3A4 part of the metabolism (M2 and the N-oxide
    #: M3, the processes `LI__LVN2M2` and `LI__LVN2M3` of the definition,
    #: about 14 % of the clearance in total). Set from the literature, not
    #: fitted; the arms of the interaction studies are validation data.
    cyp3a4_interaction: ClassVar[dict[str, float]] = {
        "none": 1.0,
        # ketoconazole 400 mg daily: strong CYP3A4 inhibitor, about 95 %
        # inhibition; observed AUC x1.15, Cmax x1.19, t1/2 unchanged
        # (Shumaker2015a)
        "ketoconazole": 0.05,
        # rifampicin 600 mg single dose: inhibits P-gp and the hepatic uptake
        # (OATP), not CYP3A4; observed AUC x1.31, Cmax x1.33 (Shumaker2014a).
        # The model has neither transporter: a limitation of the model.
        "rifampicin single": 1.0,
        # rifampicin 600 mg daily for 14 days: induction of hepatic CYP3A4,
        # 2- to 3-fold (the systemic clearance of intravenous midazolam);
        # observed AUC x0.82, Cmax x1.00 (Shumaker2014a)
        "rifampicin multiple": 2.5,
    }

    #: the molecular weights of the model by the id of the substance (`lvn`,
    #: `lvn_m2`, `lvn_mx`), for the conversion of the data; the data of the
    #: other metabolites are lenvatinib equivalents (the total radioactivity)
    Mr: ClassVar[Mapping[str, Quantity]] = molecular_weights(DEFINITION)

    #: the body weights of the dose rule of hepatocellular carcinoma [kg]:
    #: 8 mg below 60 kg at 60 kg, the upper bound of the group, 12 mg at the
    #: reference body weight of the build (Finn2021)
    hcc_bodyweights: ClassVar[Mapping[float, float]] = {8.0: 60.0, 12.0: 75.0}

    # --- The charts ---
    @staticmethod
    def new_chart(
        rows: int,
        columns: int,
        legends: Sequence[Mapping[str, object]] | None = None,
    ) -> Chart:
        """Get a chart of a grid of panels in the fonts of the manuscript."""
        return Chart(
            PANEL_WIDTH * columns,
            PANEL_HEIGHT * rows,
            rows=rows,
            columns=columns,
            wspace=0.42,
            hspace=0.5,
            fonts=FONTS,
            legends=legends,
        )

    @staticmethod
    def letter(plot: ChartPlot, letter: str) -> None:
        """Draw the letter of a panel at its upper left corner."""
        plot.text(
            -0.2,
            1.1,
            letter,
            coordinates="axes",
            clip=False,
            size=LETTER_SIZE,
            weight="bold",
            anchor="start",
        )

    def time_axis(
        self, end: float, tick: float, *, start: float = 0.0, unit: str = "hr"
    ) -> ChartAxis:
        """Get a time axis from `start` to `end` with ticks every `tick`."""
        return ChartAxis(
            label=self.axis_text(self.label_time, unit),
            min=start,
            max=end,
            ticks=np.arange(start, end + tick / 2, tick).tolist(),
        )

    @staticmethod
    def unit_text(unit: str | None) -> str:
        """Get the unit as the axes write it: `h`, `%`, `nM·h`, none for a ratio."""
        if not unit:
            return ""
        texts = {
            "hr": "h",
            "h": "h",
            "day": "day",
            "week": "week",
            "month": "month",
            "percent": "%",
            "dimensionless": "",
        }
        if unit in texts:
            return texts[unit]
        base, star, factor = unit.rpartition("*")
        if star and factor in ("hr", "h"):
            # an area: the concentration times the time, `nM·h`
            return f"{LenvatinibSimulationExperiment.unit_text(base)}·h"
        return short_unit(unit) or unit

    def axis_text(self, label: str, unit: str | None) -> str:
        """Get the label of an axis with its unit: `plasma lenvatinib [nM]`."""
        text = self.unit_text(unit)
        return f"{label} [{text}]" if text else label

    def axis(
        self,
        label: str,
        unit: str | None,
        scale: str = "linear",
        min: float | None = None,
        max: float | None = None,
    ) -> Axis:
        """Get an axis of a figure of sbmlsim in `unit`, labelled with `axis_text`.

        The unit converts the simulations and the data of the axis, so a label
        alone, which converts nothing, must not stand for it; the name is the
        label with the short form of the unit (`plasma lenvatinib [nM]`).
        """
        return Axis(
            label=label,
            unit=unit,
            name=self.axis_text(label, unit),
            scale=scale,
            min=min,
            max=max,
        )

    # --- Daily doses and the tumour ---
    def Q_(self, value: float | np.ndarray, unit: str) -> Quantity:
        """Get a quantity in the registry of the experiment."""
        return self.ureg.Quantity(value, unit)

    def daily_simulation(
        self,
        dose: float,
        days: int,
        changes: Mapping[str, Any] | None = None,
        *,
        drawn: bool = True,
    ) -> Simulation:
        """Get once daily oral doses of lenvatinib [mg] over `days` days, none for 0 mg.

        Over the draws of the fitted parameters the simulation has a grid of
        time points (hourly over the first days, then every 12 hr), which
        keeps the results of the draws small; a simulation which is not run
        over the draws (`drawn=False`, it sets the fitted parameters itself)
        has the steps of the integrator: with the grid the integrator fails
        16 min after the dose of day 104 for a tumour of 0.01- to 0.06-fold
        of the fitted drug sensitivity in hepatocellular carcinoma.
        """
        times = [24.0 * day for day in range(days)]
        amount = {"PODOSE_lvn": self.Q_(dose, "mg")}
        grid = None
        if self.uncertainty is not None and drawn:
            hourly = min(days, HOURLY_DAYS) * 24
            grid = [float(t) for t in range(hourly + 1)] + [
                float(t) for t in range(hourly + 12, 24 * days + 1, 12)
            ]
        return Simulation(
            time_unit="hr",
            end=24.0 * days,
            preinit_changes={**self.default_changes(), **(changes or {})},
            changes=(
                [Change(times[:1], amount), self.add_doses(times[1:], amount)]
                if dose > 0
                else []
            ),
            times=grid,
        )

    #: whether the patients of the experiment have an advanced cancer: their
    #: simulations set the cancer condition of the PBPK library
    #: (`CA_severity`, the lower CYP3A4 activity, albumin and hematocrit and
    #: the higher AGP of patients with an advanced solid cancer)
    cancer: ClassVar[bool] = False

    @override
    def default_changes(self) -> Mapping[str, Quantity | float]:
        """Get the changes of every simulation: the cancer condition of the patients."""
        changes = dict(super().default_changes())
        if self.cancer:
            changes["CA_severity"] = self.Q_(CANCER_SEVERITY, "dimensionless")
        return changes

    def hcc_changes(self, bodyweight: float) -> dict[str, Quantity]:
        """Get the changes of a patient with hepatocellular carcinoma.

        The patients are of Child-Pugh class A, which the model simulates as a
        mild cirrhosis, at the given body weight [kg].
        """
        return {
            "BW": self.Q_(bodyweight, "kg"),
            "CP_severity": self.Q_(
                self.cirrhosis_map["Mild cirrhosis"], "dimensionless"
            ),
        }

    def draws(
        self, simulation: str, sid: str, *, unit: str, time_unit: str = "week"
    ) -> tuple[np.ndarray, np.ndarray]:
        """Get the time and the values of a variable of a simulation per draw.

        Returns:
            The time points in `time_unit` and the values in `unit`, one row per
            draw of the fitted parameters in a run over them (a draw which
            failed `NaN`), else one row.
        """
        res = self.results[f"task_{simulation}"]
        run = self.uncertainty
        if run is None or run.id not in res.ds.dims:
            # without draws, or a simulation of the fitted values
            time, values = point_timecourse(res, sid)
            rows = [np.asarray(values, dtype=float)]
        else:
            time, _ = point_timecourse(res, sid, **{run.id: 0})
            rows = []
            for draw in range(res.ds.sizes[run.id]):
                t, v = point_timecourse(res, sid, **{run.id: draw})
                rows.append(
                    np.interp(time, t, v)
                    if t.size and np.all(np.isfinite(v))
                    else np.full(np.shape(time), np.nan)
                )
        t = self.Q_(np.asarray(time, dtype=float), res.units["time"]).to(time_unit)
        y = self.Q_(np.vstack(rows), res.units[sid]).to(unit)
        return np.asarray(t.magnitude, dtype=float), np.asarray(
            y.magnitude, dtype=float
        )

    #: the biomarkers which the figures draw at the daily trough over a long
    #: treatment: they are sampled before the dose, and their daily swing
    #: with the plasma level would draw a band of the day
    TROUGH_SIDS: ClassVar[frozenset[str]] = frozenset(
        f"PD__{marker}_{kind}"
        for marker in ("VEGF", "ANG2", "FGF19", "FGF23")
        for kind in ("ratio", "relchange")
    )
    #: the shortest simulation [hr] whose biomarkers are drawn at the trough
    TROUGH_MIN_END: ClassVar[float] = 24.0 * 14

    def drawn(
        self, simulation: str, sid: str, *, unit: str, time_unit: str = "week"
    ) -> tuple[np.ndarray, np.ndarray]:
        """Get the values of a variable as the figures draw them, per draw.

        A biomarker of `TROUGH_SIDS` over a treatment of at least
        `TROUGH_MIN_END` is the daily trough: its value just before every
        daily dose (the time of the dose less 36 s) and at the start, the
        samples of the studies; every other variable its timecourse.
        """
        t, y = self.draws(simulation, sid, unit=unit, time_unit=time_unit)
        if sid not in self.TROUGH_SIDS or t.size == 0:
            return t, y
        hours = float(self.Q_(1.0, time_unit).to("hr").magnitude)
        end = float(t[-1]) * hours
        if end < self.TROUGH_MIN_END:
            return t, y
        troughs = (
            np.concatenate(([0.0], 24.0 * np.arange(1, int(end // 24.0) + 1) - 0.01))
            / hours
        )
        rows = np.vstack([np.interp(troughs, t, row) for row in y])
        return troughs, rows

    def timecourse(
        self, simulation: str, sid: str, *, unit: str, time_unit: str = "week"
    ) -> tuple[np.ndarray, np.ndarray]:
        """Get the time and the values of a variable of a simulation in the given units.

        In a run over the draws of the fitted parameters the values are the
        median of the draws.
        """
        t, y = self.draws(simulation, sid, unit=unit, time_unit=time_unit)
        return t, np.nanmedian(y, axis=0)

    def quantiles(self, values: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Get the lower and the upper quantile of the bands over the draws (axis 0)."""
        run = self.uncertainty
        low, high = (0.05, 0.95) if run is None else run.quantiles
        lower, upper = np.nanquantile(values, [low, high], axis=0)
        return np.asarray(lower), np.asarray(upper)

    @staticmethod
    def noise_of(sid: str) -> tuple[float, str] | None:
        """Get the log-normal noise of a readout and the scale it applies on.

        A change from baseline in percent (`<x>_relchange`) has the noise of
        its ratio to the baseline (`<x>_ratio`), on which the fit estimated it.

        Returns:
            The SD of the logarithm and `ratio` or `value`, `None` for a readout
            without an error model.
        """
        sigmas = noise_sigmas()
        if sid in sigmas:
            return sigmas[sid], "value"
        if sid.endswith("_relchange"):
            ratio = sid.removesuffix("_relchange") + "_ratio"
            if ratio in sigmas:
                return sigmas[ratio], "ratio"
        return None

    def predictive(self, values: np.ndarray, sid: str, unit: str) -> np.ndarray | None:
        """Get the draws of a readout with the noise of its error model.

        Every draw of the fitted parameters (a row of `values`) gets
        `NOISE_DRAWS` draws of the log-normal noise of the adopted fit of the
        readout, independent per time point: the band of these values is the
        band in which a new mean of a study is expected, the uncertainty of the
        fitted parameters and the noise of the error model together.

        Returns:
            The draws with noise, `None` for a readout without an error model.
        """
        noise = self.noise_of(sid)
        if noise is None:
            return None
        sigma, scale = noise
        rng = np.random.default_rng(1234)
        eps = np.exp(rng.normal(0.0, sigma, (NOISE_DRAWS, *values.shape)))
        if scale == "value":
            return (values[None, ...] * eps).reshape(-1, values.shape[-1])
        percent = self.Q_(1.0, unit).to("percent").magnitude
        ratio = 1.0 + values * percent / 100.0
        noisy = (ratio[None, ...] * eps - 1.0) * 100.0 / percent
        return noisy.reshape(-1, values.shape[-1])

    def band_curve(
        self,
        plot: ChartPlot,
        simulation: str,
        sid: str,
        *,
        unit: str,
        time_unit: str = "week",
        color: str = "black",
        line: LineType = "solid",
        width: float = 2.0,
        label: str | None = None,
        end: float | None = None,
        transform: Callable[[np.ndarray], np.ndarray] | None = None,
        bands: bool = True,
        legend: str | None = None,
    ) -> tuple[np.ndarray, np.ndarray]:
        """Draw the median of a readout over the draws with its bands.

        In a run over the draws of the fitted parameters the darker band is the
        band of the draws, the lighter one the predictive band, which adds the
        noise of the error model of the readout (`predictive`). `transform` is
        applied to the values of every draw before the bands (e.g. the SLD in
        mm of a baseline), `end` is the last time drawn, `bands=False` draws
        the median only and `legend` is the legend group of the median.

        Returns:
            The time points and the median drawn.
        """
        t, y = self.drawn(simulation, sid, unit=unit, time_unit=time_unit)
        shown = np.full(t.shape, True) if end is None else t <= end
        t, y = t[shown], y[:, shown]
        noisy = self.predictive(y, sid, unit) if self.uncertainty is not None else None
        if transform is not None:
            y = transform(y)
            noisy = None if noisy is None else transform(noisy)
        median = np.nanmedian(y, axis=0)
        if bands and self.uncertainty is not None:
            if noisy is not None:
                plot.band(
                    t,
                    *self.quantiles(noisy),
                    color=color,
                    fill_opacity=PREDICTIVE_ALPHA,
                    line="none",
                )
            plot.band(
                t, *self.quantiles(y), color=color, fill_opacity=BAND_ALPHA, line="none"
            )
        plot.curve(
            t, median, color=color, line=line, width=width, label=label, legend=legend
        )
        return t, median

    def minimum_rule(
        self,
        plot: ChartPlot,
        simulation: str,
        *,
        xmax: float,
        color: str = "black",
        line: LineType = "solid",
        bands: bool = True,
        label: str | None = None,
        sid: str = "PD__SLD_relchange",
    ) -> None:
        """Draw the maximal change of the SLD [%] of a simulation as a line.

        In a run over the draws the band is the band of the minima of the draws
        from 0 to `xmax`. `sid` is the readout, the SLD of the whole lesions
        (RECIST 1.1) or of their viable tumour (`PD__SLDv_relchange`, mRECIST).
        """
        _, y = self.draws(simulation, sid, unit="percent")
        minima = np.nanmin(y, axis=1)
        if bands and self.uncertainty is not None:
            low, high = self.quantiles(minima)
            plot.band(
                [0.0, xmax],
                [float(low), float(low)],
                [float(high), float(high)],
                color=color,
                fill_opacity=BAND_ALPHA,
                line="none",
            )
        plot.rule(
            float(np.nanmedian(minima)), color=color, line=line, width=1.5, label=label
        )

    def lvn_nM(self, simulation: str) -> tuple[np.ndarray, np.ndarray]:
        """Get the time [hr] and lenvatinib in the plasma of the arm vein [nM] per draw."""
        t, c = self.draws(simulation, "Carm_lvn", unit="nM", time_unit="hr")
        return t, np.asarray(c, dtype=float)

    @staticmethod
    def with_n(label: str, counts: float | Iterable[float]) -> str:
        """Get the label of data with the number of their subjects or patients.

        Every legend entry of data carries its n: `SELECT (n=261)`, and the
        range of the arms of a study whose arms differ, `Backes2021 (n=3-13)`.

        Args:
            label: the label of the data.
            counts: the number of each value or arm, `NaN` where unknown.

        Returns:
            The label with `(n=...)`, the label alone without a known count.
        """
        values = sorted(
            {
                int(count)
                for count in np.atleast_1d(np.asarray(counts, dtype=float))
                if np.isfinite(count)
            }
        )
        if not values:
            return label
        n = f"{values[0]}" if len(values) == 1 else f"{values[0]}-{values[-1]}"
        return f"{label} (n={n})"

    def lvn_molar(
        self, values: Sequence[float] | np.ndarray | pd.Series, unit: str, target: str
    ) -> np.ndarray:
        """Convert lenvatinib in a mass or a molar unit to the molar `target`.

        The areas and the concentrations of the studies are reported in ng/ml
        and ng*hr/ml, the figures draw them in nM and nM*h.
        """
        q = self.Q_(np.asarray(values, dtype=float), unit)
        if not q.check("[substance]"):
            q = q / self.Mr["lvn"]
        return np.asarray(q.to(target).magnitude, dtype=float)

    def auc_day_draws(self, simulation: str, day: int) -> np.ndarray:
        """Get the AUC of lenvatinib [nM*hr] over the day before `day` days per draw."""
        t, c = self.lvn_nM(simulation)
        end = 24.0 * day
        window = (t >= end - 24.0) & (t <= end)
        return np.asarray(np.trapezoid(c[:, window], t[window], axis=1), dtype=float)

    def trough_draws(self, simulation: str, day: int) -> np.ndarray:
        """Get lenvatinib [nM] just before the dose after `day` days per draw."""
        t, c = self.lvn_nM(simulation)
        return np.array([np.interp(24.0 * day - 1e-6, t, row) for row in c])

    def level_draws(
        self,
        plot: ChartPlot,
        x: float,
        values: np.ndarray,
        *,
        sid: str | None = None,
        color: str = "black",
        line: LineType = "solid",
        label: str | None = None,
    ) -> None:
        """Draw a simulated value at a category: the median as a line, the bands as boxes.

        The darker box is the band of the draws of the fitted parameters, the
        lighter one adds the noise of the error model of `sid`.
        """
        if self.uncertainty is not None:
            noisy = (
                None
                if sid is None
                else self.predictive(values[:, None], sid, "dimensionless")
            )
            for draws, alpha in (
                (noisy, PREDICTIVE_ALPHA),
                (values[:, None], BAND_ALPHA),
            ):
                if draws is None:
                    continue
                low, high = self.quantiles(draws[:, 0])
                plot.band(
                    [x - 0.3, x + 0.3],
                    [float(low)] * 2,
                    [float(high)] * 2,
                    color=color,
                    fill_opacity=alpha,
                    line="none",
                )
        median = float(np.nanmedian(values))
        plot.curve(
            [x - 0.3, x + 0.3],
            [median, median],
            color=color,
            line=line,
            width=2.5,
            label=label,
        )

    # --- Pharmacokinetic parameters ---
    def calculate_lenvatinib_pk(
        self, scans: Iterable[str] | None = None
    ) -> dict[str, pd.DataFrame]:
        """Calculate the pharmacokinetic parameters of the scans.

        Args:
            scans: keys of the simulations, all simulations by default.

        Returns:
            The parameters of every scan by simulation key, per draw of the
            fitted parameters in a run over them (`uncertainty`).
        """
        keys = self._simulations if scans is None else scans
        across = None if self.uncertainty is None else self.uncertainty.id
        return {
            key: calculate_lenvatinib_pk(
                experiment=self, res=self.results[f"task_{key}"], across=across
            )
            for key in keys
        }

    # --- Data ---
    @staticmethod
    def with_ci(df: pd.DataFrame) -> pd.DataFrame:
        """Get a table of means with their 95 % confidence interval.

        The figures of Tahara2017 draw the mean with its 95 % confidence
        interval, which format 1 of PK-DB has no column for and which the
        curation keeps as printed in the comment of the row (`95% CI 47.23 to
        68.54`); the limits are read from it and the standard error of the
        mean is the half width over 1.96 (a symmetric interval of a normal
        mean). A row without them has `NaN`.

        Args:
            df: a table of the data of a study.

        Returns:
            The table with the columns `ci_lower`, `ci_upper` and `se` in the
            unit of the row.
        """
        limits = (
            df["comments"]
            .astype(str)
            .str.extract(r"95% CI (-?[\d.]+) to (-?[\d.]+)")
            .astype(float)
        )
        return df.assign(
            ci_lower=limits[0],
            ci_upper=limits[1],
            se=(limits[1] - limits[0]) / (2 * Z_95),
        )

    @staticmethod
    def with_ratios(df: pd.DataFrame) -> pd.DataFrame:
        """Get a table of changes from baseline with their ratios to the baseline.

        A change from baseline in percent is the ratio `1 + change/100` to
        the baseline, which is positive for every change above -100 %, so the
        log-normal error model of the fits takes it. The columns `mean`,
        `median` and their SDs (`sd`, `se`, `median_sd`) get a column
        `<column>_ratio` where the table has them.

        Args:
            df: a table of changes from baseline in percent.

        Returns:
            The table with the columns of the ratios.
        """
        df = df.copy()
        units = set(df["unit"].dropna())
        if units - {"percent"}:
            raise ValueError(f"changes from baseline in percent expected: {units}")
        for column in ("mean", "median"):
            if column in df:
                df[f"{column}_ratio"] = 1.0 + df[column] / 100
        for column, ratio in RATIO_COLUMNS.items():
            if column in df:
                df[ratio] = df[column] / 100
        return df

    @staticmethod
    def with_quartiles(df: pd.DataFrame) -> pd.DataFrame:
        """Get a table of medians with their quartiles as the columns `q1` and `q3`.

        The tables of the serum biomarkers (Finn2021, Kitano2022) report the
        median with its first and third quartile, which format 1 of PK-DB has
        no column for: the curation writes them into the comment of the row
        (`Q1 -38.3, Q3 -17.4; ...`), from which they are read; a row without
        them has `NaN`.

        Args:
            df: a table of the data of a study.

        The spread of the median for the error weighting of a fit is the
        standard deviation of a normal distribution with the same quartiles,
        `median_sd = (q3 - q1)/1.349` (the interquartile range of a normal
        distribution is 1.349 standard deviations).

        Returns:
            The table with the columns `q1`, `q3` and `median_sd` in the unit of
            the row.
        """
        quartiles = (
            df["comments"]
            .astype(str)
            .str.extract(r"Q1 (-?[\d.]+), Q3 (-?[\d.]+)")
            .astype(float)
        )
        return df.assign(
            q1=quartiles[0],
            q3=quartiles[1],
            median_sd=(quartiles[1] - quartiles[0]) / IQR_PER_SD,
        )
