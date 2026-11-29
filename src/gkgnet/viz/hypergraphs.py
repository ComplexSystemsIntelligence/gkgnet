"""Views of goal combinations: set sizes, frequent and closed itemsets, higher-order gain."""
from __future__ import annotations

import numpy as np
import pandas as pd

from ._style import BRAND, INK, SDG_LINE_COLORS, ax_or_new, finish

__all__ = ["plot_set_sizes", "plot_itemsets", "plot_higher_order_gain"]


def plot_set_sizes(hyper: pd.DataFrame, ax=None, title: str | None = None):
    """Share of articles by the number of goals they mention (:func:`gkgnet.hypergraph.size_distribution`)."""
    from ..hypergraph import size_distribution

    sd = size_distribution(hyper)
    ax = ax_or_new(ax, (3.8, 2.8))
    ax.bar(sd.index, 100 * sd.values, color=BRAND, width=0.7)
    ax.set_xlabel("number of goals in an article", fontsize=8)
    ax.set_ylabel("% of articles", fontsize=8)
    ax.set_xticks(list(sd.index))
    finish(ax, title)
    return ax


def plot_itemsets(sup: pd.DataFrame, top: int = 15, ax=None, title: str | None = None):
    """Supports of the ``top`` itemsets (:func:`gkgnet.hypergraph.supports` or :func:`~gkgnet.hypergraph.closed`) as bars."""
    t = sup.sort_values("support", ascending=False).head(top).iloc[::-1]
    ax = ax_or_new(ax, (5.6, 0.25 * top + 1.2))
    labels = ["{" + ",".join(map(str, it)) + "}" for it in t["itemset"]]
    ax.barh(labels, 100 * t["support"], color=BRAND, height=0.62)
    for y, v in enumerate(100 * t["support"]):
        ax.text(v + 0.4, y, f"{v:.0f}%", va="center", fontsize=7, color=INK)
    ax.set_xlim(0, 100 * t["support"].max() * 1.15)
    ax.set_xlabel("% of articles containing the itemset", fontsize=8)
    finish(ax, title, grid="x")
    return ax


def plot_higher_order_gain(hyper: pd.DataFrame, triples, ax=None, title: str | None = None, gains=None):
    """Observed / pairwise-predicted support of goal triples (Kirkwood approximation).

    Values below one: the triple appears less often than its pairwise links suggest.
    """
    from ..hypergraph import higher_order_gain

    g = list(gains) if gains is not None else [higher_order_gain(hyper, t) for t in triples]
    ax = ax_or_new(ax, (3.8, 2.8))
    ax.barh(["–".join(map(str, t)) for t in triples], g, color=SDG_LINE_COLORS[13], height=0.6)
    ax.axvline(1, color=INK, lw=0.7)
    ax.invert_yaxis()
    for y, v in enumerate(g):
        ax.text(v + 0.02, y, f"{v:.2f}", va="center", fontsize=7, color=INK)
    ax.set_xlim(0, max(1.2, float(np.nanmax(g)) * 1.15))
    ax.set_xlabel("observed / pairwise-predicted support", fontsize=8)
    finish(ax, title, grid="x")
    return ax
