"""Red-star overlay trace for highlighted papers in plots."""

import pandas as pd
import numpy as np
import plotly.graph_objects as go

from src.plotting.highlight_label import highlight_legend_label

HIGHLIGHT_MARKER_SIZE = 22
HIGHLIGHT_LABEL_FONT_SIZE = 16
# Set by scripts/diff_csv_rows.py: paper number (matches the PR comment list) and new/changed.
NUMBER_COL = "Highlight #"
STATUS_COL = "Highlight Status"


def is_highlight_trace(trace: go.Scatter) -> bool:
    """True when trace is a red-star highlight overlay."""
    marker = getattr(trace, "marker", None)
    if marker is None:
        return False
    mode = getattr(trace, "mode", None)
    return (
        mode in ("markers", "markers+text")
        and getattr(marker, "symbol", None) in ("star", "star-open")
        and getattr(marker, "color", None) == "red"
    )


def _trace_axis_values(values) -> list[float]:
    if values is None:
        return []
    parsed: list[float] = []
    for value in list(values):
        try:
            parsed.append(float(value))
        except (TypeError, ValueError):
            continue
    return parsed


def _axis_data_bounds(fig: go.Figure) -> tuple[list[float], list[float]]:
    x_values: list[float] = []
    y_values: list[float] = []
    for trace in fig.data:
        x_values.extend(_trace_axis_values(getattr(trace, "x", None)))
        y_values.extend(_trace_axis_values(getattr(trace, "y", None)))
    return x_values, y_values


def _normalized_axis_fraction(
    value: float,
    bounds: list[float],
    log_scale: bool,
) -> float:
    if not bounds:
        return 0.5
    low = min(bounds)
    high = max(bounds)
    if high == low:
        return 0.5
    if log_scale and low > 0 and high > 0 and value > 0:
        low_log = np.log10(low)
        high_log = np.log10(high)
        if high_log == low_log:
            return 0.5
        return (np.log10(value) - low_log) / (high_log - low_log)
    return (value - low) / (high - low)


_LABEL_POSITIONS = (
    "top center", "bottom center", "middle right", "middle left",
    "top right", "top left", "bottom right", "bottom left",
)


def _star_pixels(fig: go.Figure, plot_width: float, plot_height: float) -> list:
    """Estimated (x, y) pixel position of each highlight star, None when off the axis."""
    xaxis, yaxis = fig.layout.xaxis, fig.layout.yaxis
    categories = [str(c) for c in xaxis.categoryarray or []] if xaxis.type == "category" else None
    x_bounds, y_bounds = _axis_data_bounds(fig)
    if categories is not None:
        # Plotly appends x values missing from categoryarray as extra categories
        # (e.g. the timeline's size reference) and pads the axis by half a step.
        extra = {str(v) for t in fig.data for v in (t.x if t.x is not None else [])} - set(categories)
        x_bounds = [-0.5, len(categories) + len(extra) - 0.5]
    elif xaxis.range is not None:
        x_bounds = list(xaxis.range)
    points = []
    for trace in fig.data:
        if not is_highlight_trace(trace):
            continue
        x = trace.x[0]
        if categories is not None:
            if str(x) not in categories:
                points.append(None)
                continue
            x = categories.index(str(x))
        points.append((
            _normalized_axis_fraction(float(x), x_bounds, False) * plot_width,
            _normalized_axis_fraction(float(trace.y[0]), y_bounds, yaxis.type == "log") * plot_height,
        ))
    return points


def _label_box(x: float, y: float, text: str, position: str) -> tuple[float, float, float, float]:
    """Pixel box (x0, y0, x1, y1) of a label drawn at `position` around a star at (x, y)."""
    width = len(text) * 0.45 * HIGHLIGHT_LABEL_FONT_SIZE  # digits, commas and spaces are narrow
    height = 1.2 * HIGHLIGHT_LABEL_FONT_SIZE
    gap = HIGHLIGHT_MARKER_SIZE / 2 + 2
    vertical, horizontal = position.split()
    cx = x + {"left": -(gap + width / 2), "center": 0.0, "right": gap + width / 2}[horizontal]
    cy = y + {"top": gap + height / 2, "middle": 0.0, "bottom": -(gap + height / 2)}[vertical]
    return (cx - width / 2, cy - height / 2, cx + width / 2, cy + height / 2)


