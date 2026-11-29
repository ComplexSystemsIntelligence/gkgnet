"""Attention time series: shares, weekday adjustment, anomalies and lead-lag tests.

News volume follows a strong weekly rhythm and the *composition* of the news changes at weekends
too, so raw daily shares mix calendar effects with real shifts of attention. The helpers here
therefore work on shares (articles mentioning a goal / all lens articles), remove the weekday
profile multiplicatively, flag anomalies against a trailing robust baseline (median and MAD), and
test lead-lag relations with Granger-type F tests on differenced log shares, with
Benjamini-Hochberg control of the false discovery rate across many pairs.
"""
from __future__ import annotations

import itertools

import numpy as np
import pandas as pd
from scipy import stats

__all__ = ["shares", "weekday_profile", "weekday_adjust", "anomalies", "granger", "lead_lag", "bh", "cross_correlation"]


def shares(daily: pd.DataFrame, region: str = "WORLD", groups=range(1, 18)) -> pd.DataFrame:
    """Date x group table of the share of lens articles that mention each group."""
    d = daily[daily["region"] == region].pivot(index="date", columns="sdg", values="n").sort_index()
    tot = d[0]
    return d[[g for g in groups if g in d.columns]].div(tot, axis=0)


def weekday_adjust(x: pd.DataFrame | pd.Series) -> pd.DataFrame | pd.Series:
    """Divide by the mean weekday profile (multiplicative seasonal index, mean 1)."""
    idx = pd.DatetimeIndex(x.index)
    prof = x.groupby(idx.dayofweek).mean()
    prof = prof / prof.mean()
    return x / prof.reindex(idx.dayofweek).set_axis(x.index)


def weekday_profile(x: pd.DataFrame | pd.Series):
    """Mean weekday profile of a daily series, normalised to mean 1 (Monday = 0)."""
    idx = pd.DatetimeIndex(x.index)
    prof = x.groupby(idx.dayofweek).mean()
    return prof / prof.mean()


def anomalies(x: pd.Series, window: int = 28, threshold: float = 3.5, min_periods: int = 14) -> pd.DataFrame:
    """Robust z-scores against the trailing window (excluding the day itself).

    ``z = (x - median) / (1.4826 MAD)``; days with ``|z| >= threshold`` are flagged.
    """
    base = x.shift(1).rolling(window, min_periods=min_periods)
    med = base.median()
    mad = base.apply(lambda v: np.median(np.abs(v - np.median(v))), raw=True)
    z = (x - med) / (1.4826 * mad)
    out = pd.DataFrame({"value": x, "median": med, "z": z})
    out["flag"] = out["z"].abs() >= threshold
    return out


def granger(x: pd.Series, y: pd.Series, maxlag: int = 7) -> dict:
    """Does the past of ``x`` improve the prediction of ``y`` beyond y's own past?

    Restricted model: ``y_t ~ y_{t-1..t-L}``; full model adds ``x_{t-1..t-L}``. Returns the F statistic
    and p-value for the lag order ``L`` minimising the BIC of the full model (1..maxlag).
    """
    df = pd.concat([x.rename("x"), y.rename("y")], axis=1).dropna()
    best = None
    for L in range(1, maxlag + 1):
        Y = df["y"].values[L:]
        lagsy = np.column_stack([df["y"].values[L - i:-i] for i in range(1, L + 1)])
        lagsx = np.column_stack([df["x"].values[L - i:-i] for i in range(1, L + 1)])
        one = np.ones((len(Y), 1))
        Xr, Xf = np.hstack([one, lagsy]), np.hstack([one, lagsy, lagsx])
        rr = Y - Xr @ np.linalg.lstsq(Xr, Y, rcond=None)[0]
        rf = Y - Xf @ np.linalg.lstsq(Xf, Y, rcond=None)[0]
        n, k = len(Y), Xf.shape[1]
        rss_r, rss_f = float(rr @ rr), float(rf @ rf)
        bic = n * np.log(rss_f / n) + k * np.log(n)
        F = ((rss_r - rss_f) / L) / (rss_f / (n - k))
        p = 1 - stats.f.cdf(F, L, n - k)
        if best is None or bic < best["bic"]:
            best = {"lag": L, "F": F, "p": p, "bic": bic, "n": n}
    return best


def bh(pvalues) -> np.ndarray:
    """Benjamini-Hochberg adjusted p-values."""
    p = np.asarray(pvalues, float)
    n = len(p)
    order = np.argsort(p)
    ranked = p[order] * n / np.arange(1, n + 1)
    adj = np.minimum.accumulate(ranked[::-1])[::-1]
    out = np.empty(n)
    out[order] = np.minimum(adj, 1)
    return out


def lead_lag(share_table: pd.DataFrame, groups=None, maxlag: int = 7, adjust_weekday: bool = True) -> pd.DataFrame:
    """Pairwise Granger tests on differenced log shares; columns ``cause, effect, lag, F, p, q``."""
    s = share_table if groups is None else share_table[list(groups)]
    if adjust_weekday:
        s = weekday_adjust(s)
    z = np.log(s).diff().dropna()
    rows = []
    for a, b in itertools.permutations(z.columns, 2):
        r = granger(z[a], z[b], maxlag)
        rows.append({"cause": a, "effect": b, **{k: r[k] for k in ("lag", "F", "p", "n")}})
    out = pd.DataFrame(rows)
    out["q"] = bh(out["p"])
    return out.sort_values("p").reset_index(drop=True)


def cross_correlation(x: pd.Series, y: pd.Series, maxlag: int = 14) -> pd.Series:
    """corr(x_{t-k}, y_t) for k = -maxlag..maxlag on differenced log values (k > 0: x leads)."""
    a, b = np.log(x).diff(), np.log(y).diff()
    return pd.Series({k: a.shift(k).corr(b) for k in range(-maxlag, maxlag + 1)})
