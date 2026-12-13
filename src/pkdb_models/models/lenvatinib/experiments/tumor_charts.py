"""The panels of the tumour response: spider plots, waterfalls and summaries.

The study experiments of the tumour (Finn2024, Ikeda2017, Yamashita2020,
Hayato2018, NCT00784303, NCT02702388) and the figures of the manuscript draw
the data of single patients with these functions, so that a study and the
manuscript show them alike; the simulations come from the caller.
"""

import re
from collections.abc import Sequence

import numpy as np
import pandas as pd
from sbmlsim.plot.chart import ChartPlot

#: the colors of the response of all figures: greens for a response, grey
#: for stable disease, red for progression, without the blue of thyroid
#: cancer and the orange of hepatocellular carcinoma
RESPONSE_DARK = "#1b7837"
RESPONSE_LIGHT = "#7fbf7b"
STABLE = "#8c8c8c"
PROGRESSION = "#d6604d"
#: the colors of the best overall response
RESPONSE_COLORS: dict[str, str] = {
    "complete response": RESPONSE_DARK,
    "partial response": RESPONSE_LIGHT,
    "stable disease": STABLE,
    "progressive disease": PROGRESSION,
    "not evaluable": "#d9d9d9",
}
#: the groups of the best response of the tables, by their full names
RESPONSE_GROUPS: dict[str, str] = {
    "CR": "complete response",
    "PR": "partial response",
    "SD": "stable disease",
    "PD": "progressive disease",
    "NE": "not evaluable",
}
#: the color of the data of single patients
PATIENT_COLOR = "#9e9e9e"
#: the categories of the maximal change of the SLD of the manuscript, one
#: definition for every trial: the thresholds of RECIST 1.1 and mRECIST on
#: the target lesions alone (no non-target or new lesions), from the
#: smallest change: the label of the legend, the upper bound [%] and the color
CHANGE_CATEGORIES: tuple[tuple[str, float, str], ...] = (
    ("disappeared, -100 %", -100.0, RESPONSE_DARK),
    ("response, <= -30 %", -30.0, RESPONSE_LIGHT),
    ("stable", 20.0, STABLE),
    ("progression, >= +20 %", np.inf, PROGRESSION),
)


def change_colors(values: np.ndarray) -> list[str]:
    """Get the color of the category of the maximal change of every patient (`CHANGE_CATEGORIES`)."""
    colors: list[str] = []
    for value in values:
        if value <= -100.0:
            colors.append(CHANGE_CATEGORIES[0][2])
        elif value <= -30.0:
            colors.append(CHANGE_CATEGORIES[1][2])
        elif value < 20.0:
            colors.append(CHANGE_CATEGORIES[2][2])
        else:
            colors.append(CHANGE_CATEGORIES[3][2])
    return colors


_RESPONSE = "|".join(RESPONSE_COLORS)


def responses_of_comment(comment: str) -> list[str]:
    """Get the best overall response of every patient of a bar of a waterfall.

    A bar of one patient names it as `best overall response <response>`, a bar
    of several patients by their bars, `bars 66, 67 (partial response); 73
    (complete response)` (Yamashita2020). A bar without it gives no response.
    """
    single = re.search(rf"best overall response ({_RESPONSE})", comment)
    if single:
        return [single.group(1)]
    responses: list[str] = []
    for bars, response in re.findall(rf"((?:\d+(?:, )?)+) \(({_RESPONSE})\)", comment):
        responses += [response] * len(re.findall(r"\d+", bars))
    return responses


def waterfall_values(
    df: pd.DataFrame, responses: Sequence[str | None]
) -> tuple[np.ndarray, list[str]]:
    """Get the maximal change of every patient of a waterfall and its color.

    A row with a count of several patients of the same bar height is
    repeated; `responses` are the best responses of the rows, `None` for a
    row without one (gray).
    """
    counts = df["count"].fillna(1).astype(int).to_numpy()
    values = np.repeat(df["mean"].to_numpy(dtype=float), counts)
    colors: list[str] = []
    for count, response in zip(counts, responses, strict=True):
        colors += [RESPONSE_COLORS.get(str(response), "tab:gray")] * count
    return values, colors


