"""
Frequent and closed itemsets of goals
=====================================

A set of goals is frequent when a given share of the articles contains it, and closed when no
superset has the same support. Closed itemsets summarise the frequent combinations without
redundancy -- the approach of our frequent-itemset study of climate news.
"""

# %%
# Supports and closed sets
# ------------------------
import matplotlib.pyplot as plt

from gkgnet import datasets as ds
from gkgnet import hypergraph as hg
from gkgnet import viz

H = hg.from_sets(ds.sdg_sets(), "WORLD")
# [snippet:closed]
sup = hg.supports(H, max_size=4, min_support=0.05)
cl = hg.closed(sup)
print(len(sup), "frequent itemsets,", len(cl), "closed")
print(cl[cl["size"] >= 3].head(4).to_string(index=False))
# [/snippet:closed]

viz.plot_itemsets(cl[cl["size"] >= 2], top=15, title="Most frequent closed goal combinations (2-4 goals)")

# %%
# Parameter study: the minimum support
# ------------------------------------
# The number of frequent itemsets explodes as the threshold falls. Nearly every one of them is
# also closed: with millions of articles, the supports of a set and of its supersets almost never
# coincide, so here the minimum support -- not closedness -- does the pruning.
mins = [0.02, 0.03, 0.05, 0.08, 0.12, 0.2, 0.3]
nf, nc = [], []
for s in mins:
    f = hg.supports(H, max_size=4, min_support=s)
    nf.append(len(f))
    nc.append(len(hg.closed(f)))
fig, ax = plt.subplots(figsize=(4.8, 2.8))
ax.plot(mins, nf, marker="o", ms=3.5, color=viz.BRAND, label="frequent")
ax.plot(mins, nc, marker="o", ms=3.5, color=viz.OKABE_ITO[1], label="closed")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xticks(mins, [f"{m:g}" for m in mins])
ax.minorticks_off()
ax.set_xlabel("minimum support (share of articles)", fontsize=8)
ax.set_ylabel("itemsets of up to four goals", fontsize=8)
ax.legend(frameon=False, fontsize=7.5)
viz.finish(ax, grid="both")
print(dict(zip(mins, zip(nf, nc))))
plt.show()
