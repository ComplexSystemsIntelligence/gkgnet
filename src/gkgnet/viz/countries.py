"""Views of country profiles and of the multilayer country network."""
from __future__ import annotations

import numpy as np
import pandas as pd

from ._style import BRAND, BRAND_SEQ, CATEGORICAL, GRAY, INK, REGION_COLORS, ax_or_new, finish, sdg_label

__all__ = ["plot_relative_attention", "plot_similar_units", "plot_layer_overlap", "plot_participation"]


def plot_relative_attention(R: pd.DataFrame, units, ax=None, colors: dict | None = None,
                            title: str | None = None, groups=None):
    """Grouped bars of the relative attention index on a log2 scale.

    Parameters
    ----------
    R : DataFrame
        Unit x goal table of :func:`gkgnet.multilayer.relative_attention`.
    units : list of str
        Units to compare (bars in this order).
    colors : dict, optional
        Unit -> colour; defaults to the case-study colours.

    Returns
    -------
    matplotlib.axes.Axes
    """
    goals = list(groups) if groups is not None else list(R.columns)
    colors = {**REGION_COLORS, **(colors or {})}
    ax = ax_or_new(ax, (6.4, 5.4))
    h = 0.8 / len(units)
    for i, u in enumerate(units):
        ax.barh(np.arange(len(goals)) + i * h, np.log2(R.loc[u, goals].astype(float)), height=h,
                color=colors.get(u, CATEGORICAL[i % len(CATEGORICAL)]), label=u)
    ax.axvline(0, color=INK, lw=0.7)
    ax.set_yticks(np.arange(len(goals)) + 0.4 - h / 2, [sdg_label(g, 30) for g in goals], fontsize=7.5)
    ax.invert_yaxis()
    ax.set_xlabel("log2 relative attention (share in unit / share in reference)", fontsize=8)
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    finish(ax, title, grid="x")
    return ax


def plot_similar_units(sim: pd.DataFrame, unit: str, top: int = 10, ax=None, names: dict | None = None,
                       title: str | None = None):
    """The ``top`` units whose goal profiles are most similar to ``unit``."""
    s = sim.loc[unit].drop(unit).nlargest(top)[::-1]
    labels = [names.get(c, c) if names else c for c in s.index]
    ax = ax_or_new(ax, (4.2, 3.4))
    ax.barh(labels, s.values, color=BRAND, height=0.62)
    for y, v in enumerate(s.values):
        ax.text(v + 0.005, y, f"{v:.2f}", va="center", fontsize=7, color=INK)
    ax.set_xlim(min(0.0, float(s.min()) - 0.05), 1.05)
    ax.set_xlabel("centred cosine similarity of goal profiles", fontsize=8)
    finish(ax, title, grid="x")
    return ax


def plot_layer_overlap(O: pd.DataFrame, labels=None, ax=None, title: str | None = None, vmin: float = 0.5):
    """Layer x layer overlap matrix (:func:`gkgnet.multilayer.layer_overlap`)."""
    n = O.shape[0]
    labels = labels or [("all" if k == 0 else f"SDG {k}") for k in O.index]
    ax = ax_or_new(ax, (3.8, 3.3))
    im = ax.imshow(O.values, cmap=BRAND_SEQ, vmin=vmin, vmax=1)
    ax.set_xticks(range(n), labels, fontsize=7.5)
    ax.set_yticks(range(n), labels, fontsize=7.5)
    for i in range(n):
        for j in range(n):
            v = O.values[i, j]
            ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=7,
                    color="white" if v > vmin + 0.65 * (1 - vmin) else INK)
    ax.figure.colorbar(im, ax=ax, fraction=0.046, pad=0.04).ax.tick_params(labelsize=7)
    finish(ax, title, grid=None)
    return ax


def plot_participation(P: pd.Series, highlight=("HU",), ax=None, title: str | None = None, bins: int = 30):
    """Histogram of the multiplex participation coefficients with selected countries marked."""
    ax = ax_or_new(ax, (4.6, 2.8))
    vals = P.dropna()
    lo = float(np.floor(20 * vals.quantile(0.05)) / 20)
    ax.hist(vals.clip(lower=lo), bins=np.linspace(lo, 1, bins + 1), color="#B9C7D6", edgecolor="white", lw=0.5)
    for k, c in enumerate(highlight):
        if c in vals.index:
            col = REGION_COLORS.get(c, CATEGORICAL[(k + 1) % len(CATEGORICAL)])
            ax.axvline(vals[c], color=col, lw=1.2)
            ax.text(lo + 0.02 * (1 - lo), 0.95 - 0.1 * k, f"{c}: {vals[c]:.3f}", transform=ax.get_xaxis_transform(),
                    va="top", fontsize=7.5, color=col)
    below = int((vals < lo).sum())
    if below:
        ax.text(0.02, 0.95 - 0.1 * len(highlight), f"{below} countries below {lo:.2f} (first bar)",
                transform=ax.transAxes, va="top", fontsize=7, color=GRAY)
    ax.set_xlabel("participation coefficient", fontsize=8)
    ax.set_ylabel("countries", fontsize=8)
    ax.tick_params(axis="x", colors=GRAY)
    finish(ax, title)
    return ax
