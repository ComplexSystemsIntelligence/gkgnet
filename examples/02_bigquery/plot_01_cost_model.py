"""
What a scan of the Global Knowledge Graph costs
===============================================

BigQuery bills the bytes of the columns a query reads in the partitions it touches -- not the
rows that survive the filters. The cost of a design is therefore decided by its column set and
by how often it scans the public table. The numbers come from free dry runs on the public table
``gdelt-bq.gdeltv2.gkg_partitioned`` (2019 volumes).
"""

# %%
# Bytes per column
# ----------------
# The lens pipeline reads ``Themes``, ``Locations`` and ``V2Tone`` (marked); the version-2 columns
# are about twice as large, and the emotion dictionary ``GCAM`` alone exceeds the free terabyte.
import datetime as dt

import matplotlib.pyplot as plt
import numpy as np

from gkgnet import costs, viz

viz.plot_column_costs(title="Bytes per GKG column, full year 2019")

# %%
# Estimates for a window
# ----------------------
# [snippet:estimate]
cols = ["Themes", "Locations", "V2Tone"]
gb = costs.estimate_gb(cols, "2025-11-01", "2026-11-29")
print(f"lens columns, 393 days: {gb:.0f} GB (2019 volumes), USD {costs.usd(gb):.2f} on a billed account")
orig = costs.estimate_gb(costs.MENDELEY_COLUMNS, "2019-01-01", "2020-01-01")
print(f"2021 column set, one year: {orig:.0f} GB")
# [/snippet:estimate]

# %%
# Designs
# -------
# Running the original scripts once per goal multiplies the scan; scanning once into a compact
# table and computing every statistic from it stays far below the free tier.
viz.plot_cost_scenarios(costs.scenario_table(n_groups=17, analyses_per_group=3),
                        title="One year, 17 goals, three analyses per goal")

# %%
# Parameter study: window length and column set
# ---------------------------------------------
# Estimated bytes of one extraction as a function of the window, for the lens column set and the
# column set of the 2021 scripts; the dashed line is the monthly free tier.
days = np.array([7, 30, 90, 180, 365, 730, 1461])
fig, ax = plt.subplots(figsize=(5.6, 3.0))
for c, label, color in [(cols, "lens columns", viz.BRAND), (list(costs.MENDELEY_COLUMNS), "2021 column set", viz.OKABE_ITO[1])]:
    start = dt.date(2019, 1, 1)
    y = [costs.estimate_gb(c, start, start + dt.timedelta(days=int(d))) for d in days]
    ax.plot(days, y, marker="o", ms=4, lw=1.5, color=color, label=label)
ax.axhline(2**40 / 1e9, color="#6B7785", lw=0.8, ls="--")
ax.text(days[0], 2**40 / 1e9 * 1.15, "free tier per month (1 TiB)", fontsize=7, color="#6B7785")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("days in the window", fontsize=8)
ax.set_ylabel("GB scanned (2019 volumes)", fontsize=8)
ax.legend(frameon=False, fontsize=8)
viz.finish(ax, grid="both")
plt.show()
