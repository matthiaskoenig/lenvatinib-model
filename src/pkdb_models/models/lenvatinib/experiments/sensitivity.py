"""The distribution of the drug sensitivity of the tumour over the patients.

The tumour of the model is the typical patient of the trial it is fitted to;
the patients of a trial differ in how their tumour responds to lenvatinib.
The model describes a patient by the drug sensitivity of the tumour `f`, the
factor on the kill of the sensitive tumour and on the inhibition of its
growth (`PD__kd_tumor`, `PD__Emax_growth_tumor`, the fitted tumour is
`f = 1`). The sensitivity is log-normal over the patients, `log10 f ~
N(mu, sigma)`, estimated from the maximal change of the SLD of every patient
of a waterfall plot:

1. The simulations of a grid of sensitivities (`FACTORS`) at the dose of the
   trial give the maximal change of the SLD of a patient of each
   sensitivity, the smallest SLD from the first assessment of the tumour on
   (`FIRST_ASSESSMENT`), which falls with the sensitivity (`maximal_changes`).
2. The maximal change of every patient gives its sensitivity by the inverse
   of that curve (`sensitivities`); a change beyond the curve (a tumour
   which grows more than the least or shrinks more than the most sensitive
   one of the grid) is censored.
3. The patient of rank `i` of `n` (from the largest shrinkage) is at the
   quantile `1 - s (i - 1/2)/n` of the sensitivity, where `s` is the
   fraction of the trial a waterfall of selected patients shows (the
   responders of Finn2024, `s` their objective response rate; 1 for all
   patients); `mu` and `sigma` are the least squares line of the
   sensitivities of the uncensored patients over the normal quantiles of
   their ranks (`fit`), a normal probability plot, robust to the censored
   tails.

The distribution predicts the waterfall of the trial (`waterfall`) and the
SLD over the time of its patients (`population`): the SLD of a patient of
sensitivity `f` is interpolated over `log10 f` between the simulations of
the grid.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from statistics import NormalDist

import numpy as np
from numpy.typing import ArrayLike
from scipy.optimize import minimize_scalar

#: the grid of the drug sensitivity of the tumour, 0.01- to 10-fold of the
#: fitted tumour in steps of a quarter decade (a tumour more sensitive than
#: 10-fold is gone within weeks)
FACTORS: tuple[float, ...] = tuple(10.0 ** (k / 4.0) for k in range(-8, 5))
#: the first assessment of the tumour [week]: the maximal change of a
#: patient is the smallest SLD from it on
FIRST_ASSESSMENT = 8.0
#: the quantiles of the patients of the bands of the population
BANDS: tuple[tuple[float, float], ...] = ((0.05, 0.95), (0.25, 0.75))
#: the patients of a simulated population, at the quantiles of the sensitivity
POPULATION = 400


def _normal_quantile(p: float) -> float:
    return NormalDist().inv_cdf(p)


@dataclass(frozen=True)
class Distribution:
    """The log-normal distribution of the drug sensitivity of the tumour.

    Attributes:
        mu: the mean of `log10 f`.
        sigma: the standard deviation of `log10 f`.
        patients: the patients of the estimate.
        censored: the patients whose sensitivity is beyond the grid.
        selected: the fraction of the trial the patients are, from the
            largest shrinkage.
    """

    mu: float
    sigma: float
    patients: int
    censored: int
    selected: float = 1.0

    def factor(self, quantile: float) -> float:
        """Get the sensitivity at a quantile of the patients."""
        return float(10.0 ** (self.mu + self.sigma * _normal_quantile(quantile)))

    def factors(self, quantiles: ArrayLike) -> np.ndarray:
        """Get the sensitivities at quantiles of the patients."""
        return np.array([self.factor(float(q)) for q in np.ravel(quantiles)])

    def describe(self) -> str:
        """Get the median and the 90 % range of the sensitivity as text."""
        return (
            f"{self.factor(0.5):.2g} [{self.factor(0.05):.2g}, {self.factor(0.95):.2g}]"
        )


def on_grid(t: np.ndarray, curves: list[tuple[np.ndarray, np.ndarray]]) -> np.ndarray:
    """Get the curves of the simulations of the grid on the common time points `t`.

    A factor whose simulation failed (no finite values, the scan of the grid
    flags it) is interpolated over `log10 f` between the factors which ran;
    the integrator fails at a few factors right after the lag of the
    dissolution of a dose (TODO.md).
    """
    rows = np.array(
        [
            np.interp(t, tc, yc)
            if np.size(tc) and np.all(np.isfinite(yc))
            else np.full(np.shape(t), np.nan)
            for tc, yc in curves
        ]
    )
    failed = ~np.all(np.isfinite(rows), axis=1)
    if failed.all():
        raise ValueError("No simulation of the grid of the sensitivity ran.")
    if failed.any():
        x = np.log10(np.asarray(FACTORS))
        for k in np.flatnonzero(failed):
            rows[k] = [
                np.interp(x[k], x[~failed], column) for column in rows[~failed].T
            ]
    return rows


def failed_factors(curves: list[tuple[np.ndarray, np.ndarray]]) -> list[float]:
    """Get the factors of the grid whose simulation failed, see `on_grid`."""
    return [
        factor
        for factor, (tc, yc) in zip(FACTORS, curves, strict=True)
        if not (np.size(tc) and np.all(np.isfinite(yc)))
    ]


def maximal_changes(
    t: np.ndarray, sld: np.ndarray, *, ends: ArrayLike | None = None
) -> np.ndarray:
    """Get the maximal change of the SLD [%] of every sensitivity of the grid.

    Args:
        t: the time points [week].
        sld: the change of the SLD [%] of the grid, one row per factor.
        ends: the last week of the treatment of every patient (Robinson2016
            Figure 3B gives it), the end of `t` for all without.

    Returns:
        The smallest change from the first assessment (or the end of a
        shorter treatment) to the end, per factor; one row per patient with
        `ends`.
    """

    def until(end: float) -> np.ndarray:
        window = (t >= min(FIRST_ASSESSMENT, end)) & (t <= end)
        if not window.any():
            window = t == t[np.argmin(np.abs(t - end))]
        return np.min(sld[:, window], axis=1)

    if ends is None:
        return until(float(t[-1]))
    return np.array([until(float(end)) for end in np.ravel(ends)])


def _inverse(changes: np.ndarray, values: np.ndarray) -> np.ndarray:
    """Get the sensitivity [log10] of maximal changes over one curve of the grid."""
    x = np.log10(np.asarray(FACTORS))
    # the change falls with the sensitivity: interpolate on the reversed grid,
    # where it rises; a flat end of the curve (a tumour gone) is cut
    order = np.argsort(changes)
    c, xs = changes[order], x[order]
    keep = np.concatenate([[True], np.diff(c) > 1e-9])
    c, xs = c[keep], xs[keep]
    inside = (values > c[0]) & (values < c[-1])
    result = np.full(values.shape, np.nan)
    result[inside] = np.interp(values[inside], c, xs)
    return result


def sensitivities(changes: np.ndarray, values: ArrayLike) -> np.ndarray:
    """Get the sensitivity [log10] of every maximal change, `NaN` for a censored one.

    Args:
        changes: the maximal change of the grid (`maximal_changes`), falling
            with the sensitivity; one row per patient for patients of
            different durations of the treatment.
        values: the maximal changes of the patients.
    """
    values = np.asarray(values, dtype=float)
    if changes.ndim == 1:
        return _inverse(changes, values)
    return np.array(
        [
            _inverse(row, np.array([value]))[0]
            for row, value in zip(changes, values, strict=True)
        ]
    )


def ranked(
    changes: np.ndarray, values: ArrayLike, selected: float = 1.0
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Get the patients by their rank: maximal changes, quantiles and sensitivities.

    The patient of rank `i` of `n` from the largest shrinkage is at the
    quantile `1 - s (i - 1/2)/n` of the sensitivity.

    Returns:
        The sorted maximal changes, the quantiles of their sensitivity and
        the sensitivities [log10] (`NaN` for a censored one).
    """
    values = np.asarray(values, dtype=float)
    order = np.argsort(values)
    n = values.size
    quantiles = 1.0 - selected * (np.arange(1, n + 1) - 0.5) / n
    rows = changes if changes.ndim == 1 else changes[order]
    return values[order], quantiles, sensitivities(rows, values[order])


