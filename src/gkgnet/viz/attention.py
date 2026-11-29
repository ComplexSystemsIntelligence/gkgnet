"""Views of attention over time: monthly shares, weekly rhythm, smoothed daily shares, anomalies
and lead-lag tests."""
from __future__ import annotations

import numpy as np
import pandas as pd

from ._style import BRAND, BRAND_SEQ, GRAY, INK, SDG_LINE_COLORS, ax_or_new, finish, sdg_label

__all__ = ["plot_share_heatmap", "plot_weekday_profile", "plot_share_lines", "plot_anomalies",
           "plot_lead_lag", "plot_cross_correlation"]

_DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def plot_share_heatmap(monthly: pd.DataFrame, unit: str = "WORLD", months=None, ax=None, vmax: float | None = None,
                       annotate: bool = True, title: str | None = None):
    """Goal x month heatmap of the share (%) of lens articles that mention each goal.

    Parameters
    ----------
    monthly : DataFrame
        Output of :func:`gkgnet.datasets.monthly` (columns ``month, unit, sdg, n``).
    unit : str
        Country code or region.
    months : list of str, optional
        Months to show (default: all).
    vmax : float, optional
        Upper end of the colour scale in percent.
    annotate : bool
        Print the rounded share in every cell.

    Returns
    -------
    matplotlib.axes.Axes
    """
    m = monthly[monthly["unit"] == unit]
    if months is not None:
        m = m[m["month"].isin(list(months))]
    w = m.pivot(index="sdg", columns="month", values="n").sort_index()
    share = w.drop(index=0) / w.loc[0] * 100
    ax = ax_or_new(ax, (7.6, 4.6))
    v = float(np.nanmax(share.values)) if vmax is None else vmax
    im = ax.imshow(share.values, cmap=BRAND_SEQ, aspect="auto", vmin=0, vmax=v)
    ax.set_yticks(range(len(share.index)), [sdg_label(g, 34) for g in share.index], fontsize=7.5)
    ax.set_xticks(range(share.shape[1]), [c[2:] for c in share.columns], fontsize=7.5)
    if annotate:
        for i in range(share.shape[0]):
            for j in range(share.shape[1]):
                val = share.values[i, j]
                ax.text(j, i, f"{val:.0f}", ha="center", va="center", fontsize=6.3,
                        color="white" if val > 0.6 * v else INK)
    cb = ax.figure.colorbar(im, ax=ax, fraction=0.03, pad=0.02)
    cb.set_label("% of lens articles", fontsize=8)
    cb.ax.tick_params(labelsize=7)
    finish(ax, title, grid=None)
    return ax


def plot_weekday_profile(daily: pd.DataFrame, region: str = "WORLD", goal: int = 6, axes=None):
    """Two panels: the weekday profile of the article volume and of one goal's share.

    Both are drawn as the percentage deviation from the weekly mean (two panels rather than two
    y-axes, because the quantities have different scales).

    Returns
    -------
    matplotlib.figure.Figure
    """
    from matplotlib import pyplot as plt

    from ..timeseries import shares, weekday_profile

    if axes is None:
        fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.6))
    else:
        fig = axes[0].figure
    tot = daily[(daily["region"] == region) & (daily["sdg"] == 0)].set_index("date")["n"]
    sh = shares(daily, region)
    axes[0].bar(_DAYS, 100 * (weekday_profile(tot).values - 1), color=BRAND, width=0.65)
    axes[1].bar(_DAYS, 100 * (weekday_profile(sh[goal]).values - 1), color=SDG_LINE_COLORS[goal], width=0.65)
    for ax, t in zip(axes, ["Volume: % vs weekly mean", f"SDG {goal} share: % vs weekly mean"]):
        ax.axhline(0, color=INK, lw=0.6)
        finish(ax, t)
    fig.tight_layout()
    return fig


