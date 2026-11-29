"""
Relative attention: which goals does the news about a country emphasise?
========================================================================

The goal profile of a unit is the vector of shares of its SDG-coded articles that mention each
goal. Dividing by the world profile gives a Balassa-type relative attention index: above one, the
goal is over-represented in the news about the unit.
"""

# %%
# Hungary, the V4 and the EU27
# ----------------------------
import matplotlib.pyplot as plt
import numpy as np

from gkgnet import datasets as ds
from gkgnet import multilayer, viz

months = sorted(ds.monthly(complete_only=True).month.unique())
# [snippet:rai]
P = multilayer.profiles(ds.monthly(), months=months, min_articles=50000)
R = multilayer.relative_attention(P, reference="WORLD")
print(len(P), "units with at least 50,000 articles")
print(R.loc["HU"].sort_values().round(2).iloc[[0, 1, 2, -3, -2, -1]].to_dict())
# [/snippet:rai]

viz.plot_relative_attention(R, ["HU", "V4", "EU27"],
                            title="Over- and under-represented goals in news about HU, V4 and EU27")

# %%
# Parameter study: the minimum size of a unit
# -------------------------------------------
# Small units have noisy profiles. The spread of the energy index (SDG 7) over all units shrinks
# as the size threshold grows, while Hungary's value stays put.
ths = [5000, 10000, 20000, 50000, 100000, 200000, 500000]
fig, ax = plt.subplots(figsize=(5.4, 2.9))
lo, med, hi, n = [], [], [], []
for t in ths:
    r = multilayer.relative_attention(multilayer.profiles(ds.monthly(), months=months, min_articles=t))[7]
    r = r.drop(index=[u for u in ("WORLD", "EU27", "V4") if u in r.index])
    lo.append(np.percentile(r, 10)), med.append(r.median()), hi.append(np.percentile(r, 90)), n.append(len(r))
ax.fill_between(ths, lo, hi, color=viz.BRAND, alpha=0.15, lw=0, label="10th-90th percentile of countries")
ax.plot(ths, med, color=viz.BRAND, lw=1.4, label="median country")
ax.axhline(R.loc["HU", 7], color=viz.REGION_COLORS["V4"], lw=1.2, ls="--", label=f"Hungary ({R.loc['HU', 7]:.2f})")
ax.set_xscale("log")
ax.set_xlabel("minimum SDG-coded articles of a country (12 months)", fontsize=8)
ax.set_ylabel("relative attention, SDG 7", fontsize=8)
ax.legend(frameon=False, fontsize=7, loc="lower left")
viz.finish(ax, grid="both")
print(dict(zip(ths, n)))
plt.show()
