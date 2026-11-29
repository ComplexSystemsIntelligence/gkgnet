"""Views of goal-goal interlinkages: mapping-induced shares, lift before and after the correction,
association matrices, goal networks, emerging pairs and regional contrasts."""
from __future__ import annotations

import numpy as np
import pandas as pd

from ._style import BRAND, DIVERGING, GRAY, INK, SDG_COLORS, SDG_LINE_COLORS, VERM, ax_or_new, finish

__all__ = ["plot_induced_share", "plot_lift_comparison", "plot_matrix", "plot_goal_network", "plot_emerging",
           "plot_contrast"]


def _pair_labels(t):
    return [f"{a}–{b}" for a, b in zip(t["sdg_a"], t["sdg_b"])]


def plot_induced_share(table: pd.DataFrame, top: int = 12, ax=None, title: str | None = None):
    """Horizontal bars of the mapping-induced share of the ``top`` pairs of a :func:`pair_table`.

    Returns
    -------
    matplotlib.axes.Axes
    """
    t = table.sort_values("induced_share", ascending=False).head(top)
    ax = ax_or_new(ax, (7.6, 3.2))
    vals = 100 * t["induced_share"].to_numpy()
    ax.barh(_pair_labels(t), vals, color=BRAND, height=0.62)
    ax.invert_yaxis()
    for y, v in enumerate(vals):
        ax.text(v + 0.6, y, f"{v:.0f}%", va="center", fontsize=7.5, color=INK)
    ax.set_xlabel("% of co-occurrence produced by one shared topic", fontsize=8)
    finish(ax, title, grid="x")
    return ax


def plot_lift_comparison(table: pd.DataFrame, ax=None, annotate=((13, 14), (6, 7), (1, 10)),
                         title: str | None = None):
    """Lift from all co-occurrences against lift from content-supported co-occurrences (log-log).

    Points below the diagonal lose association when mapping-induced links are removed.
    """
    from matplotlib.ticker import FixedLocator, FuncFormatter

    ax = ax_or_new(ax, (4.4, 4.2))
    ax.scatter(table["lift"], table["lift_sup"], s=16, color=BRAND, alpha=0.85, edgecolor="white", lw=0.4)
    hi = max(table["lift"].max(), table["lift_sup"].max()) * 1.05
    ax.plot([0.5, hi], [0.5, hi], color=GRAY, lw=0.7, ls="--")
    ax.set_xscale("log")
    ax.set_yscale("log")
    offsets = [(6, 4), (-30, -12), (6, -10), (6, 6), (6, -6)]
    for (a, b), off in zip(annotate, offsets):
        r = table[(table["sdg_a"] == a) & (table["sdg_b"] == b)]
        if len(r):
            r = r.iloc[0]
            ax.annotate(f"{a}–{b}", (r["lift"], r["lift_sup"]), xytext=off, textcoords="offset points",
                        fontsize=7.5, color=INK)
    for axis in (ax.xaxis, ax.yaxis):
        axis.set_major_locator(FixedLocator([0.6, 1, 1.5, 2, 3, 5]))
        axis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
        axis.set_minor_formatter(FuncFormatter(lambda v, _: ""))
    ax.set_xlabel("lift, all co-occurrences", fontsize=8)
    ax.set_ylabel("lift, content-supported only", fontsize=8)
    finish(ax, title, grid="both")
    return ax


