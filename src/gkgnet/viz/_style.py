"""House style of the static figures: palette and small helpers.

The palette is shared with the sister packages of the Complex Systems Intelligence group
(fuzzyclust, graphclust, hatvis, nocad, spmviz, mvtsa, visibgraph, eqdisco): Pannon blue for
structure, the colour-blind-safe Okabe--Ito colours for categories, and -- specific to
``gkgnet`` -- the official SDG colours for goals (fills and nodes) with darker variants for thin
lines on white.
"""
from __future__ import annotations

import matplotlib.colors as mcolors
from matplotlib import pyplot as plt

from ..lens import SDG_COLORS, SDG_LINE_COLORS, SDG_NAMES

__all__ = ["OKABE_ITO", "CATEGORICAL", "BRAND", "NAVY", "INK", "GRAY", "LIGHT", "PAPER", "VERM",
           "REGION_COLORS", "BRAND_SEQ", "DIVERGING", "SDG_COLORS", "SDG_LINE_COLORS", "sdg_label",
           "ax_or_new", "despine", "finish"]

OKABE_ITO = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#F0E442"]
EXTRA = ["#1B9E9E", "#8C6BB1", "#B2742F", "#5A8F29", "#C2185B", "#3B6FB6", "#E07B91", "#6E7F80", "#9C7A00"]
CATEGORICAL = OKABE_ITO + EXTRA
BRAND = "#285780"
NAVY = "#14304A"
INK = "#1F2A36"
GRAY = "#6B7785"
LIGHT = "#D9DEE4"
PAPER = "#F4F6F8"
VERM = "#D55E00"

#: Colours of the case-study units (Hungary in Pannon blue, the V4 in ochre, the EU27 and the
#: world in greys), validated as a set for colour-vision deficiency on white.
REGION_COLORS = {"HU": BRAND, "V4": "#9C6B1F", "EU27": "#8F8F8F", "WORLD": "#4D4D4D"}

#: Sequential map (one hue, white to navy) and diverging map (vermilion - white - blue).
BRAND_SEQ = mcolors.LinearSegmentedColormap.from_list("gkgnet_seq", ["#FFFFFF", "#CFE3F3", "#7FB2DA", BRAND, NAVY])
DIVERGING = mcolors.LinearSegmentedColormap.from_list("gkgnet_div", ["#B5480A", VERM, "#F3E6DC", "#FFFFFF",
                                                                     "#DCE7F2", "#0072B2", "#08467A"])


def sdg_label(g, width: int = 0) -> str:
    """``"6 Clean water and sanitation"``, shortened with an ellipsis to ``width`` characters."""
    s = f"{g} {SDG_NAMES.get(int(g), '')}"
    return s if not width or len(s) <= width else s[: width - 1] + "…"


def ax_or_new(ax=None, figsize=(7.0, 3.2)):
    """Return ``ax`` or a new Axes of the given size."""
    if ax is None:
        _, ax = plt.subplots(figsize=figsize)
    return ax


def despine(ax, keep=("left", "bottom")):
    """Hide the spines not listed in ``keep`` and use a recessive grey for the others."""
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(s in keep)
        ax.spines[s].set_color("#9A9A9A")
        ax.spines[s].set_linewidth(0.6)
    ax.tick_params(colors="#5A5A5A", labelsize=8)
    return ax


def finish(ax, title=None, grid: str | None = "y"):
    """Common finish: light grid on one axis, left-aligned title, recessive spines."""
    despine(ax)
    if grid:
        ax.grid(axis=grid, color="#E6E6E6", lw=0.6)
        ax.set_axisbelow(True)
    if title:
        ax.set_title(title, loc="left", fontsize=10, color=INK)
    return ax
