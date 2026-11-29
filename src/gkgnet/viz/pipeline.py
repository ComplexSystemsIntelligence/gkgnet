"""Views of the data pipeline: lens breadth, scan costs and implementation equivalence."""
from __future__ import annotations

import numpy as np
import pandas as pd

from ._style import BRAND, GRAY, INK, SDG_COLORS, VERM, ax_or_new, finish

__all__ = ["plot_lens_breadth", "plot_column_costs", "plot_cost_scenarios", "plot_equivalence"]


def plot_lens_breadth(lens, ax=None, title: str | None = None):
    """Number of codes per group of a lens, split into codes owned by one group and shared codes."""
    groups = list(lens.groups)
    own = []
    shared = []
    for g in groups:
        codes = lens.group_codes([g])
        n_shared = sum(1 for c in codes if bin(lens.masks.get(c, 0)).count("1") > 1)
        own.append(len(codes) - n_shared)
        shared.append(n_shared)
    ax = ax_or_new(ax, (7.2, 2.8))
    x = np.arange(len(groups))
    cols = [SDG_COLORS.get(g, BRAND) for g in groups] if lens.numeric else BRAND
    ax.bar(x, own, color=cols, width=0.7, label="codes of this group only")
    ax.bar(x, shared, bottom=own, color="#C9D1DA", width=0.7, label="codes shared with other groups")
    ax.set_xticks(x, [str(g) for g in groups], fontsize=8)
    ax.set_ylabel("lens codes", fontsize=8)
    ax.legend(frameon=False, fontsize=7.5, loc="upper left")
    finish(ax, title)
    return ax


def plot_column_costs(column_gb: dict | None = None, highlight=("Themes", "Locations", "V2Tone"), ax=None,
                      title: str | None = None):
    """Bytes billed per GKG column for one year (log scale); the columns the lens pipeline reads are marked."""
    from ..costs import COLUMN_GB_2019

    d = pd.Series(column_gb or COLUMN_GB_2019).sort_values()
    ax = ax_or_new(ax, (5.6, 3.6))
    ax.barh(d.index, d.values, color=[VERM if c in highlight else "#B9C7D6" for c in d.index], height=0.65)
    ax.set_xscale("log")
    for y, v in enumerate(d.values):
        ax.text(v * 1.08, y, f"{v:g}", va="center", fontsize=7, color=INK)
    ax.set_xlabel("GB scanned for the year 2019 (log scale)", fontsize=8)
    ax.tick_params(axis="y", labelsize=7.5)
    finish(ax, title, grid="x")
    return ax


def plot_cost_scenarios(table, ax=None, title: str | None = None, free_tib: float = 1.0):
    """Bars of the bytes scanned by alternative designs (:func:`gkgnet.costs.scenario_table`)."""
    t = pd.DataFrame(table)
    ax = ax_or_new(ax, (6.4, 3.0))
    ax.barh(range(len(t)), t["scan_gb"], color=BRAND, height=0.6)
    ax.set_yticks(range(len(t)), [d if len(d) < 58 else d[:57] + "…" for d in t["design"]], fontsize=7.5)
    ax.invert_yaxis()
    ax.set_xscale("log")
    ax.axvline(free_tib * 2**40 / 1e9, color=VERM, lw=1, ls="--")
    ax.text(free_tib * 2**40 / 1e9, 1.0, " free tier per month", transform=ax.get_xaxis_transform(), va="top",
            fontsize=7, color=VERM)
    for y, v in enumerate(t["scan_gb"]):
        ax.text(v * 1.1, y, f"{v:,.0f} GB", va="center", fontsize=7, color=INK)
    ax.set_xlabel("GB scanned for one year (log scale)", fontsize=8)
    finish(ax, title, grid="x")
    return ax


def plot_equivalence(local: pd.Series, reference: pd.Series, ax=None, title: str | None = None):
    """Counts from the pandas twin against the BigQuery reference (log-log); exact agreement lies on the
    diagonal."""
    common = local.index.intersection(reference.index)
    x = reference.loc[common].astype(float)
    y = local.loc[common].astype(float)
    ax = ax_or_new(ax, (3.8, 3.6))
    ax.scatter(x, y, s=8, color=BRAND, alpha=0.6, edgecolor="none")
    lo, hi = max(0.8, float(min(x.min(), y.min()))), float(max(x.max(), y.max())) * 1.2
    ax.plot([lo, hi], [lo, hi], color=GRAY, lw=0.7, ls="--")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("BigQuery", fontsize=8)
    ax.set_ylabel("pandas twin", fontsize=8)
    exact = int((np.abs(x - y) < 1e-9).sum())
    ax.text(0.03, 0.97, f"{exact} of {len(common)} rows identical", transform=ax.transAxes, va="top",
            fontsize=7.5, color=INK)
    finish(ax, title, grid="both")
    return ax