def plot_matrix(M: pd.DataFrame, ax=None, vmax: float | None = None, cmap=None, title: str | None = None,
                annotate: bool = False, fmt: str = "{:.2f}", label: str | None = None):
    """Symmetric goal x goal matrix on a diverging scale centred at zero.

    Parameters
    ----------
    M : DataFrame
        Square matrix, e.g. from :func:`gkgnet.interlink.matrix`.
    vmax : float, optional
        Limit of the symmetric colour scale.
    annotate : bool
        Print the values in the cells.
    """
    ax = ax_or_new(ax, (6.0, 5.2))
    v = float(np.nanmax(np.abs(M.values))) if vmax is None else vmax
    im = ax.imshow(M.values, cmap=cmap or DIVERGING, vmin=-v, vmax=v)
    ax.set_xticks(range(len(M.columns)), [str(c) for c in M.columns], fontsize=8)
    ax.set_yticks(range(len(M.index)), [str(c) for c in M.index], fontsize=8)
    if annotate:
        for i in range(M.shape[0]):
            for j in range(M.shape[1]):
                if not np.isnan(M.values[i, j]):
                    ax.text(j, i, fmt.format(M.values[i, j]), ha="center", va="center", fontsize=6,
                            color="white" if abs(M.values[i, j]) > 0.6 * v else INK)
    cb = ax.figure.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cb.ax.tick_params(labelsize=7)
    if label:
        cb.set_label(label, fontsize=8)
    finish(ax, title, grid=None)
    return ax


def plot_goal_network(M: pd.DataFrame, threshold: float, ax=None, node_size=None, title: str | None = None):
    """Circular goal network: an edge for every pair with value >= ``threshold``.

    Edge width grows with the value; nodes carry the official SDG colours.
    """
    import networkx as nx

    ax = ax_or_new(ax, (5.6, 5.6))
    G = nx.Graph()
    G.add_nodes_from(M.index)
    for a in M.index:
        for b in M.columns:
            if a < b and M.loc[a, b] >= threshold:
                G.add_edge(a, b, w=float(M.loc[a, b]))
    pos = nx.circular_layout(sorted(G.nodes()))
    ws = np.array([d["w"] for *_, d in G.edges(data=True)]) if G.number_of_edges() else np.array([1.0])
    nx.draw_networkx_edges(G, pos, ax=ax, width=0.8 + 5 * (ws - ws.min()) / (np.ptp(ws) + 1e-9), alpha=0.55,
                           edge_color="#555555")
    sizes = node_size if node_size is not None else 600
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=[SDG_COLORS.get(n, "#999999") for n in G.nodes()],
                           node_size=sizes, linewidths=0.8, edgecolors="white")
    nx.draw_networkx_labels(G, pos, ax=ax, font_color="white", font_size=8.5, font_weight="bold")
    ax.set_axis_off()
    if title:
        ax.set_title(title, loc="left", fontsize=10, color=INK)
    return ax


def plot_emerging(em: pd.DataFrame, top: int = 10, ax=None, title: str | None = None, color: str | None = None):
    """Pairs with the largest rise of the co-occurrence rate (:func:`gkgnet.interlink.emerging`).

    Bars show the percentage change of the rate against the baseline.
    """
    g = em.head(top).sort_values("log_ratio")
    ax = ax_or_new(ax, (3.8, 3.0))
    ax.barh(_pair_labels(g), 100 * (np.exp(g["log_ratio"]) - 1), color=color or SDG_LINE_COLORS[6], height=0.6)
    ax.set_xlabel("% change of the co-occurrence rate", fontsize=8)
    finish(ax, title, grid="x")
    return ax


def plot_contrast(ct: pd.DataFrame, top: int = 8, ax=None, title: str | None = None, value_label: str = "NPMI"):
    """The pairs with the largest positive and negative differences of :func:`gkgnet.interlink.contrast`."""
    t = pd.concat([ct.head(top), ct.tail(top)]).drop_duplicates(subset=["sdg_a", "sdg_b"])
    t = t.sort_values("diff")
    ax = ax_or_new(ax, (4.6, 3.8))
    ax.barh(_pair_labels(t), t["diff"], color=[BRAND if d > 0 else VERM for d in t["diff"]], height=0.62)
    ax.axvline(0, color=INK, lw=0.7)
    ax.set_xlabel(f"difference of {value_label}", fontsize=8)
    finish(ax, title, grid="x")
    return ax
