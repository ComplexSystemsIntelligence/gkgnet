"""
Goal sets as weighted hyperedges
================================

An article that mentions water, food and climate is one event involving three goals, not three
separate links. The goal set of every article (its bitmask ``sm``) is a hyperedge on the 17 goals,
weighted by the number of articles with exactly that set.
"""

# %%
# The hyperedges
# --------------
import matplotlib.pyplot as plt

from gkgnet import datasets as ds
from gkgnet import hypergraph as hg
from gkgnet import viz

# [snippet:sets]
sets = ds.sdg_sets()
H = hg.from_sets(sets, region="WORLD")
total = ds.manifest()["compact_table"]["articles"]
print(len(H), "goal sets; coverage of all articles:", f"{hg.coverage(sets, total):.1%}")
print(H.head(3)[["sdgs", "size", "n"]].to_string(index=False))
# [/snippet:sets]

viz.plot_set_sizes(H, title="Number of goals per article, worldwide")

# %%
# Parameter study: the region
# ---------------------------
# The distribution of set sizes in the news about Hungary, the V4 and the EU27 is close to the
# world's: articles touch many goals everywhere.
fig, ax = plt.subplots(figsize=(5.0, 2.8))
for region in ["WORLD", "EU27", "V4", "HU"]:
    sd = hg.size_distribution(hg.from_sets(sets, region))
    ax.plot(sd.index, 100 * sd.values, marker="o", ms=3.5, lw=1.4, label=region, color=viz.REGION_COLORS[region])
ax.set_xlabel("number of goals in an article", fontsize=8)
ax.set_ylabel("% of articles", fontsize=8)
ax.legend(frameon=False, fontsize=7.5)
viz.finish(ax, grid="both")
plt.show()