def fit(
    changes: np.ndarray, values: ArrayLike, *, selected: float = 1.0
) -> Distribution:
    """Estimate the distribution of the sensitivity from the maximal changes of patients.

    Args:
        changes: the maximal change of the grid (`maximal_changes`), one row
            per patient for patients of different durations.
        values: the maximal changes of the patients of a waterfall.
        selected: the fraction of the trial the patients are, from the
            largest shrinkage (the responders of a trial: its response rate).

    Returns:
        The distribution.
    """
    values, quantiles, x = ranked(changes, values, selected)
    z = np.array([_normal_quantile(float(q)) for q in quantiles])
    known = np.isfinite(x)
    sigma, mu = np.polyfit(z[known], x[known], 1)
    return Distribution(
        mu=float(mu),
        sigma=float(sigma),
        patients=values.size,
        censored=int(values.size - known.sum()),
        selected=selected,
    )


def fit_pooled(
    waterfalls: Sequence[tuple[np.ndarray, ArrayLike, float]],
) -> Distribution:
    """Estimate one distribution of the sensitivity from several waterfalls.

    Every waterfall places its patients at the quantiles of its own ranks
    (`ranked`, with the fraction of its trial it is); the fit is the least
    squares of the sensitivities of all patients on their normal quantiles.

    Args:
        waterfalls: the maximal changes of the grid of every waterfall
            (`maximal_changes`), its maximal changes of the patients and the
            fraction of the trial its patients are.
    """
    z_all, x_all = [], []
    patients = censored = 0
    for changes, values, selected in waterfalls:
        values, quantiles, x = ranked(changes, values, selected)
        z_all.append(np.array([_normal_quantile(float(q)) for q in quantiles]))
        x_all.append(x)
        patients += values.size
        censored += int(np.sum(~np.isfinite(x)))
    z, x = np.concatenate(z_all), np.concatenate(x_all)
    known = np.isfinite(x)
    sigma, mu = np.polyfit(z[known], x[known], 1)
    return Distribution(
        mu=float(mu),
        sigma=float(sigma),
        patients=patients,
        censored=censored,
        selected=1.0,
    )


