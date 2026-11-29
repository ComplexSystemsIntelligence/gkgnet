"""Matplotlib helpers with the SDG colour palette (static figures for papers and the book).

Interactive versions for the web gallery are built with plotly in ``docs/gallery``.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .lens import SDG_COLORS, SDG_LINE_COLORS, SDG_NAMES


def _plt():
    import matplotlib.pyplot as plt

    return plt


def sdg_label(g, width: int = 0) -> str:
    s = f"{g} {SDG_NAMES.get(int(g), '')}"
    return s if not width or len(s) <= width else s[: width - 1] + "…"


def share_lines(share: pd.DataFrame, groups, ax=None, rolling: int = 7, title: str | None = None):
    plt = _plt()
    ax = ax or plt.subplots(figsize=(8, 3.6))[1]
    for g in groups:
        y = share[g].rolling(rolling, center=True).mean() if rolling else share[g]
        ax.plot(share.index, 100 * y, color=SDG_LINE_COLORS[g], lw=1.6, label=sdg_label(g, 30))
        ax.annotate(f"SDG {g}", (share.index[-1], 100 * y.dropna().iloc[-1]), xytext=(4, 0),
                    textcoords="offset points", fontsize=8, va="center", color="#333")
    ax.set_ylabel("share of SDG-coded articles (%)")
    ax.grid(alpha=.25)
    ax.legend(frameon=False, fontsize=8, ncol=2)
    if title:
        ax.set_title(title, loc="left", fontsize=11)
    return ax


def matrix_heatmap(M: pd.DataFrame, ax=None, cmap: str = "RdBu_r", vmax: float | None = None, title=None,
                   annotate: bool = False, fmt: str = "{:.2f}"):
    plt = _plt()
    ax = ax or plt.subplots(figsize=(6.4, 5.6))[1]
    v = np.nanmax(np.abs(M.values)) if vmax is None else vmax
    im = ax.imshow(M.values, cmap=cmap, vmin=-v, vmax=v)
    ax.set_xticks(range(len(M.columns)), [str(c) for c in M.columns], fontsize=8)
    ax.set_yticks(range(len(M.index)), [str(c) for c in M.index], fontsize=8)
    if annotate:
        for i in range(M.shape[0]):
            for j in range(M.shape[1]):
                if not np.isnan(M.values[i, j]):
                    ax.text(j, i, fmt.format(M.values[i, j]), ha="center", va="center", fontsize=6)
    plt.colorbar(im, ax=ax, fraction=.046, pad=.04)
    if title:
        ax.set_title(title, loc="left", fontsize=11)
    return ax


def goal_network(M: pd.DataFrame, threshold: float, ax=None, node_size=None, title=None, seed: int = 7):
    """Circular goal network: edges with value >= threshold, width proportional to the value."""
    import networkx as nx

    plt = _plt()
    ax = ax or plt.subplots(figsize=(5.6, 5.6))[1]
    G = nx.Graph()
    G.add_nodes_from(M.index)
    for a in M.index:
        for b in M.columns:
            if a < b and M.loc[a, b] >= threshold:
                G.add_edge(a, b, w=float(M.loc[a, b]))
    pos = nx.circular_layout(sorted(G.nodes()))
    ws = np.array([d["w"] for *_, d in G.edges(data=True)]) if G.number_of_edges() else np.array([1.0])
    nx.draw_networkx_edges(G, pos, ax=ax, width=1 + 5 * (ws - ws.min()) / (np.ptp(ws) + 1e-9), alpha=.55,
                           edge_color="#555")
    sizes = node_size if node_size is not None else 600
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=[SDG_COLORS.get(n, "#999") for n in G.nodes()],
                           node_size=sizes, linewidths=0)
    nx.draw_networkx_labels(G, pos, ax=ax, font_color="white", font_size=9, font_weight="bold")
    ax.set_axis_off()
    if title:
        ax.set_title(title, loc="left", fontsize=11)
    return ax


def rai_bars(rai: pd.DataFrame, units, ax=None, title=None):
    """Grouped horizontal bars of the relative attention index (log2 scale)."""
    plt = _plt()
    ax = ax or plt.subplots(figsize=(6.5, 6))[1]
    goals = list(rai.columns)
    h = .8 / len(units)
    for i, u in enumerate(units):
        ax.barh(np.arange(len(goals)) + i * h, np.log2(rai.loc[u, goals]), height=h, label=u)
    ax.axvline(0, color="k", lw=.8)
    ax.set_yticks(np.arange(len(goals)) + .4 - h / 2, [sdg_label(g, 28) for g in goals], fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("log2 relative attention (unit / world)")
    ax.legend(frameon=False, fontsize=8)
    if title:
        ax.set_title(title, loc="left", fontsize=11)
    return ax
