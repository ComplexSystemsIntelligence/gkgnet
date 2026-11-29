"""
Do triples of goals compose from pairs?
=======================================

If goal pairs combined independently into triples, the support of a triple would follow from its
pairs. The Kirkwood superposition approximation predicts
:math:`\\hat p_{abc} = p_{ab}\\,p_{ac}\\,p_{bc} / (p_a\\,p_b\\,p_c)`; ``higher_order_gain`` returns the
observed support divided by this prediction. Values below one mean that the three goals appear
together less often than their pairwise links suggest.
"""

# %%
# Nexus triples
# -------------
import matplotlib.pyplot as plt
import numpy as np

from gkgnet import datasets as ds
from gkgnet import hypergraph as hg
from gkgnet import viz

sets = ds.sdg_sets()
H = hg.from_sets(sets, "WORLD")
# [snippet:gain]
triples = [(2, 6, 13), (6, 7, 13), (2, 6, 7), (2, 7, 13), (2, 3, 6), (6, 13, 14), (7, 9, 13), (9, 11, 12)]
gain = {t: round(float(hg.higher_order_gain(H, t)), 2) for t in triples}
print(gain)
# [/snippet:gain]

viz.plot_higher_order_gain(H, triples, title="Observed / pairwise-predicted support of goal triples")

# %%
# Parameter study: the region
# ---------------------------
# The same ratios for the news about the EU27, the V4 and Hungary. The water-energy-climate triple
# stays far below one everywhere; in Hungarian news food, water and energy appear together more
# often than their pairs predict. (The regional set tables keep sets with at least 100 articles, so
# their supports are lower bounds; see the coverage in the first example of this section.)
regions = ["WORLD", "EU27", "V4", "HU"]
sel = [(6, 7, 13), (2, 6, 13), (2, 6, 7), (6, 13, 14)]
G = np.array([[hg.higher_order_gain(hg.from_sets(sets, r), t) for r in regions] for t in sel])
fig, ax = plt.subplots(figsize=(5.4, 2.8))
w = 0.2
for j, r in enumerate(regions):
    ax.bar(np.arange(len(sel)) + (j - 1.5) * w, G[:, j], width=w, color=viz.REGION_COLORS[r], label=r)
ax.axhline(1, color="#1F2A36", lw=0.7)
ax.set_xticks(range(len(sel)), ["–".join(map(str, t)) for t in sel], fontsize=8)
ax.set_ylabel("higher-order gain", fontsize=8)
ax.legend(frameon=False, fontsize=7, ncol=4, loc="upper left")
ax.set_ylim(0, max(1.3, G.max() * 1.12))
viz.finish(ax, grid="y")
plt.show()
