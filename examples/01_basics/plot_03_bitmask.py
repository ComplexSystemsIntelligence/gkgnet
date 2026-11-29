"""
Bitmask encoding and mapping-induced links
==========================================

An article is reduced to three values: its lens codes ``k``, the bitmask ``sm`` of the goals it
touches and the list ``uu`` of *mapping-induced* goal sets -- goals explained by one single topic
that is mapped to all of them. A goal pair whose two bits fall into one ``uu`` mask co-occurs only
because of the mapping, not because of the article's content.
"""

# %%
# One article by hand
# -------------------
# *Hydrological Event* (WB 3199) is mapped to SDG 6 and 7, *Climate Risk Management* (WB 573) to
# SDG 13. The pairs 6-13 and 7-13 are content-supported; 6-7 is mapping-induced.
import matplotlib.pyplot as plt
import numpy as np

from gkgnet import datasets as ds
from gkgnet import sdg_lens, viz

lens = sdg_lens()
# [snippet:article]
k, sm, uu = lens.article([3199, 573])
print(k, lens.bits(sm), [lens.bits(u) for u in uu])
for a, b in [(6, 7), (6, 13), (7, 13)]:
    print(a, b, "supported" if lens.pair_supported(a, b, uu) else "mapping-induced")
# [/snippet:article]

# %%
# The article sample
# ------------------
# ``articles()`` is a deterministic 10 % sample of the SDG-coded articles of 25 November 2026,
# annotated with the same encoding that the BigQuery extraction computes.
# [snippet:sample]
art = ds.articles()
n_codes = art.k.map(len)
has_uu = art.uu.map(len) > 0
print(len(art), "articles; with an induced set:", f"{has_uu.mean():.1%}")
# [/snippet:sample]

# %%
# Parameter study: number of topics in an article
# -----------------------------------------------
# The more topics an article mentions, the more likely that every goal is explained twice, so the
# share of mapping-induced pairs falls quickly with the number of codes.
def induced_pairs(row):
    goals = lens.bits(row.sm)
    pairs = [(a, b) for i, a in enumerate(goals) for b in goals[i + 1:]]
    bad = sum(not lens.pair_supported(a, b, row.uu) for a, b in pairs)
    return len(pairs), bad


counts = np.array([induced_pairs(r) for r in art.itertuples()])
bins = [1, 2, 3, 4, 6, 9, 15, 1000]
labels = ["1", "2", "3", "4-5", "6-8", "9-14", "15+"]
grp = np.digitize(n_codes, bins) - 1
art_share = [has_uu[grp == i].mean() * 100 for i in range(len(labels))]
pair_share = [100 * counts[grp == i, 1].sum() / max(1, counts[grp == i, 0].sum()) for i in range(len(labels))]
fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.8))
axes[0].bar(labels, art_share, color=viz.BRAND, width=0.65)
axes[0].set_title("Articles with an induced set (%)", loc="left", fontsize=10)
axes[1].bar(labels, pair_share, color=viz.BRAND_SEQ(0.55), width=0.65)
axes[1].set_title("Goal pairs that are induced (%)", loc="left", fontsize=10)
for ax in axes:
    ax.set_xlabel("lens codes in the article", fontsize=8)
    viz.finish(ax, grid="y")
fig.tight_layout()
print("induced share of all pairs in the sample:", f"{counts[:, 1].sum() / counts[:, 0].sum():.1%}")
plt.show()