def _overlap(a: tuple, b: tuple) -> float:
    return max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1]))


def place_highlight_labels(fig: go.Figure, plot_width: float, plot_height: float) -> None:
    """
    Put each highlight label on the side of its star that covers the fewest other
    stars and labels (and stays inside the plot), longest labels first.

    shortcut: star pixels are estimated from data bounds and an estimated plot size,
    not the rendered layout; upgrade to Kaleido's full figure if labels still collide.
    """
    traces = [t for t in fig.data if is_highlight_trace(t)]
    placed = [(t, p) for t, p in zip(traces, _star_pixels(fig, plot_width, plot_height)) if p]
    r = HIGHLIGHT_MARKER_SIZE / 2
    stars = [(x - r, y - r, x + r, y + r) for _, (x, y) in placed]
    plot_area = (-r, -r, plot_width + r, plot_height + r)  # labels may poke into the margins a bit
    labels: list[tuple] = []
    for trace, (x, y) in sorted(placed, key=lambda tp: -len(tp[0].text[0])):
        text = trace.text[0]

        def cost(position: str) -> float:
            box = _label_box(x, y, text, position)
            outside = (box[2] - box[0]) * (box[3] - box[1]) - _overlap(box, plot_area)
            return sum(_overlap(box, o) for o in stars + labels) + outside

        best = min(_LABEL_POSITIONS, key=cost)  # ties keep the earlier, preferred position
        trace.textposition = best
        labels.append(_label_box(x, y, text, best))


def add_highlight_trace(
    fig: go.Figure,
    df_highlight: pd.DataFrame,
    x_col: str,
    y_col: str,
    hover_cols: list[str],
    hovertemplate: str | None,
) -> None:
    """
    Append red-star scatter trace(s) for highlighted rows.

    Each star is labelled with its paper number (or First Author et al. when the
    rows carry no number); stars on the same point share one trace and label.
    A filled star marks a new paper, a hollow one a paper whose existing rows changed.

    Args:
        fig: Plotly figure to annotate.
        df_highlight: Rows to highlight (must include x_col and y_col).
        x_col: Column name for x coordinates.
        y_col: Column name for y coordinates.
        hover_cols: Columns for hover text (index 0) and customdata (index 1) when present.
        hovertemplate: Optional Plotly hover template.
    """
    if df_highlight is None or df_highlight.empty:
        return

    plot_df = df_highlight.dropna(subset=[x_col, y_col])
    if plot_df.empty:
        return

    text_col = hover_cols[0] if len(hover_cols) > 0 else None
    custom_col = hover_cols[1] if len(hover_cols) > 1 else None

    for _, group in plot_df.groupby([x_col, y_col], sort=False):
        row = group.iloc[0]
        hover_text = None
        if text_col and text_col in row.index:
            hover_text = [row[text_col]]
        customdata = None
        if custom_col and custom_col in row.index:
            customdata = [row[custom_col]]

        numbers = group[NUMBER_COL].dropna() if NUMBER_COL in group else []
        if len(numbers):
            text = ", ".join(str(n) for n in sorted({int(n) for n in numbers}))
        else:
            text = ", ".join(dict.fromkeys(highlight_legend_label(r) for _, r in group.iterrows()))
        changed_only = STATUS_COL in group and (group[STATUS_COL] == "changed").all()

        label = highlight_legend_label(row)
        resolved_hovertemplate = hovertemplate
        if hovertemplate and hover_text and "%{text}" in hovertemplate:
            resolved_hovertemplate = hovertemplate.replace("%{text}", "%{hovertext}")

        fig.add_trace(
            go.Scatter(
                x=[row[x_col]],
                y=[row[y_col]],
                mode="markers+text",
                name=label,
                showlegend=False,
                marker=dict(
                    symbol="star-open" if changed_only else "star",
                    color="red",
                    size=HIGHLIGHT_MARKER_SIZE,
                    line=dict(color="red" if changed_only else "black", width=3 if changed_only else 1),
                ),
                text=[text],
                textposition="top center",  # place_highlight_labels picks the final side
                textfont=dict(size=HIGHLIGHT_LABEL_FONT_SIZE, color="black"),
                cliponaxis=False,
                hovertext=hover_text,
                customdata=customdata,
                hovertemplate=resolved_hovertemplate,
                legendrank=1000,
            )
        )