def response_rate(
    distribution: Distribution, changes: np.ndarray, *, threshold: float = -30.0
) -> float:
    """Get the fraction of the patients of a distribution with an objective response.

    The response is a maximal change of the SLD of at most `threshold`, of
    the `POPULATION` patients of the distribution (`population`).

    Args:
        distribution: the distribution of the sensitivity.
        changes: the maximal change of the grid (`maximal_changes`).
        threshold: the maximal change of a response [%].
    """
    maxima = population(distribution, np.asarray(changes)[:, None])[:, 0]
    return float(np.mean(maxima <= threshold))


def change_of(changes: np.ndarray, factors: ArrayLike) -> np.ndarray:
    """Get the maximal change of patients of given sensitivities over the grid."""
    x = np.log10(np.asarray(FACTORS))
    return np.interp(np.log10(np.asarray(factors, dtype=float)), x, changes)


def waterfall(
    distribution: Distribution, changes: np.ndarray, patients: int
) -> np.ndarray:
    """Get the predicted maximal change of the patients of a waterfall, the largest first.

    The patient of rank `i` from the largest shrinkage is at the quantile
    `1 - s (i - 1/2)/n` of the sensitivity (see `fit`); the bars of a
    waterfall are sorted from the largest change. With one row of `changes`
    per patient (the durations of their treatment) every sensitivity is
    combined with every duration, as if the two were independent, and the
    waterfall are the quantiles of all.
    """
    ranks = np.arange(1, patients + 1)
    quantiles = 1.0 - distribution.selected * (ranks - 0.5) / patients
    factors = distribution.factors(quantiles)
    if changes.ndim == 1:
        return change_of(changes, factors)[::-1]
    pooled = np.concatenate([change_of(row, factors) for row in changes])
    return np.quantile(pooled, (ranks - 0.5) / patients)[::-1]


def population(distribution: Distribution, grid: np.ndarray) -> np.ndarray:
    """Get a readout of the patients of a distribution over the time.

    Args:
        distribution: the distribution of the sensitivity.
        grid: the readout of the simulations of the grid, one row per factor,
            on common time points.

    Returns:
        The readout of `POPULATION` patients at the quantiles of the
        sensitivity, one row per patient, interpolated over `log10 f`
        between the rows of the grid (clamped to the grid).
    """
    x = np.log10(np.asarray(FACTORS))
    quantiles = (np.arange(1, POPULATION + 1) - 0.5) / POPULATION
    xp = np.clip(np.log10(distribution.factors(quantiles)), x[0], x[-1])
    index = np.clip(np.searchsorted(x, xp) - 1, 0, x.size - 2)
    weight = (xp - x[index]) / (x[index + 1] - x[index])
    return (1.0 - weight)[:, None] * grid[index] + weight[:, None] * grid[index + 1]


#: the progression of RECIST: the SLD at least 20 % above its smallest value
#: on the treatment, the baseline included [%]
PROGRESSION = 20.0


