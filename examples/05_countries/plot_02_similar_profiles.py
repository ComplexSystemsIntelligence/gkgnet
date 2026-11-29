"""
Countries with similar news profiles
====================================

Two countries are similar when the news that mentions them is distributed over the goals in the
same way. Profiles are centred on the mean profile before the cosine similarity is taken, so that
the similarity reflects deviations from the common pattern rather than the pattern itself.
"""

# %%
# The neighbours of Hungary
# -------------------------
import matplotlib.pyplot as plt

from gkgnet import datasets as ds
from gkgnet import geo, multilayer, viz

months = sorted(ds.monthly(complete_only=True).month.unique())
P = multilayer.profiles(ds.monthly(), months=months, min_articles=50000)
P = P.drop(index=["WORLD", "EU27", "V4"])
# [snippet:similar]
S = multilayer.similarity(P, method="cosine", center=True)
top = S.loc["HU"].drop("HU").nlargest(8)
print({geo.fips_name(c): round(v, 2) for c, v in top.items()})
# [/snippet:similar]

names = {c: geo.fips_name(c) for c in P.index}
viz.plot_similar_units(S, "HU", top=10, names=names, title="Countries whose news profile is closest to Hungary's")

# %%
# Parameter study: the similarity and the neighbourhood size
# ----------------------------------------------------------
# Without centring every profile looks alike (all similarities near one); with correlation instead
# of cosine the list hardly changes. The k-nearest-neighbour graph of all countries falls into
# fewer, larger components as k grows.
import networkx as nx  # noqa: E402

for method, center in [("cosine", False), ("cosine", True), ("correlation", True)]:
    s = multilayer.similarity(P, method=method, center=center).loc["HU"].drop("HU").nlargest(5)
    print(f"{method:11s} centred={center!s:5s}", [f"{c}:{v:.2f}" for c, v in s.items()])
ks = [1, 2, 3, 5, 8]
comps = [nx.number_connected_components(multilayer.knn_graph(S, k=k)) for k in ks]
fig, ax = plt.subplots(figsize=(4.4, 2.6))
ax.plot(ks, comps, marker="o", ms=4, color=viz.BRAND)
ax.set_xlabel("k nearest neighbours", fontsize=8)
ax.set_ylabel("connected components", fontsize=8)
ax.set_title(f"k-NN graph of {len(P)} countries", loc="left", fontsize=10)
viz.finish(ax, grid="both")
plt.show()
