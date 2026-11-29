"""Views of topic co-occurrence networks: implication diagnostics and backbones."""
from __future__ import annotations

import numpy as np
import pandas as pd

from ._style import BRAND, INK, SDG_LINE_COLORS, VERM, ax_or_new, finish

__all__ = ["plot_confidence", "plot_topic_backbone"]


def plot_confidence(edges: pd.DataFrame, threshold: float = 0.9, ax=None, title: str | None = None,
                    weight: str = "Weight"):
    """Distribution of the maximal confidence of topic edges, weighted by edge weight.

    Edges to the right of ``threshold`` (dashed line) are taxonomy-implied: one topic (almost) always
    appears with the other.
    """
    conf = edges[weight] / np.minimum(edges["SOURCE_TOTAL"], edges["TARGET_TOTAL"])
    ax = ax_or_new(ax, (4.6, 2.8))
    bins = np.linspace(0, 1, 21)
    w = edges[weight].to_numpy(float)
    hist, _ = np.histogram(conf.clip(0, 1), bins=bins, weights=w)
    share = 100 * hist / w.sum()
    centers = (bins[:-1] + bins[1:]) / 2
    ax.bar(centers, share, width=0.045, color=[VERM if c >= threshold else BRAND for c in centers])
    ax.axvline(threshold, color=INK, lw=0.8, ls="--")
    ax.text(threshold, 1, f" implied: {100 * w[conf >= threshold].sum() / w.sum():.0f}% of weight",
            transform=ax.get_xaxis_transform(), va="top", ha="right", fontsize=7.5, color=INK)
    ax.set_xlabel("maximal confidence w / min(n_a, n_b)", fontsize=8)
    ax.set_ylabel("% of edge weight", fontsize=8)
    finish(ax, title)
    return ax


def plot_topic_backbone(G, sizes: dict, names: dict, ax=None, n_labels: int = 16, color: str | None = None,
                        title: str | None = None, seed: int = 0):
    """Draw a topic backbone (NetworkX graph) with node size by article count.

    Parameters
    ----------
    G : networkx.Graph
        Backbone with an edge attribute ``cos`` (or ``weight``) for the line widths.
    sizes : dict
        Topic -> number of articles.
    names : dict
        Topic -> label; the ``n_labels`` largest topics are labelled.
    """
    import networkx as nx

    ax = ax_or_new(ax, (7.4, 5.8))
    pos = nx.kamada_kawai_layout(G, weight=None)
    mx = max(sizes.get(n, 0) for n in G.nodes()) or 1
    nsz = [25 + 520 * sizes.get(n, 0) / mx for n in G.nodes()]
    key = "cos" if all("cos" in d for *_, d in G.edges(data=True)) else "weight"
    cw = np.array([d.get(key, 1.0) for *_, d in G.edges(data=True)]) if G.number_of_edges() else np.array([1.0])
    nx.draw_networkx_edges(G, pos, ax=ax, alpha=0.45, width=0.5 + 3 * cw / cw.max(), edge_color="#7A7A7A")
    nx.draw_networkx_nodes(G, pos, ax=ax, node_size=nsz, node_color=color or SDG_LINE_COLORS[6], linewidths=0.6,
                           edgecolors="white")
    for n in sorted(G.nodes(), key=lambda n: -sizes.get(n, 0))[:n_labels]:
        x, y = pos[n]
        ax.annotate(str(names.get(n, n))[:30], (x, y), xytext=(0, 7), textcoords="offset points", ha="center",
                    fontsize=6.5, color=INK, bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.75))
    ax.set_axis_off()
    if title:
        ax.set_title(title, loc="left", fontsize=10, color=INK)
    return ax
