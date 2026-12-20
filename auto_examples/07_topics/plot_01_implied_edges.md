> GDELT tags parent topics together with their children: an article tagged with Sanitation Technologies is almost always tagged with Sanitation and Water Supply and Sanitation as well.

Source: https://complexsystemsintelligence.github.io/gkgnet/auto_examples/07_topics/plot_01_implied_edges.html

# Taxonomy-implied edges

GDELT tags parent topics together with their children: an article tagged with *Sanitation Technologies* is almost always tagged with *Sanitation* and *Water Supply and Sanitation* as well. For an edge between topics a and b, the maximal confidence `w/min(n_a,n_b)` is close to one when one topic (almost) always implies the other. Such edges restate the taxonomy, not the news.

## The topic network of SDG 6

```Python
import matplotlib.pyplot as plt

from gkgnet import datasets as ds
from gkgnet import network, [sdg_lens](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sdg_lens.html#gkgnet.sdg_lens), viz

lens = [sdg_lens](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sdg_lens.html#gkgnet.sdg_lens)()
edges = [network.topic_edge_table](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.topic_edge_table.html#gkgnet.network.topic_edge_table)([ds.topic_edges](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.topic_edges.html#gkgnet.datasets.topic_edges)(), [ds.topic_nodes](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.topic_nodes.html#gkgnet.datasets.topic_nodes)(), codes=lens.group_codes([6]))
edges = [network.flag_implied](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.flag_implied.html#gkgnet.network.flag_implied)(edges, threshold=0.9)
share = edges.loc[edges.IMPLIED, "Weight"].sum() / edges.Weight.sum()
print(len(edges), "edges,", int(edges.IMPLIED.sum()), "implied, carrying", f"{share:.1%}", "of the weight")
names = [ds.topic_nodes](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.topic_nodes.html#gkgnet.datasets.topic_nodes)().set_index("code").name.str.strip()
for r in edges[edges.IMPLIED].nlargest(3, "Weight").itertuples():   # child -> parent
    child, parent = (int(c) for c in r.IMPLIES.split("->"))
    print(f"{names[child]} -> {names[parent]}: {r.Weight:,}")
[viz.plot_confidence](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_confidence.html#gkgnet.viz.plot_confidence)(edges, threshold=0.9, title="Maximal confidence of SDG 6 topic edges")

```

![Maximal confidence of SDG 6 topic edges](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_01_implied_edges_001.png)

```
244 edges, 60 implied, carrying 64.5% of the weight
Water Supply and Sanitation -> Water: 907,819
Agricultural Water Management -> Water: 673,065
Irrigation and Drainage -> Water: 672,510

<Axes: title={'left': 'Maximal confidence of SDG 6 topic edges'}, xlabel='maximal confidence w / min(n_a, n_b)', ylabel='% of edge weight'>

```

## Parameter study: the threshold

Share of edges and of edge weight classified as implied, for thresholds of the maximal confidence and for the six focus goals of the bundled topic table.

```Python
import numpy as np  # noqa: E402

ths = [np.array](https://numpy.org/doc/stable/reference/generated/numpy.array.html#numpy.array)([0.6, 0.7, 0.8, 0.85, 0.9, 0.95, 0.98, 0.99])
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(5.4, 2.9))
for g, color in zip([2, 3, 6, 7, 10, 13], [[viz.SDG_LINE_COLORS](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.SDG_LINE_COLORS)[g] for g in [2, 3, 6, 7, 10, 13]]):
    e = [network.topic_edge_table](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.topic_edge_table.html#gkgnet.network.topic_edge_table)([ds.topic_edges](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.topic_edges.html#gkgnet.datasets.topic_edges)(), [ds.topic_nodes](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.topic_nodes.html#gkgnet.datasets.topic_nodes)(), codes=lens.group_codes([g]))
    conf = e.Weight / [np.minimum](https://numpy.org/doc/stable/reference/generated/numpy.minimum.html#numpy.minimum)(e.SOURCE_TOTAL, e.TARGET_TOTAL)
    ax.plot(ths, [100 * e.Weight[conf >= t].sum() / e.Weight.sum() for t in ths], marker="o", ms=3, lw=1.3,
            color=color, label=f"SDG {g}")
ax.set_xlabel("threshold of the maximal confidence", fontsize=8)
ax.set_ylabel("% of edge weight implied", fontsize=8)
ax.legend(frameon=False, fontsize=7, ncol=6, loc="center", bbox_to_anchor=(0.5, 0.3))
ax.set_ylim(20, 95)
[viz.finish](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.finish.html#gkgnet.viz.finish)(ax, grid="both")
[plt.show](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.show.html#matplotlib.pyplot.show)()

```

![plot 01 implied edges](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_01_implied_edges_002.png)

**Total running time of the script:** (0 minutes 0.223 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
