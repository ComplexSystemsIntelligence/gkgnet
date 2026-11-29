"""
The nexus in the world and in Hungary
=====================================

The same measures for the news that mentions a region: here Hungary against the world and the
European Union. Goal networks keep the pairs above an NPMI threshold; ``contrast`` lists the pairs
whose association differs most between two regions.
"""

# %%
# Two networks
# ------------
import matplotlib.pyplot as plt

from gkgnet import datasets as ds
from gkgnet import interlink, viz

monthly, pairs = ds.monthly(), ds.sdg_pairs()
months = sorted(ds.monthly(complete_only=True).month.unique())
fig, axes = plt.subplots(1, 2, figsize=(7.8, 4.0))
for ax, region, name in zip(axes, ["WORLD", "HU"], ["World", "Hungary"]):
    t = interlink.pair_table(pairs, monthly, region, months)
    marg = monthly[(monthly.unit == region) & monthly.month.isin(months)].groupby("sdg").n.sum()
    size = (marg.drop(index=0) / marg[0]).reindex(range(1, 18)).values
    viz.plot_goal_network(interlink.matrix(t, "npmi_sup"), 0.15, ax=ax, node_size=list(80 + 900 * size),
                          title=f"{name}: NPMI ≥ 0.15")

# %%
# The nexus pairs
# ---------------
# [snippet:nexus]
nexus = [(2, 6), (2, 7), (2, 13), (6, 7), (6, 13), (7, 13)]
for region in ["WORLD", "EU27", "V4", "HU"]:
    t = interlink.pair_table(pairs, monthly, region, months).set_index(["sdg_a", "sdg_b"])
    print(region.ljust(5), " ".join(f"{a}-{b}:{t.loc[(a, b), 'npmi_sup']:.2f}" for a, b in nexus))
# [/snippet:nexus]

# %%
# Hungary against the EU27
# ------------------------
# [snippet:contrast]
ct = interlink.contrast(pairs, monthly, "HU", "EU27", months)
# [/snippet:contrast]
viz.plot_contrast(ct, top=7, title="NPMI, Hungary minus EU27")

# %%
# Parameter study: the threshold
# ------------------------------
# Number of goal pairs above the threshold in each region. A network drawn at one threshold hides
# how quickly the picture changes around it.
import numpy as np  # noqa: E402

ths = np.arange(0.05, 0.55, 0.05)
fig, ax = plt.subplots(figsize=(5.0, 2.8))
for region in ["WORLD", "EU27", "V4", "HU"]:
    t = interlink.pair_table(pairs, monthly, region, months)
    ax.plot(ths, [(t.npmi_sup >= x).sum() for x in ths], marker="o", ms=3.5, lw=1.4, label=region,
            color=viz.REGION_COLORS[region])
ax.set_xlabel("NPMI threshold", fontsize=8)
ax.set_ylabel("goal pairs kept", fontsize=8)
ax.legend(frameon=False, fontsize=7.5)
viz.finish(ax, grid="both")
plt.show()
