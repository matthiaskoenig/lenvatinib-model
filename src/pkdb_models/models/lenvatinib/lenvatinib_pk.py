"""Pharmacokinetic parameters of the lenvatinib scans.

The parameters are the non-compartmental analysis of `pkpdutils`, named like
the variables of its `NCAResult` (e.g. `auc_inf_obs`, `cmax`, `thalf`,
`lambda_z`, `cl_f`, `vz_f`), with the unit of every parameter in
`<name>_unit`. Lenvatinib is analysed in plasma with its oral dose, its
metabolite M2 without a dose, i.e., without clearance and volume. The
concentrations below `LLOQ_FRACTION` of the maximum are below the limit of
quantification, so that the noise of the integrator is not the terminal phase.

`nca_single_dose` analyses the profile of one simulation of a single oral
dose, over the whole profile or until the window of a reported `auc_end`
(`experiments/misc/pk_parameters.py`).

A scan has one dimension, the scanned parameter; a run over the draws of the
fitted parameters (`run_simulation pkdb_models.models.lenvatinib --uncertainty`)
adds the dimension of the draws. The parameters are calculated for every point
of every dimension, a row per point with its position along each dimension
(the columns `point` and, with draws, `draw`), see `summarize`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np
import pandas as pd
from pkpdsim.pk import nca_frame, scan_nca
from pkpdutils import Dose, NCAResult, Route, Timecourse, nca_single
from sbmlsim import Q
from sbmlsim.result import ScanResult
from sbmlsim.result.scan import scan_dimensions, start_values
from sbmlsim.units import Quantity

if TYPE_CHECKING:
    from pkdb_models.models.lenvatinib.experiments.base_experiment import (
        LenvatinibSimulationExperiment,
    )

#: oral dose of the scans
DOSE = "PODOSE_lvn"
#: the analytes -> their concentration and whether the dose is theirs
ANALYTES: dict[str, tuple[str, bool]] = {
    "lvn": ("Carm_lvn", True),
    "lvn_m2": ("Carm_lvn_m2", False),
}
#: the limit of quantification relative to the maximal concentration
LLOQ_FRACTION = 1e-4


def nca_single_dose(
    time: np.ndarray,
    concentration: np.ndarray,
    dose: Quantity,
    time_unit: str,
    unit: str,
    until: Quantity | None = None,
) -> NCAResult:
    """Analyse the plasma profile of a single oral dose of lenvatinib.

    Args:
        time: the time of the profile, in `time_unit`.
        concentration: the concentration of lenvatinib in plasma, in `unit`.
        dose: the oral dose, in an amount or a mass unit; the parameters which
            need the dose (`cl_f`, `vz_f`) come in the unit of the
            concentration, so an amount for a concentration in mM.
        time_unit: the unit of the time.
        unit: the unit of the concentration.
        until: the end of the analysed profile, e.g. the window of a reported
            `auc_end` (`auc_last` of the result); the whole profile without it.

    Returns:
        The result of the analysis.
    """
    if until is not None:
        keep = time <= until.to(time_unit).magnitude
        time, concentration = time[keep], concentration[keep]
    # the integrator writes the time of a dose twice, before and after it: the
    # analysis takes the state after it
    last = np.unique(time[::-1], return_index=True)[1]
    keep = len(time) - 1 - last
    time, concentration = time[keep], concentration[keep]
    cmax = float(np.max(concentration))
    timecourse = Timecourse(
        time=time,
        value=concentration,
        time_unit=time_unit,
        unit=unit,
        lloq=LLOQ_FRACTION * cmax if cmax > 0 else None,
        dose=Dose(amount=dose.magnitude, unit=f"{dose.units:~}", route=Route.ORAL),
        substance="lenvatinib",
    )
    return nca_single(timecourse)


def _point_dimension(res: ScanResult, across: str | None) -> str:
    """Get the dimension of the scan besides the draws `across`.

    Raises:
        ValueError: if the scan has not one dimension besides the draws.
    """
    dims = scan_dimensions(res, across)
    if len(dims) != 1:
        raise ValueError(
            f"A scan of one dimension is required, not of {dims} (draws: {across})."
        )
    return dims[0]


def calculate_lenvatinib_pk(
    experiment: LenvatinibSimulationExperiment,
    res: ScanResult,
    across: str | None = None,
) -> pd.DataFrame:
    """Calculate the pharmacokinetic parameters of every simulation of a scan.

    The non-compartmental analysis of all simulations at once per analyte
    (`pkpdsim.pk.scan_nca`); lenvatinib with its dose, in the substance unit of
    the concentration which `cl_f` and `vz_f` require, the metabolite without a
    dose.

    Args:
        experiment: experiment of the scan, for the molecular weight.
        res: result of the scan, a scan of the oral dose.
        across: the dimension of the draws of the fitted parameters, `None`
            for a scan without draws.

    Returns:
        One row per simulation of the scan and analyte, with its position
        (`point`, and `draw` with draws).
    """
    point = _point_dimension(res, across)
    dose_mass = Q(start_values(res, DOSE).values, res.units[DOSE])
    frames = []
    for substance, (concentration, with_dose) in ANALYTES.items():
        result = scan_nca(
            res,
            concentration,
            dose=(dose_mass / experiment.Mr["lvn"]).to("mmole") if with_dose else None,
            route=Route.ORAL if with_dose else None,
            substance=substance,
            lloq_fraction=LLOQ_FRACTION,
        )
        df = nca_frame(result).drop(columns="nca_flags")
        df.insert(len(res.dims), "substance", substance)
        frames.append(df)
    names = {point: "point", **({across: "draw"} if across is not None else {})}
    return pd.concat(frames, ignore_index=True).rename(columns=names)


def summarize(
    df: pd.DataFrame, key: str, quantiles: tuple[float, float]
) -> pd.DataFrame:
    """Get the median and the quantiles of a parameter over the draws of every point.

    Args:
        df: the parameters with the columns `point` and `draw`.
        key: the parameter.
        quantiles: the lower and the upper quantile.

    Returns:
        One row per point (the index), the columns `lower`, `median`, `upper`.
    """
    low, high = quantiles
    grouped = df.groupby("point")[key]
    return pd.DataFrame(
        {
            "lower": grouped.quantile(low),
            "median": grouped.median(),
            "upper": grouped.quantile(high),
        }
    ).astype(np.float64)