def progression_free(
    patients: np.ndarray, *, threshold: float = PROGRESSION
) -> np.ndarray:
    """Get the fraction of the patients without a progression of the tumour over the time.

    A patient progresses at the first time its SLD is `threshold` percent
    above the smallest SLD before (the baseline included), the progression
    of the target lesions of RECIST 1.1. New lesions and deaths, the other
    events of the progression-free survival, are not in the model, so the
    fraction is an upper bound of the progression-free survival.

    Args:
        patients: the change of the SLD [%] of the patients over the time, one
            row per patient (`population`).
        threshold: the increase over the smallest SLD of a progression [%].

    Returns:
        The fraction of the patients without a progression at every time
        point.
    """
    ratio = 1.0 + patients / 100.0
    nadir = np.minimum.accumulate(np.minimum(ratio, 1.0), axis=1)
    progressed = np.maximum.accumulate(
        ratio >= nadir * (1.0 + threshold / 100.0), axis=1
    )
    return 1.0 - progressed.mean(axis=0)


def patient_curves(
    changes: np.ndarray, values: ArrayLike, grid: np.ndarray
) -> np.ndarray:
    """Get a readout of the patients of a waterfall from the sensitivity of each.

    Every patient takes the sensitivity of its own maximal change
    (`sensitivities`); a patient beyond the grid takes the factor of its end.

    Args:
        changes: the maximal change of the grid, one row per patient
            (`maximal_changes` with the ends of their treatment).
        values: the maximal changes of the patients.
        grid: the readout of the grid, one row per factor.

    Returns:
        The readout of every patient, one row per patient, interpolated over
        `log10 f` between the rows of the grid.
    """
    values = np.asarray(values, dtype=float)
    x = np.log10(np.asarray(FACTORS))
    xp = sensitivities(changes, values)
    beyond = ~np.isfinite(xp)
    # a change beyond the smallest of its row is a tumour more sensitive than
    # the grid, else less
    shrunk = values <= changes.min(axis=1)
    xp[beyond & shrunk] = x[-1]
    xp[beyond & ~shrunk] = x[0]
    index = np.clip(np.searchsorted(x, xp) - 1, 0, x.size - 2)
    weight = np.clip((xp - x[index]) / (x[index + 1] - x[index]), 0.0, 1.0)
    return (1.0 - weight)[:, None] * grid[index] + weight[:, None] * grid[index + 1]


def on_treatment_median(
    t: np.ndarray, patients: np.ndarray, ends: ArrayLike, *, minimum: int = 10
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Get the median of the patients still on the treatment over the time.

    The median of a trial over the patients who are still treated, which
    leans to the responders as the others leave (Robinson2016 Figure 2A).

    Args:
        t: the time points [week].
        patients: the readout of the patients, one row per patient.
        ends: the last week of the treatment of every patient.
        minimum: the fewest patients of a median.

    Returns:
        The time points, the medians and the numbers of the patients.
    """
    ends = np.asarray(ends, dtype=float)
    counts = np.array([(ends >= week).sum() for week in t])
    shown = counts >= minimum
    medians = np.array(
        [np.median(patients[ends >= week, k]) for k, week in enumerate(t) if shown[k]]
    )
    return t[shown], medians, counts[shown]


def with_other_events(
    free: np.ndarray, months: np.ndarray, hazard: float
) -> np.ndarray:
    """Get the progression-free fraction with the events the model does not describe.

    New lesions, the progression of non-target lesions and deaths are an
    empirical constant hazard on top of the progression of the target
    lesions (`progression_free`).

    Args:
        free: the fraction without a progression of the target lesions.
        months: the time points [month].
        hazard: the hazard of the other events [1/month].
    """
    return free * np.exp(-hazard * months)


def fit_hazard(
    months: np.ndarray,
    free: np.ndarray,
    data_months: ArrayLike,
    data_free: ArrayLike,
) -> float:
    """Get the hazard of the other events which fits a Kaplan-Meier curve best (least squares).

    Args:
        months: the time points of the prediction [month].
        free: the fraction without a progression of the target lesions.
        data_months: the time points of the curve [month].
        data_free: the progression-free fraction of the curve.

    Returns:
        The hazard [1/month].
    """
    tm = np.asarray(data_months, dtype=float)
    observed = np.asarray(data_free, dtype=float)
    target = np.interp(tm, months, free)

    def cost(hazard: float) -> float:
        return float(np.sum((target * np.exp(-hazard * tm) - observed) ** 2))

    result = minimize_scalar(cost, bounds=(0.0, 2.0), method="bounded")
    return float(result.x)


def hazard_of_median(months: np.ndarray, free: np.ndarray, median: float) -> float:
    """Get the hazard of the other events which gives a median progression-free survival [1/month]."""
    remaining = float(np.interp(median, months, free))
    return max(float(np.log(2.0 * remaining) / median), 0.0)
