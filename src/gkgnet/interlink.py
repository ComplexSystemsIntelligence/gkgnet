"""Interlinkages between lens groups (SDG-SDG) measured by news co-occurrence.

Two goals are *interlinked in the news* when articles mention them together more often than their
individual frequencies would suggest. With ``N`` articles, ``n_a`` and ``n_b`` articles mentioning
goal ``a`` or ``b`` and ``n_ab`` mentioning both, the classical association measures are

* lift (association strength) ``L = n_ab N / (n_a n_b)``, with ``L = 1`` under independence,
* pointwise mutual information ``PMI = log L``, and its normalised form
  ``NPMI = PMI / (-log(n_ab / N))`` in ``[-1, 1]`` (Bouma 2009),
* Jaccard ``n_ab / (n_a + n_b - n_ab)``,
* the log-likelihood ratio ``G2`` of the 2x2 contingency table (Dunning 1993) for significance.

Because one World Bank topic may be mapped to several goals, part of the raw co-occurrence is
created by the mapping itself. ``n_supported`` excludes articles in which the two goals are linked
only through a single shared topic, and every measure is available in a ``_sup`` variant.
"""
from __future__ import annotations

import itertools

import numpy as np
import pandas as pd

__all__ = ["pair_table", "matrix", "emerging", "contrast", "g2", "all_pairs"]


def _marginals(monthly: pd.DataFrame, region: str, months) -> tuple[pd.Series, float]:
    unit = region
    m = monthly[(monthly["unit"] == unit) & (monthly["month"].isin(months))]
    g = m.groupby("sdg")["n"].sum()
    N = float(g.get(0, np.nan))
    return g.drop(index=0, errors="ignore"), N


def g2(n11, n1_, n_1, N):
    """Dunning's log-likelihood ratio for 2x2 tables (vectorised)."""
    n11 = np.asarray(n11, float)
    n12 = np.asarray(n1_, float) - n11
    n21 = np.asarray(n_1, float) - n11
    n22 = N - n11 - n12 - n21
    obs = np.stack([n11, n12, n21, n22])
    r1, r2 = n11 + n12, n21 + n22
    c1, c2 = n11 + n21, n12 + n22
    exp = np.stack([r1 * c1, r1 * c2, r2 * c1, r2 * c2]) / N
    with np.errstate(divide="ignore", invalid="ignore"):
        t = np.where(obs > 0, obs * np.log(obs / exp), 0.0)
    return 2 * t.sum(axis=0)


def pair_table(pairs: pd.DataFrame, monthly: pd.DataFrame, region: str = "WORLD", months=None) -> pd.DataFrame:
    """Association measures for every SDG pair in ``region`` over ``months`` (default: all).

    Returns columns ``sdg_a, sdg_b, n, n_supported, induced_share, n_a, n_b, N, expected, lift,
    lift_sup, pmi, npmi, npmi_sup, jaccard, g2, g2_sup``.
    """
    if months is None:
        months = sorted(pairs["month"].unique())
    months = list(months)
    p = pairs[(pairs["region"] == region) & (pairs["month"].isin(months))]
    p = p.groupby(["sdg_a", "sdg_b"], as_index=False)[["n", "n_supported"]].sum()
    marg, N = _marginals(monthly, region, months)
    p["n_a"] = p["sdg_a"].map(marg).astype(float)
    p["n_b"] = p["sdg_b"].map(marg).astype(float)
    p["N"] = N
    p["expected"] = p["n_a"] * p["n_b"] / N
    p["induced_share"] = 1 - p["n_supported"] / p["n"]
    p["lift"] = p["n"] / p["expected"]
    p["lift_sup"] = p["n_supported"] / p["expected"]
    p["pmi"] = np.log(p["lift"])
    p["npmi"] = p["pmi"] / -np.log(p["n"] / N)
    p["npmi_sup"] = np.log(p["lift_sup"]) / -np.log(p["n_supported"] / N)
    p["jaccard"] = p["n"] / (p["n_a"] + p["n_b"] - p["n"])
    p["g2"] = g2(p["n"], p["n_a"], p["n_b"], N) * np.sign(p["lift"] - 1)
    p["g2_sup"] = g2(p["n_supported"], p["n_a"], p["n_b"], N) * np.sign(p["lift_sup"] - 1)
    return p


def matrix(table: pd.DataFrame, value: str = "npmi_sup", groups=range(1, 18), diagonal=np.nan) -> pd.DataFrame:
    """Symmetric group x group matrix of one column of :func:`pair_table`."""
    groups = list(groups)
    M = pd.DataFrame(diagonal, index=groups, columns=groups, dtype=float)
    for a, b, v in zip(table["sdg_a"], table["sdg_b"], table[value]):
        if a in M.index and b in M.index:
            M.loc[a, b] = M.loc[b, a] = v
    return M


def emerging(pairs: pd.DataFrame, monthly: pd.DataFrame, month: str, baseline=None, region: str = "WORLD",
             supported: bool = True, min_n: int = 100) -> pd.DataFrame:
    """Pairs whose co-occurrence rate in ``month`` departs from a baseline period.

    The rate is the share of SDG-coded articles that mention both goals. The change is tested with a
    two-proportion z statistic; ``log_ratio`` is the log of the rate ratio. The baseline defaults to
    all earlier months.
    """
    col = "n_supported" if supported else "n"
    months = sorted(pairs["month"].unique())
    if baseline is None:
        baseline = [m for m in months if m < month]
    t = pair_table(pairs, monthly, region, [month])[["sdg_a", "sdg_b", col, "N"]]
    b = pair_table(pairs, monthly, region, baseline)[["sdg_a", "sdg_b", col, "N"]]
    d = t.merge(b, on=["sdg_a", "sdg_b"], suffixes=("", "_base"))
    p1, p0 = d[col] / d["N"], d[col + "_base"] / d["N_base"]
    pp = (d[col] + d[col + "_base"]) / (d["N"] + d["N_base"])
    se = np.sqrt(pp * (1 - pp) * (1 / d["N"] + 1 / d["N_base"]))
    d["rate"], d["rate_base"] = p1, p0
    d["log_ratio"] = np.log(p1 / p0)
    d["z"] = (p1 - p0) / se
    d = d[d[col] >= min_n]
    return d.sort_values("z", ascending=False).reset_index(drop=True)


def contrast(pairs: pd.DataFrame, monthly: pd.DataFrame, region_a: str, region_b: str, months=None,
             value: str = "npmi_sup") -> pd.DataFrame:
    """Difference of an association measure between two regions (e.g. HU vs EU27)."""
    a = pair_table(pairs, monthly, region_a, months)[["sdg_a", "sdg_b", "n", value]]
    b = pair_table(pairs, monthly, region_b, months)[["sdg_a", "sdg_b", "n", value]]
    d = a.merge(b, on=["sdg_a", "sdg_b"], suffixes=(f"_{region_a}", f"_{region_b}"))
    d["diff"] = d[f"{value}_{region_a}"] - d[f"{value}_{region_b}"]
    return d.sort_values("diff", ascending=False).reset_index(drop=True)


def all_pairs(groups=range(1, 18)):
    """All unordered pairs of ``groups`` (136 pairs for the 17 goals)."""
    return list(itertools.combinations(list(groups), 2))
