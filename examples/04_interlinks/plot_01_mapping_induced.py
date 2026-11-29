"""
How much co-occurrence does the mapping create?
===============================================

Two goals co-occur in an article when both are mentioned. When the only reason is one World Bank
topic mapped to both goals, the co-occurrence is *mapping-induced*. The pair tables carry both the
raw count ``n`` and the content-supported count ``n_supported``; every association measure exists
in both versions.
"""

# %%
# The pair table
# --------------
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import spearmanr

from gkgnet import datasets as ds
from gkgnet import interlink, viz

monthly, pairs = ds.monthly(), ds.sdg_pairs()
months = sorted(ds.monthly(complete_only=True).month.unique())      # twelve complete months
# [snippet:pairs]
t = interlink.pair_table(pairs, monthly, region="WORLD", months=months)
print(f"mapping-induced share of all co-occurrence: {1 - t.n_supported.sum() / t.n.sum():.1%}")
print(t.sort_values("induced_share", ascending=False)
       .head(4)[["sdg_a", "sdg_b", "induced_share", "lift", "lift_sup"]].round(2))
# [/snippet:pairs]

viz.plot_induced_share(t, top=12, title="Mapping-induced share of goal-pair co-occurrence, worldwide")

# %%
# Lift before and after the correction
# ------------------------------------
viz.plot_lift_comparison(t, title="Removing mapping-induced links")

# %%
# Parameter study: the ranking of the pairs
# -----------------------------------------
# Rankings by raw and by content-supported NPMI agree overall, but individual pairs move far.
r_raw = t.npmi.rank(ascending=False)
r_sup = t.npmi_sup.rank(ascending=False)
rho = spearmanr(t.npmi, t.npmi_sup)[0]
fig, ax = plt.subplots(figsize=(4.4, 4.0))
moved = np.abs(r_raw - r_sup)
ax.scatter(r_raw, r_sup, s=14, color=np.where(moved > 30, viz.OKABE_ITO[1], viz.BRAND), alpha=0.85)
for i in np.argsort(-moved.values)[:4]:
    ax.annotate(f"{t.sdg_a.iloc[i]}–{t.sdg_b.iloc[i]}", (r_raw.iloc[i], r_sup.iloc[i]), xytext=(4, 2),
                textcoords="offset points", fontsize=7)
ax.plot([1, 136], [1, 136], color="#6B7785", lw=0.7, ls="--")
ax.set_xlabel("rank by raw NPMI", fontsize=8)
ax.set_ylabel("rank by content-supported NPMI", fontsize=8)
ax.set_title(f"Rank of the 136 pairs (Spearman {rho:.2f})", loc="left", fontsize=10)
viz.finish(ax, grid="both")
plt.show()
