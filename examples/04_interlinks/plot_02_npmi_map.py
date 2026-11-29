"""
The interlinkage map of the goals
=================================

The normalised pointwise mutual information (NPMI) measures how much more often two goals appear
together than under independence, on a scale from -1 to 1 that does not depend on how frequent
the goals are. Computed from content-supported co-occurrence it gives the interlinkage map of the
news.
"""

# %%
# The matrix
# ----------
import matplotlib.pyplot as plt
import pandas as pd

from gkgnet import datasets as ds
from gkgnet import interlink, viz

monthly, pairs = ds.monthly(), ds.sdg_pairs()
months = sorted(ds.monthly(complete_only=True).month.unique())
# [snippet:matrix]
t = interlink.pair_table(pairs, monthly, "WORLD", months)
M = interlink.matrix(t, "npmi_sup")
print(t.nlargest(5, "npmi_sup")[["sdg_a", "sdg_b", "npmi_sup"]].round(2).to_string(index=False))
# [/snippet:matrix]

viz.plot_matrix(M, vmax=0.8, label="NPMI (content-supported)",
                title="Interlinkage map of the goals, worldwide, twelve months")

# %%
# Parameter study: the association measure
# ----------------------------------------
# Lift, NPMI, Jaccard and the signed log-likelihood ratio rank the pairs differently: Jaccard and
# G2 favour frequent goals, lift favours rare ones, NPMI sits between. Spearman correlations of the
# rankings of the 136 pairs:
cols = {"lift_sup": "lift", "npmi_sup": "NPMI", "jaccard": "Jaccard", "g2_sup": "G²"}
R = t[list(cols)].rename(columns=cols).corr(method="spearman")
fig, ax = plt.subplots(figsize=(3.8, 3.2))
im = ax.imshow(R.values, cmap=viz.BRAND_SEQ, vmin=0, vmax=1)
ax.set_xticks(range(4), R.columns, fontsize=8)
ax.set_yticks(range(4), R.index, fontsize=8)
for i in range(4):
    for j in range(4):
        ax.text(j, i, f"{R.values[i, j]:.2f}", ha="center", va="center", fontsize=8,
                color="white" if R.values[i, j] > 0.6 else "#1F2A36")
viz.finish(ax, "Agreement of the measures", grid=None)
print(pd.DataFrame(R).round(2))
plt.show()
