"""Co-occurrence network post-processing.

* normalisation of raw co-occurrence counts (Jaccard, Salton cosine, association strength /
  lift, PMI, maximal confidence);
* detection of *taxonomy-implied* edges: GDELT tags parent topics together with their children,
  so many of the strongest raw edges (e.g. WB 137 Water - 1199 WSS - 139 Sanitation - 2003 Sanitation
  technologies in the SDG 6 pilot, with identical weights) reproduce the taxonomy rather than news
  content. An edge with ``w / min(n_a, n_b) ~ 1`` means one label (almost) always implies the other;
* backbone extraction with the disparity filter (Serrano, Boguna, Vespignani 2009, PNAS 106:6483);
* conversion to NetworkX and GEXF export (Gephi, as used in the original data article).
"""
from __future__ import annotations

import math

import networkx as nx
import numpy as np
import pandas as pd


def add_normalisations(edges: pd.DataFrame, *, w: str = "Weight", a: str = "SOURCE_TOTAL",
                       b: str = "TARGET_TOTAL", n: str | float = "N_DOCS") -> pd.DataFrame:
    """Return a copy with JACCARD, COSINE, LIFT (association strength), PMI, CONF_MAX columns."""
    df = edges.copy()
    W = df[w].astype(float)
    A = df[a].astype(float)
    B = df[b].astype(float)
    N = df[n].astype(float) if isinstance(n, str) else float(n)
    df["JACCARD"] = W / (A + B - W)
    df["COSINE"] = W / np.sqrt(A * B)
    df["LIFT"] = W * N / (A * B)
    df["PMI"] = np.log(df["LIFT"])
    df["CONF_MAX"] = W / np.minimum(A, B)
    return df


def flag_implied(edges: pd.DataFrame, *, threshold: float = 0.98, w: str = "Weight",
                 a: str = "SOURCE_TOTAL", b: str = "TARGET_TOTAL") -> pd.DataFrame:
    """Flag edges where one endpoint (almost) always co-occurs with the other (taxonomy implication).

    ``IMPLIES`` gives the direction child -> parent (the endpoint with the smaller total);
    ``a<->b`` marks labels that always appear together (indistinguishable in the data).
    """
    df = edges.copy()
    conf = df[w] / np.minimum(df[a], df[b])
    df["IMPLIED"] = conf >= threshold
    src, tgt = df["Source"].astype(str), df["Target"].astype(str)
    direction = np.where(df[a] == df[b], src + "<->" + tgt,
                         np.where(df[a] < df[b], src + "->" + tgt, tgt + "->" + src))
    df["IMPLIES"] = np.where(df["IMPLIED"], direction, "")
    return df


def to_graph(edges: pd.DataFrame, *, source: str = "Source", target: str = "Target",
             weight: str = "Weight", attrs=None, node_attrs: dict | None = None) -> nx.Graph:
    attrs = list(attrs) if attrs is not None else [c for c in edges.columns if c not in (source, target)]
    G = nx.from_pandas_edgelist(edges, source, target, edge_attr=attrs)
    if weight != "weight" and weight in attrs:
        nx.set_edge_attributes(G, {(u, v): d[weight] for u, v, d in G.edges(data=True)}, "weight")
    if node_attrs:
        for key, values in node_attrs.items():
            nx.set_node_attributes(G, values, key)
    return G


def disparity_filter(G: nx.Graph, alpha: float = 0.05, weight: str = "weight") -> nx.Graph:
    """Multiscale backbone (Serrano et al. 2009). An edge is kept if it is significant
    (alpha_ij < alpha) for at least one of its endpoints; degree-1 nodes keep their edge."""
    keep = set()
    strength = dict(G.degree(weight=weight))
    for i in G.nodes:
        k = G.degree(i)
        s = strength[i]
        for j in G.neighbors(i):
            if k <= 1:
                keep.add(frozenset((i, j)))
                continue
            p = G[i][j][weight] / s if s > 0 else 0.0
            a_ij = (1.0 - p) ** (k - 1)
            if a_ij < alpha:
                keep.add(frozenset((i, j)))
    H = nx.Graph()
    H.add_nodes_from(G.nodes(data=True))
    for e in keep:
        u, v = tuple(e)
        H.add_edge(u, v, **G[u][v])
    return H


def export_gexf(G: nx.Graph, path) -> None:
    H = G.copy()
    for _, _, d in H.edges(data=True):
        for k, v in list(d.items()):
            if isinstance(v, float) and (math.isnan(v) or math.isinf(v)):
                d[k] = 0.0
    nx.write_gexf(H, path)
