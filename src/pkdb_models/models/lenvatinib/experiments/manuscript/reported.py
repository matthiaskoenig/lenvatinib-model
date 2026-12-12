"""The reported pharmacokinetic parameters of the arms of the studies, for the figures.

The tables of the studies (`Tab*` of `data/`) which `PKParametersExperiment`
compares with the model give the parameters of the total lenvatinib in plasma
of every arm (`ARMS`); the figures draw them over the dose and, as the ratio of
an arm to the reference arm of its study (`Ratio`), over the scans of the fed
state, the cirrhosis and the activity of CYP3A4.
"""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass

import numpy as np

from pkdb_models.models.lenvatinib.experiments.misc.pk_parameters import (
    ARMS,
    Arm,
    PKParametersExperiment,
    in_unit,
    spread,
)

#: the reported parameters of the figures -> the unit of the scans of the model
UNITS: Mapping[str, str] = {
    "cmax": "nmole/l",
    "auc_inf": "nmole/l*hr",
    "auc_end": "nmole/l*hr",
    "tmax": "hr",
}
#: the reported parameters -> the parameters of the analysis of the scans
#: (`LenvatinibParameterScan.pk_parameters`)
SCAN_KEYS: Mapping[str, str] = {
    "cmax": "cmax",
    "auc_inf": "auc_inf_obs",
    "tmax": "tmax",
}
ARMS_BY_SID: Mapping[str, Arm] = {arm.sid: arm for arm in ARMS}


@dataclass(frozen=True)
class Value:
    """A reported value with its error bar.

    Attributes:
        value: the central value.
        low: the lower end of the error bar, `NaN` for none.
        high: the upper end of the error bar, `NaN` for none.
        count: the number of subjects of the value, `NaN` for none.
    """

    value: float
    low: float = np.nan
    high: float = np.nan
    count: float = np.nan

    def scaled(self, factor: float) -> Value:
        """Get the value and its error bar multiplied by a factor."""
        return Value(
            self.value * factor, self.low * factor, self.high * factor, self.count
        )

    def errors(self) -> tuple[float, float]:
        """Get the distances of the ends of the error bar from the value."""
        return self.value - self.low, self.high - self.value

    def relative_error(self) -> float:
        """Get the half width of the error bar relative to the value, `NaN` for none."""
        return float((self.high - self.low) / (2.0 * self.value))


#: no reported value
MISSING = Value(np.nan)


@dataclass(frozen=True)
class Ratio:
    """The ratio of a parameter of an arm to the one of the reference arm of its study.

    Attributes:
        arm: the key of the arm, see `ARMS`.
        reference: the key of the reference arm of the same study.
        x: the value of the scanned parameter of the model the arm stands for,
            e.g. the fed state 1 or the Child-Pugh severity 2.
        label: the label of the arm in the legend.
    """

    arm: str
    reference: str
    x: float
    label: str


def reported_values(
    experiment: PKParametersExperiment,
) -> dict[str, dict[str, Value]]:
    """Get the reported parameters of the total lenvatinib of every arm.

    Args:
        experiment: the experiment which reads the tables of the studies.

    Returns:
        The parameters of `UNITS` in their unit, with their error bars (the
        SD of a mean or of a median, the geometric SD of a geometric mean,
        see `pk_parameters.spread`), by
        the key of the arm: the area to infinity (`auc_inf`) and the area until
        the end of the sampling of the arm (`auc_end`, the first window of its
        tables).
    """
    Mr = experiment.ureg.Quantity(
        experiment.Mr["lvn"].magnitude, f"{experiment.Mr['lvn'].units:~}"
    )
    values: dict[str, dict[str, Value]] = {}
    for arm in ARMS:
        parameters: dict[str, Value] = {}
        for item in experiment.reported(arm):
            if item.free or item.parameter not in UNITS:
                continue
            if item.parameter in parameters:
                continue
            value = in_unit(
                experiment.ureg.Quantity(item.value, item.unit),
                UNITS[item.parameter],
                Mr,
            )
            # the error bar in the unit of the value, by the factor of its
            # conversion
            factor = value / item.value if item.value else np.nan
            parameters[item.parameter] = Value(
                value, item.low * factor, item.high * factor, item.count
            )
        values[arm.sid] = parameters
    return values


def ratio_counts(
    values: Mapping[str, Mapping[str, Value]], items: Sequence[Ratio], label: str
) -> list[float]:
    """Get the number of subjects of the arms and references of the ratios of a label.

    Args:
        values: the reported parameters by arm (`reported_values`).
        items: the ratios.
        label: the label of the ratios whose arms are counted.

    Returns:
        The count of every arm and reference of the ratios of the label, the
        first one its parameters report.
    """
    counts: list[float] = []
    for item in items:
        if item.label != label:
            continue
        for sid in (item.arm, item.reference):
            counts.extend(
                next(
                    (
                        [value.count]
                        for value in values[sid].values()
                        if np.isfinite(value.count)
                    ),
                    [],
                )
            )
    return counts


def ratio(
    values: Mapping[str, Mapping[str, Value]], item: Ratio, parameter: str
) -> Value:
    """Get the ratio of a parameter of an arm to its reference, per dose.

    The concentrations and the areas are divided by the dose of their arm, so
    that the arms of a study with different doses (the severe hepatic
    impairment of Shumaker2015 at half the dose) compare; the time of the
    maximum is not. The area `auc` is the one to infinity where both arms
    report it, else the one until the end of the sampling. The error bar is
    the one of the spreads of both arms, their relative half widths added in
    quadrature as for independent groups (a crossover of the same subjects
    has a smaller one).

    Returns:
        The ratio with its error bar, `NaN` if an arm does not report the
        parameter.
    """
    arm, reference = ARMS_BY_SID[item.arm], ARMS_BY_SID[item.reference]
    if parameter == "auc":
        parameter = next(
            (
                key
                for key in ("auc_inf", "auc_end")
                if key in values[item.arm] and key in values[item.reference]
            ),
            "auc_inf",
        )
    value = values[item.arm].get(parameter, MISSING)
    base = values[item.reference].get(parameter, MISSING)
    if parameter != "tmax":
        value, base = value.scaled(1.0 / arm.dose), base.scaled(1.0 / reference.dose)
    result = float(value.value / base.value)
    error = result * float(np.hypot(value.relative_error(), base.relative_error()))
    return Value(result, result - error, result + error, value.count)


def group_bodyweight(
    experiment: PKParametersExperiment, study: str, group: str
) -> Value:
    """Get the reported body weight of a group of a study, with its spread.

    Args:
        experiment: the experiment which reads the tables of the studies.
        study: the study.
        group: the group of the study (`name` of its `TabGroups`).

    Returns:
        The body weight [kg]: the mean or the median with its SD (see
        `pk_parameters.spread`), `NaN` if the study does not report it.
    """
    df = experiment.load_dataframe("TabGroups", study=study)
    rows = df[(df["name"] == group) & (df["measurement_type"] == "weight")]
    if rows.empty:
        return MISSING
    row = rows.iloc[0].to_dict()
    value = next(
        (
            float(row[column])
            for column in ("mean", "median")
            if np.isfinite(float(row[column]))
        ),
        np.nan,
    )
    low, high = spread(row)
    factor = experiment.ureg.Quantity(1.0, str(row["unit"])).to("kg").magnitude
    return Value(value, low, high).scaled(float(factor))
