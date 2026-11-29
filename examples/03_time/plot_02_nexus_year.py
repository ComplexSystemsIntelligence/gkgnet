"""
Water, food, energy and climate over the year
=============================================

The four goals of the water-energy-food-climate nexus (SDG 6, 7, 2 and 13) as weekday-adjusted
daily shares, worldwide. The two UN climate conferences of the window are shaded: COP30 in Belem
(10-21 November 2025) and COP31 in Antalya (9-20 November 2026).
"""

# %%
# The nexus shares
# ----------------
import matplotlib.pyplot as plt
import pandas as pd

from gkgnet import datasets as ds
from gkgnet import timeseries as ts
from gkgnet import viz

# [snippet:nexus]
share = ts.weekday_adjust(ts.shares(ds.daily(), "WORLD"))
cops = [("2025-11-10", "2025-11-21", "COP30"), ("2026-11-09", "2026-11-20", "COP31")]
viz.plot_share_lines(share, [2, 6, 7, 13], rolling=7, events=cops,
                     title="Nexus goals in the news, weekday-adjusted 7-day mean, worldwide")
# [/snippet:nexus]

# %%
# The summer rise of water news
# -----------------------------
# [snippet:season]
month = share.index.to_period("M").astype(str)
winter = share[month.isin(["2025-11", "2025-12", "2026-01", "2026-02"])][6].mean()
summer = share[month.isin(["2026-07", "2026-08"])][6].mean()
print(f"SDG 6 share: {winter:.1%} (Nov-Feb) -> {summer:.1%} (Jul-Aug 2026)")
# [/snippet:season]

# %%
# Parameter study: the smoothing window
# -------------------------------------
# Smoothing is for display only; the analyses use the daily values. One, seven and 28 days for the
# SDG 6 share: the weekly mean keeps the events, the monthly mean only the season.
fig, ax = plt.subplots(figsize=(7.6, 2.8))
for w, color, lw in [(1, "#B9C7D6", 0.7), (7, viz.SDG_LINE_COLORS[6], 1.4), (28, "#14304A", 1.8)]:
    y = share[6].rolling(w, center=True).mean() if w > 1 else share[6]
    ax.plot(share.index, 100 * y, color=color, lw=lw, label=f"{w}-day mean" if w > 1 else "daily")
ax.set_ylabel("SDG 6 share (%)", fontsize=8)
ax.legend(frameon=False, fontsize=7.5, ncol=3)
viz.finish(ax, grid="y")
ax.set_xlim(pd.Timestamp("2025-11-01"), pd.Timestamp("2026-11-28"))
plt.show()
