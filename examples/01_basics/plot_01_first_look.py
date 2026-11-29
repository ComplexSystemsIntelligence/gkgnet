"""
A first look at the bundled data
================================

The package ships twelve complete months (and the first 28 days of November 2026) of news
attention to the 17 Sustainable Development Goals, extracted from the GDELT Global Knowledge
Graph with the SDG lens. This example loads the monthly table, reads the provenance record and
draws the share of SDG-coded articles that mention each goal, month by month.
"""

# %%
# The monthly table and its provenance
# ------------------------------------
# ``monthly()`` has one row per month, unit (a country or a region) and goal; ``sdg = 0`` counts
# every SDG-coded article of the unit, so shares are ``n / n[sdg == 0]``.
import matplotlib.pyplot as plt

from gkgnet import datasets as ds
from gkgnet import viz

# [snippet:load]
monthly = ds.monthly()
info = ds.manifest()
print(info["source"]["window"], f'{info["compact_table"]["articles"]:,} articles')
world = monthly[(monthly.unit == "WORLD") & (monthly.sdg == 0)]
print(world.set_index("month")["n"].tail(3))
# [/snippet:load]

# %%
# Monthly shares of the goals
# ---------------------------
# Goals differ in the breadth of their topic sets, so each row is best read over time rather than
# compared with the other rows. The running month (2026-11) covers 28 days.
# [snippet:heatmap]
viz.plot_share_heatmap(monthly, unit="WORLD", vmax=70,
                       title="Share of SDG-coded news that mentions each goal, worldwide (%)")
# [/snippet:heatmap]

# %%
# Regions and country codes
# -------------------------
# Units are FIPS 10-4 country codes (not ISO 3166) or regions. An article counts once for a region
# if it mentions at least one member country.
from gkgnet import geo  # noqa: E402

# [snippet:geo]
print(geo.DEFAULT_REGIONS["V4"], [geo.fips_name(c) for c in ("LO", "EZ", "GM", "AU", "AS", "RS")])
months = sorted(ds.monthly(complete_only=True).month.unique())
units = monthly[monthly.month.isin(months) & (monthly.sdg == 0)].groupby("unit").n.sum()
print((units[["WORLD", "EU27", "V4", "HU"]] / 1e6).round(2).to_dict())     # million articles
# [/snippet:geo]

# %%
# Parameter study: the unit
# -------------------------
# The same shares for the four case-study units. Water (SDG 6) and energy (SDG 7) are drawn
# separately; Hungary's news mentions energy far more often than the world's.
fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.8), sharey=False)
months = sorted(monthly.month.unique())          # all 13 months, the last one partial
for ax, goal in zip(axes, [6, 7]):
    for unit in ["WORLD", "EU27", "V4", "HU"]:
        u = monthly[monthly.unit == unit].pivot(index="month", columns="sdg", values="n")
        share = 100 * u[goal] / u[0]
        ax.plot([m[2:] for m in months], share.reindex(months).values, lw=1.5, label=unit,
                color=viz.REGION_COLORS[unit])
    ax.set_title(f"SDG {goal}: share by unit (%)", loc="left", fontsize=10)
    ax.tick_params(axis="x", labelsize=7, rotation=60)
    viz.finish(ax, grid="y")
axes[0].legend(frameon=False, fontsize=7.5, ncol=2)
fig.tight_layout()
plt.show()