def plot_share_lines(share: pd.DataFrame, groups, ax=None, rolling: int = 7, title: str | None = None,
                     events=None, legend: bool = True):
    """Daily shares of selected goals (in percent), optionally smoothed by a centred rolling mean.

    Parameters
    ----------
    share : DataFrame
        Date x goal table of shares (:func:`gkgnet.timeseries.shares`, possibly weekday-adjusted).
    groups : list of int
        Goals to draw; the colours are the line variants of the SDG colours.
    rolling : int
        Window of the centred moving average (``0`` draws the raw series).
    events : list of (start, end, label), optional
        Periods to shade, e.g. climate conferences.

    Returns
    -------
    matplotlib.axes.Axes
    """
    ax = ax_or_new(ax, (7.6, 3.4))
    for g in groups:
        y = share[g].rolling(rolling, center=True).mean() if rolling else share[g]
        ax.plot(share.index, 100 * y, color=SDG_LINE_COLORS[g], lw=1.6, label=sdg_label(g, 30))
        last = y.dropna()
        ax.annotate(f"SDG {g}", (last.index[-1], 100 * last.iloc[-1]), xytext=(4, 0), textcoords="offset points",
                    fontsize=7.5, va="center", color=INK)
    for start, end, label in events or []:
        ax.axvspan(pd.Timestamp(start), pd.Timestamp(end), color="#999999", alpha=0.12, lw=0)
        ax.text(pd.Timestamp(start), 1, label, transform=ax.get_xaxis_transform(), fontsize=7, color=GRAY,
                va="top", ha="left")
    ax.set_ylabel("share of lens articles (%)", fontsize=8)
    if legend:
        ax.legend(frameon=False, fontsize=7.5, ncol=len(groups), loc="upper center", bbox_to_anchor=(0.5, -0.12))
    finish(ax, title)
    return ax


def plot_anomalies(anom: pd.DataFrame, ax=None, label: str = "share (%)", color: str = BRAND,
                   title: str | None = None, scale: float = 100.0):
    """A series with its trailing median and the flagged days of :func:`gkgnet.timeseries.anomalies`.

    Returns
    -------
    matplotlib.axes.Axes
    """
    ax = ax_or_new(ax, (7.6, 2.8))
    ax.plot(anom.index, scale * anom["value"], color=color, lw=1.1, label=label)
    ax.plot(anom.index, scale * anom["median"], color=GRAY, lw=0.8, ls="--", label="trailing median")
    f = anom[anom["flag"]]
    ax.scatter(f.index, scale * f["value"], s=24, color="#C5192D", zorder=3, edgecolor="white", lw=0.6,
               label=f"flagged ({len(f)} days)")
    ax.set_ylabel(label, fontsize=8)
    ax.legend(frameon=False, fontsize=7.5, loc="upper left")
    finish(ax, title)
    return ax


def plot_lead_lag(ll: pd.DataFrame, value: str = "q", ax=None, title: str | None = None):
    """Cause x effect matrix of a lead-lag test table (:func:`gkgnet.timeseries.lead_lag`).

    Cells show ``-log10`` of the chosen p-value column; the darker the cell, the stronger the evidence
    that the row goal leads the column goal. Cells with ``q < 0.05`` are outlined.

    Returns
    -------
    matplotlib.axes.Axes
    """
    goals = sorted(set(ll["cause"]) | set(ll["effect"]))
    M = pd.DataFrame(np.nan, index=goals, columns=goals)
    for r in ll.itertuples():
        M.loc[r.cause, r.effect] = -np.log10(max(getattr(r, value), 1e-12))
    ax = ax_or_new(ax, (4.2, 3.6))
    im = ax.imshow(M.values, cmap=BRAND_SEQ, vmin=0, vmax=max(2.0, float(np.nanmax(M.values))))
    ax.set_xticks(range(len(goals)), [f"{g}" for g in goals], fontsize=8)
    ax.set_yticks(range(len(goals)), [f"{g}" for g in goals], fontsize=8)
    ax.set_xlabel("effect (SDG)", fontsize=8)
    ax.set_ylabel("cause (SDG)", fontsize=8)
    for i in range(len(goals)):
        for j in range(len(goals)):
            if i != j:
                q = 10 ** -M.values[i, j]
                ax.text(j, i, f"{q:.2f}", ha="center", va="center", fontsize=6.5,
                        color="white" if M.values[i, j] > 1.2 else INK)
    cb = ax.figure.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cb.set_label(f"-log10 {value}", fontsize=8)
    cb.ax.tick_params(labelsize=7)
    finish(ax, title, grid=None)
    return ax


def plot_cross_correlation(cc: pd.Series, ax=None, title: str | None = None, n: int | None = None):
    """Cross-correlation by lag (:func:`gkgnet.timeseries.cross_correlation`); positive lags: x leads.

    ``n`` (number of observations) adds the approximate 95% band ``+-1.96/sqrt(n)``.
    """
    ax = ax_or_new(ax, (5.2, 2.6))
    ax.bar(cc.index, cc.values, color=[BRAND if k != 0 else "#9C6B1F" for k in cc.index], width=0.7)
    ax.axhline(0, color=INK, lw=0.6)
    if n:
        b = 1.96 / np.sqrt(n)
        ax.axhspan(-b, b, color="#999999", alpha=0.15, lw=0)
    ax.set_xlabel("lag k (days); k > 0: first series leads", fontsize=8)
    ax.set_ylabel("correlation", fontsize=8)
    finish(ax, title)
    return ax
