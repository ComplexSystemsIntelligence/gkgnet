"""Hypergraph view of goal combinations.

An article that mentions goals {2, 6, 13} is a hyperedge on the goal set, not three separate
pairwise links. The weighted hyperedges of :func:`gkgnet.datasets.sdg_sets` therefore keep the
higher-order structure that a pairwise network flattens (Battiston et al. 2020, Phys. Rep. 874:1-92).
Frequent and closed itemsets (Pasquier et al. 1999) summarise which combinations carry the news
without redundancy; this is the approach of our frequent-itemset hypergraph study of climate news.

Note on completeness: the bundled set table keeps sets with at least 1000 articles worldwide (100 in
the regions). Supports computed from it are therefore lower bounds; :func:`coverage` reports the
share of articles represented. Exact supports of single goals and pairs come from
:func:`gkgnet.datasets.monthly` and :func:`gkgnet.datasets.sdg_pairs`, or compute everything from
article-level data with :mod:`gkgnet.local`.
"""
from __future__ import annotations

import itertools

import networkx as nx
import numpy as np
import pandas as pd

__all__ = ["from_sets", "coverage", "incidence", "supports", "closed", "size_distribution", "clique_expansion",
           "higher_order_gain"]


def from_sets(sets: pd.DataFrame, region: str = "WORLD") -> pd.DataFrame:
    """Weighted hyperedges of one region: columns ``sdgs, size, n, tone``, largest first."""
    s = sets[sets["region"] == region][["sdgs", "size", "n", "tone"]].copy()
    return s.sort_values("n", ascending=False).reset_index(drop=True)


def coverage(sets: pd.DataFrame, total: int, region: str = "WORLD") -> float:
    """Share of ``total`` articles represented by the retained goal sets of ``region``."""
    return float(sets.loc[sets["region"] == region, "n"].sum()) / float(total)


def incidence(hyper: pd.DataFrame, groups=range(1, 18)) -> pd.DataFrame:
    """Hyperedge x goal 0/1 matrix (rows in the order of ``hyper``)."""
    groups = list(groups)
    M = np.zeros((len(hyper), len(groups)), int)
    pos = {g: i for i, g in enumerate(groups)}
    for r, s in enumerate(hyper["sdgs"]):
        for g in s:
            M[r, pos[g]] = 1
    return pd.DataFrame(M, columns=groups)


def supports(hyper: pd.DataFrame, max_size: int = 4, min_support: float = 0.01, groups=range(1, 18)) -> pd.DataFrame:
    """Weighted support of every itemset up to ``max_size`` (share of articles in ``hyper``)."""
    total = hyper["n"].sum()
    masks = np.array([sum(1 << (g - 1) for g in s) for s in hyper["sdgs"]], dtype=np.int64)
    w = hyper["n"].to_numpy(float)
    rows = []
    frontier = [()]
    groups = list(groups)
    for size in range(1, max_size + 1):
        nxt = []
        cands = set()
        for base in frontier:
            for g in groups:
                if not base or g > base[-1]:
                    cands.add(base + (g,))
        for c in sorted(cands):
            m = sum(1 << (g - 1) for g in c)
            sup = w[(masks & m) == m].sum() / total
            if sup >= min_support:
                rows.append((c, size, sup))
                nxt.append(c)
        frontier = nxt
        if not frontier:
            break
    return pd.DataFrame(rows, columns=["itemset", "size", "support"])


def closed(sup: pd.DataFrame, tol: float = 1e-12) -> pd.DataFrame:
    """Closed itemsets: no proper superset has the same support."""
    by = {tuple(r.itemset): r.support for r in sup.itertuples()}
    keep = []
    for it, s in by.items():
        sup_sets = [o for o in by if len(o) == len(it) + 1 and set(it) < set(o)]
        if all(abs(by[o] - s) > tol for o in sup_sets):
            keep.append(it)
    return sup[sup["itemset"].isin(keep)].sort_values("support", ascending=False).reset_index(drop=True)


def size_distribution(hyper: pd.DataFrame) -> pd.Series:
    """Share of articles by the number of goals they mention (hyperedge size)."""
    return hyper.groupby("size")["n"].sum() / hyper["n"].sum()


def clique_expansion(hyper: pd.DataFrame) -> nx.Graph:
    """Pairwise projection: edge weight = articles whose set contains both goals."""
    G = nx.Graph()
    for s, n in zip(hyper["sdgs"], hyper["n"]):
        for a, b in itertools.combinations(sorted(s), 2):
            G.add_edge(a, b, weight=G[a][b]["weight"] + n if G.has_edge(a, b) else n)
    return G


def higher_order_gain(hyper: pd.DataFrame, triple) -> float:
    """Observed support of a triple / the support predicted from its pairs (Kirkwood approximation).

    Values far from 1 indicate genuinely higher-order structure that pairwise networks miss.
    """
    total = hyper["n"].sum()
    masks = np.array([sum(1 << (g - 1) for g in s) for s in hyper["sdgs"]], dtype=np.int64)
    w = hyper["n"].to_numpy(float)

    def sup(items):
        m = sum(1 << (g - 1) for g in items)
        return w[(masks & m) == m].sum() / total

    a, b, c = triple
    pab, pac, pbc = sup((a, b)), sup((a, c)), sup((b, c))
    pa, pb, pc = sup((a,)), sup((b,)), sup((c,))
    pred = pab * pac * pbc / (pa * pb * pc)
    return sup(triple) / pred if pred > 0 else np.nan
