"""
A readable backbone of the water topics
=======================================

After the implied edges are set aside, the remaining co-occurrence counts are normalised by the
cosine measure ``w / sqrt(n_a n_b)`` and every topic keeps its two strongest links. The result is a
small, readable network of the problems and solutions that the water news connects.
"""

# %%
# The backbone
# ------------
import matplotlib.pyplot as plt
import networkx as nx

from gkgnet import datasets as ds
from gkgnet import network, sdg_lens, viz

lens = sdg_lens()
nodes = ds.topic_nodes()
# [snippet:backbone]
edges = network.topic_edge_table(ds.topic_edges(), nodes, codes=lens.group_codes([6]))
edges = network.flag_implied(edges, threshold=0.9)
kept = network.add_normalisations(edges[~edges.IMPLIED], n=1.0)
bb = network.top_k_backbone(kept, k=2, score="COSINE")
B = nx.from_pandas_edgelist(bb, "Source", "Target", edge_attr=["Weight", "COSINE"])
print(B.number_of_nodes(), "topics,", B.number_of_edges(), "links")
# [/snippet:backbone]

nx.set_edge_attributes(B, {(u, v): d["COSINE"] for u, v, d in B.edges(data=True)}, "cos")
sizes = nodes.set_index("code").n.to_dict()
names = nodes.set_index("code").name.str.strip().to_dict()
viz.plot_topic_backbone(B, sizes, names, n_labels=12, title="SDG 6 topics: two strongest content links per topic")

# %%
# Parameter study: links per topic and the disparity filter
# ---------------------------------------------------------
# Keeping more links per topic adds edges quickly; the disparity filter of Serrano et al. (2009)
# keeps the links that are significant for at least one endpoint at level alpha.
ks = [1, 2, 3, 4, 6]
ek = [network.top_k_backbone(kept, k=k, score="COSINE").shape[0] for k in ks]
Gfull = nx.from_pandas_edgelist(kept, "Source", "Target", edge_attr="Weight")
nx.set_edge_attributes(Gfull, {(u, v): d["Weight"] for u, v, d in Gfull.edges(data=True)}, "weight")
alphas = [0.01, 0.02, 0.05, 0.1, 0.2]
ea = [network.disparity_filter(Gfull, alpha=a).number_of_edges() for a in alphas]
fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.7))
axes[0].plot(ks, ek, marker="o", ms=4, color=viz.BRAND)
axes[0].set_xlabel("links kept per topic (k)", fontsize=8)
axes[0].set_title("Top-k backbone: links", loc="left", fontsize=10)
axes[1].plot(alphas, ea, marker="o", ms=4, color=viz.OKABE_ITO[1])
axes[1].set_xscale("log")
axes[1].set_xlabel("significance level alpha", fontsize=8)
axes[1].set_title("Disparity filter: links", loc="left", fontsize=10)
for ax in axes:
    ax.axhline(Gfull.number_of_edges(), color="#6B7785", lw=0.7, ls="--")
    viz.finish(ax, grid="both")
fig.tight_layout()
print("non-implied edges:", Gfull.number_of_edges(), "top-k:", dict(zip(ks, ek)), "disparity:", dict(zip(alphas, ea)))
plt.show()