def waterfall_of_comments(df: pd.DataFrame) -> tuple[np.ndarray, list[str]]:
    """Get a waterfall whose rows give the best response in their comments."""
    counts = df["count"].fillna(1).astype(int).to_numpy()
    values = np.repeat(df["mean"].to_numpy(dtype=float), counts)
    colors: list[str] = []
    for count, comment in zip(counts, df["comments"].astype(str), strict=True):
        responses: Sequence[str | None] = responses_of_comment(comment)
        if len(responses) != count:
            responses = [None] * count
        colors += [RESPONSE_COLORS.get(str(r), "tab:gray") for r in responses]
    return values, colors


def waterfall(plot: ChartPlot, values: np.ndarray, colors: Sequence[str]) -> float:
    """Draw the maximal changes of the patients as bars sorted from the largest.

    Returns:
        The number of the patients, the end of the axis of the bars.
    """
    order = np.argsort(-values)
    x = np.arange(1, values.size + 1, dtype=float)
    sorted_colors = [colors[i] for i in order]
    for color in dict.fromkeys(sorted_colors):
        mask = np.array([c == color for c in sorted_colors])
        plot.bar(
            x[mask],
            values[order][mask],
            bar_width=0.85,
            fill=color,
            edge_color=color,
            edge_width=0.3,
        )
    plot.rule(0.0, color="grey", line="dotted", width=1.0)
    return float(values.size + 1)


def change_waterfall(plot: ChartPlot, values: np.ndarray, *, labels: bool) -> float:
    """Draw a waterfall in the colors of the categories of the change (`CHANGE_CATEGORIES`).

    With `labels` the legend names every category from the largest change,
    by a bar of no height of each, those without patients included.
    """
    if labels:
        for label, _, color in reversed(CHANGE_CATEGORIES):
            plot.bar(
                [0.0], [0.0], bar_width=0.85, fill=color, edge_width=0.0, label=label
            )
    return waterfall(plot, values, change_colors(values))


def spider(
    plot: ChartPlot,
    df: pd.DataFrame,
    *,
    label: str | None = None,
    legend: str | None = None,
) -> None:
    """Draw the change of the tumour of every patient over the weeks.

    The first patient carries the `label` and the legend group `legend`, the
    one entry of all.
    """
    for k, (_, rows) in enumerate(df.groupby("individual")):
        rows = rows.sort_values("time")
        plot.curve(
            rows["time"].to_numpy(dtype=float),
            rows["value"].to_numpy(dtype=float),
            color=PATIENT_COLOR,
            width=0.6,
            opacity=0.6,
            label=label if k == 0 else None,
            legend=legend if k == 0 else None,
        )
    plot.rule(0.0, color="grey", line="dotted", width=1.0)


def binned_mean_sd(
    df: pd.DataFrame, *, step: float = 8.0, min_count: int = 5
) -> pd.DataFrame:
    """Get the mean and the SD of the patients of a spider plot per assessment.

    The assessments are every `step` weeks; a digitized time is assigned to
    the nearest assessment, and an assessment with less than `min_count`
    patients is left out.

    Returns:
        The columns `time`, `mean`, `sd` and `count`.
    """
    week = (df["time"].astype(float) / step).round() * step
    groups = df.assign(week=week).groupby("week")["value"]
    summary = pd.DataFrame(
        {"mean": groups.mean(), "sd": groups.std(), "count": groups.count()}
    )
    summary = summary[summary["count"] >= min_count].reset_index()
    return summary.rename(columns={"week": "time"}).fillna({"sd": 0.0})


def mean_sd(
    plot: ChartPlot,
    summary: pd.DataFrame,
    *,
    label: str | None = None,
    legend: str | None = None,
) -> None:
    """Draw the means of the patients with their SD as white squares (legend group `legend`)."""
    sd = summary["sd"].to_numpy(dtype=float)
    plot.curve(
        summary["time"].to_numpy(dtype=float),
        summary["mean"].to_numpy(dtype=float),
        yerr=(sd, sd),
        error_cap=3.0,
        error_width=1.2,
        line="none",
        marker="square",
        size=6.0,
        color="black",
        marker_fill="white",
        marker_edge="black",
        label=label,
        legend=legend,
    )


def summary_point(
    plot: ChartPlot,
    x: float,
    center: float,
    sd: float,
    *,
    label: str | None = None,
) -> None:
    """Draw a median or mean of patients with their SD as a square with a bar."""
    plot.curve(
        [x],
        [center],
        yerr=([min(sd, center)], [sd]),
        error_cap=4.0,
        error_width=1.0,
        line="none",
        marker="square",
        size=8.0,
        color="tab:gray",
        marker_edge="black",
        label=label,
    )
