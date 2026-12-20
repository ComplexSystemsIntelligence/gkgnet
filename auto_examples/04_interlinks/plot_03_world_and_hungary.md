> The same measures for the news that mentions a region: here Hungary against the world and the European Union. Goal networks keep the pairs above an NPMI threshold;

Source: https://complexsystemsintelligence.github.io/gkgnet/auto_examples/04_interlinks/plot_03_world_and_hungary.html

# The nexus in the world and in Hungary

The same measures for the news that mentions a region: here Hungary against the world and the European Union. Goal networks keep the pairs above an NPMI threshold; `contrast` lists the pairs whose association differs most between two regions.

## Two networks

```Python
import matplotlib.pyplot as plt

from gkgnet import datasets as ds
from gkgnet import interlink, viz

monthly, pairs = [ds.monthly](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.monthly.html#gkgnet.datasets.monthly)(), [ds.sdg_pairs](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.sdg_pairs.html#gkgnet.datasets.sdg_pairs)()
months = sorted([ds.monthly](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.monthly.html#gkgnet.datasets.monthly)(complete_only=True).month.unique())
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(7.8, 4.0))
for ax, region, name in zip(axes, ["WORLD", "HU"], ["World", "Hungary"]):
    t = [interlink.pair_table](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.pair_table.html#gkgnet.interlink.pair_table)(pairs, monthly, region, months)
    marg = monthly[(monthly.unit == region) & monthly.month.isin(months)].groupby("sdg").n.sum()
    size = (marg.drop(index=0) / marg[0]).reindex(range(1, 18)).values
    [viz.plot_goal_network](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_goal_network.html#gkgnet.viz.plot_goal_network)([interlink.matrix](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.matrix.html#gkgnet.interlink.matrix)(t, "npmi_sup"), 0.15, ax=ax, node_size=list(80 + 900 * size),
                          title=f"{name}: NPMI ≥ 0.15")

```

![World: NPMI ≥ 0.15, Hungary: NPMI ≥ 0.15](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_03_world_and_hungary_001.png)

## The nexus pairs

```Python
nexus = [(2, 6), (2, 7), (2, 13), (6, 7), (6, 13), (7, 13)]
for region in ["WORLD", "EU27", "V4", "HU"]:
    t = [interlink.pair_table](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.pair_table.html#gkgnet.interlink.pair_table)(pairs, monthly, region, months).set_index(["sdg_a", "sdg_b"])
    print(region.ljust(5), " ".join(f"{a}-{b}:{t.loc[(a, b), 'npmi_sup']:.2f}" for a, b in nexus))

```

```
WORLD 2-6:0.12 2-7:0.01 2-13:0.14 6-7:0.11 6-13:0.31 7-13:0.64
EU27  2-6:0.12 2-7:0.01 2-13:0.17 6-7:0.12 6-13:0.30 7-13:0.61
V4    2-6:0.16 2-7:0.02 2-13:0.17 6-7:0.12 6-13:0.28 7-13:0.64
HU    2-6:0.19 2-7:-0.00 2-13:0.17 6-7:0.11 6-13:0.24 7-13:0.71

```

## Hungary against the EU27

```Python
ct = [interlink.contrast](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.contrast.html#gkgnet.interlink.contrast)(pairs, monthly, "HU", "EU27", months)
[viz.plot_contrast](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_contrast.html#gkgnet.viz.plot_contrast)(ct, top=7, title="NPMI, Hungary minus EU27")

```

![NPMI, Hungary minus EU27](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_03_world_and_hungary_002.png)

```
<Axes: title={'left': 'NPMI, Hungary minus EU27'}, xlabel='difference of NPMI'>

```

## Parameter study: the threshold

Number of goal pairs above the threshold in each region. A network drawn at one threshold hides how quickly the picture changes around it.

```Python
import numpy as np  # noqa: E402

ths = [np.arange](https://numpy.org/doc/stable/reference/generated/numpy.arange.html#numpy.arange)(0.05, 0.55, 0.05)
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(5.0, 2.8))
for region in ["WORLD", "EU27", "V4", "HU"]:
    t = [interlink.pair_table](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.pair_table.html#gkgnet.interlink.pair_table)(pairs, monthly, region, months)
    ax.plot(ths, [(t.npmi_sup >= x).sum() for x in ths], marker="o", ms=3.5, lw=1.4, label=region,
            color=[viz.REGION_COLORS](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.REGION_COLORS)[region])
ax.set_xlabel("NPMI threshold", fontsize=8)
ax.set_ylabel("goal pairs kept", fontsize=8)
ax.legend(frameon=False, fontsize=7.5)
[viz.finish](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.finish.html#gkgnet.viz.finish)(ax, grid="both")
[plt.show](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.show.html#matplotlib.pyplot.show)()

```

![plot 03 world and hungary](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_03_world_and_hungary_003.png)

**Total running time of the script:** (0 minutes 0.322 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
