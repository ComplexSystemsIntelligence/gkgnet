"""
Goal layers of the country network
==================================

Two countries are linked in a layer when articles on that goal mention both. The bundled data
contain one layer for all SDG-coded news and one each for SDG 2, 6, 7 and 13. Treating them as a
multiplex network, the overlap of the strongest links shows how far goals share their geography
of news, and the participation coefficient how evenly a country's links spread over the layers.
"""

# %%
# Layers and their overlap
# ------------------------
import matplotlib.pyplot as plt

from gkgnet import datasets as ds
from gkgnet import multilayer, viz

# [snippet:layers]
L = multilayer.layers(ds.country_edges(), groups=(0, 2, 6, 7, 13))
print({g: (G.number_of_nodes(), G.number_of_edges()) for g, G in L.items()})
O = multilayer.layer_overlap(L, top=200)
P = multilayer.participation({g: L[g] for g in (2, 6, 7, 13)})
print(O.round(2))
print("Hungary:", round(P["HU"], 3), " median:", round(P.median(), 3))
# [/snippet:layers]

fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.3), gridspec_kw={"width_ratios": [1, 1.15]})
viz.plot_layer_overlap(O, ax=axes[0], title="Jaccard overlap, top 200 links")
viz.plot_participation(P, highlight=("HU", "US", "CH"), ax=axes[1], title="Participation over SDG 2, 6, 7, 13")
fig.tight_layout()

# %%
# Parameter study: how many links count as strongest?
# ---------------------------------------------------
# The overlap of two layers depends on how deep into the ranking one looks.
tops = [25, 50, 100, 200, 500, 1000, 2000]
fig, ax = plt.subplots(figsize=(5.2, 2.8))
for (a, b), color in zip([(7, 13), (6, 13), (2, 13), (2, 6)], viz.OKABE_ITO):
    ax.plot(tops, [multilayer.layer_overlap({a: L[a], b: L[b]}, top=t).loc[a, b] for t in tops], marker="o",
            ms=3.5, lw=1.4, color=color, label=f"SDG {a} – SDG {b}")
ax.set_xscale("log")
ax.set_xlabel("strongest links per layer", fontsize=8)
ax.set_ylabel("Jaccard overlap", fontsize=8)
ax.legend(frameon=False, fontsize=7.5)
viz.finish(ax, grid="both")
plt.show()
