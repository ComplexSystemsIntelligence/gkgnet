"""Reproduction checks against published aggregates (e.g. Honti et al. 2021 ``country_topic.csv``)."""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr

__all__ = ["compare_totals"]


def compare_totals(estimate: pd.Series, published: pd.Series, *, scale: float = 1.0,
                   min_published: float = 1e5) -> dict:
    """Compare per-country (or per-topic) totals.

    ``estimate`` is typically a systematic day-sample total scaled by ``scale`` (= days in period
    / sampled days). Returns aggregate ratio, Spearman rho, Pearson r on log1p, and the
    distribution of published/estimate ratios for units with at least ``min_published``.
    """
    est = estimate.astype(float) * scale
    common = est.index.intersection(published.index)
    x, y = est.loc[common].to_numpy(), published.loc[common].astype(float).to_numpy()
    m = y > 0
    big = y >= min_published
    r = y[big] / np.where(x[big] > 0, x[big], np.nan)
    return {
        "n_common": int(len(common)),
        "only_published": sorted(set(published.index) - set(est.index)),
        "only_estimate": sorted(set(est.index) - set(published.index)),
        "aggregate_ratio": float(y.sum() / x.sum()) if x.sum() else float("nan"),
        "spearman": float(spearmanr(x[m], y[m])[0]),
        "pearson_log": float(pearsonr(np.log1p(x[m]), np.log1p(y[m]))[0]),
        "n_big": int(big.sum()),
        "ratio_median": float(np.nanmedian(r)) if big.any() else float("nan"),
        "ratio_iqr": (float(np.nanpercentile(r, 25)), float(np.nanpercentile(r, 75))) if big.any() else None,
    }
