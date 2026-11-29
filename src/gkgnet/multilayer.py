"""Country profiles and multilayer comparison.

Countries are compared through how the news that mentions them is distributed over the goals,
following the multilayer view of our earlier work on SDG indicator networks (Sebestyén, Bulla,
Rédey, Abonyi 2019, J. Environ. Manage. 238:126-135): every goal defines a layer, and countries are
linked in a layer when the news connects them on that goal.

* :func:`profiles` - unit x goal share matrix (the share of a unit's lens articles that mention
  each goal);
* :func:`relative_attention` - Balassa-type index ``RAI = share_unit / share_reference``;
  ``RAI > 1`` means the goal is over-represented in news about the unit;
* :func:`similarity` - cosine / correlation similarity of profiles and k-nearest-neighbour graphs;
* :func:`layers` - one country co-mention network per goal from :func:`gkgnet.datasets.country_edges`;
* :func:`layer_overlap` and :func:`participation` - edge overlap between layers and the multiplex
  participation coefficient of Battiston, Nicosia and Latora (2014, Phys. Rev. E 89:032804).
"""
from __future__ import annotations

import itertools

import networkx as nx
import numpy as np
import pandas as pd

__all__ = ["profiles", "relative_attention", "similarity", "knn_graph", "layers", "layer_overlap", "participation"]


def profiles(monthly: pd.DataFrame, months=None, groups=range(1, 18), min_articles: int = 10000,
             units=None) -> pd.DataFrame:
    """Unit x goal matrix of shares ``s_ug = n_ug / n_u`` for units with at least ``min_articles``.

    Parameters
    ----------
    monthly : DataFrame
        Output of :func:`gkgnet.datasets.monthly`.
    months : list of str, optional
        Months to pool (default: all).
    min_articles : int
        Minimum number of lens articles of a unit over the pooled months.
    units : list of str, optional
        Restrict to these units.
    """
    m = monthly if months is None else monthly[monthly["month"].isin(list(months))]
    g = m.groupby(["unit", "sdg"])["n"].sum().unstack(fill_value=0)
    tot = g[0]
    keep = tot >= min_articles
    if units is not None:
        keep &= g.index.isin(list(units))
    g = g[keep]
    return g[[c for c in groups if c in g.columns]].div(g[0], axis=0)


def relative_attention(prof: pd.DataFrame, reference: str = "WORLD") -> pd.DataFrame:
    """Balassa-type relative attention ``RAI_ug = s_ug / s_reference,g`` (> 1: over-represented)."""
    return prof.div(prof.loc[reference], axis=1)


def similarity(prof: pd.DataFrame, method: str = "cosine", center: bool = True) -> pd.DataFrame:
    """Unit x unit similarity of goal profiles (profiles centred on the column means by default)."""
    X = prof.values.astype(float)
    if center:
        X = X - X.mean(axis=0)
    if method == "correlation":
        S = np.corrcoef(X)
    else:
        nrm = np.linalg.norm(X, axis=1, keepdims=True)
        S = (X / nrm) @ (X / nrm).T
    return pd.DataFrame(S, index=prof.index, columns=prof.index)


def knn_graph(sim: pd.DataFrame, k: int = 5) -> nx.Graph:
    """Graph linking every unit to its ``k`` most similar units (edge weight = similarity)."""
    G = nx.Graph()
    G.add_nodes_from(sim.index)
    for u in sim.index:
        s = sim.loc[u].drop(u).nlargest(k)
        for v, w in s.items():
            if G.has_edge(u, v):
                G[u][v]["weight"] = max(G[u][v]["weight"], float(w))
            else:
                G.add_edge(u, v, weight=float(w))
    return G


def layers(country_edges: pd.DataFrame, groups=(0, 2, 6, 7, 13), weight: str = "n") -> dict[int, nx.Graph]:
    """One country co-mention graph per goal (``0`` = all lens articles) from :func:`gkgnet.datasets.country_edges`."""
    out = {}
    for g in groups:
        e = country_edges[country_edges["sdg"] == g]
        out[g] = nx.from_pandas_edgelist(e, "source", "target", edge_attr=[weight, "tone"])
    return out


def layer_overlap(L: dict[int, nx.Graph], top: int | None = 300, weight: str = "n") -> pd.DataFrame:
    """Jaccard overlap of the (strongest ``top``) edge sets of every pair of layers."""
    def edges(G):
        es = sorted(G.edges(data=True), key=lambda e: -e[2][weight])
        es = es[:top] if top else es
        return {frozenset((u, v)) for u, v, _ in es}

    keys = list(L)
    E = {k: edges(L[k]) for k in keys}
    M = pd.DataFrame(1.0, index=keys, columns=keys)
    for a, b in itertools.combinations(keys, 2):
        j = len(E[a] & E[b]) / max(1, len(E[a] | E[b]))
        M.loc[a, b] = M.loc[b, a] = j
    return M


def participation(L: dict[int, nx.Graph], weight: str = "n") -> pd.Series:
    """Multiplex participation coefficient ``P_i = M/(M-1) (1 - sum_a (s_i^a / o_i)^2)``."""
    M = len(L)
    nodes = set().union(*[set(G) for G in L.values()])
    out = {}
    for v in nodes:
        s = np.array([L[k].degree(v, weight=weight) if v in L[k] else 0.0 for k in L], float)
        o = s.sum()
        out[v] = M / (M - 1) * (1 - ((s / o) ** 2).sum()) if o > 0 else np.nan
    return pd.Series(out).sort_values(ascending=False)
