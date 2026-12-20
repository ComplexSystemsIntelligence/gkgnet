> A lens maps GKG themes to a few analytical groups. The bundled SDG lens is the expert mapping of 1120 World Bank topics to the 17 goals (Honti et al., 2021).

Source: https://complexsystemsintelligence.github.io/gkgnet/auto_examples/01_basics/plot_02_sdg_lens.html

# The SDG lens

A *lens* maps GKG themes to a few analytical groups. The bundled SDG lens is the expert mapping of 1120 World Bank topics to the 17 goals (Honti et al., 2021). One topic may belong to several goals, and goals differ widely in the number of their topics – two facts that shape every later statistic. The example also builds a small custom lens.

## The mapping

```Python
import collections

import matplotlib.pyplot as plt
import numpy as np

from gkgnet import [custom_lens](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.custom_lens.html#gkgnet.custom_lens), [sdg_lens](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sdg_lens.html#gkgnet.sdg_lens), viz
from gkgnet import datasets as ds
lens = [sdg_lens](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sdg_lens.html#gkgnet.sdg_lens)()
print(len(lens.codes), "topics,", len(lens.mapping), "topic-goal pairs")
goals_per_topic = [collections.Counter](https://docs.python.org/3/library/collections.html#collections.Counter)(bin(m).count("1") for m in lens.masks.values())
print(sorted(goals_per_topic.items()))       # (number of goals, number of topics)
print(lens.code_labels[3199].strip(), "->", lens.bits(lens.masks[3199]))

```

```
1120 topics, 1601 topic-goal pairs
[(1, 811), (2, 203), (3, 64), (4, 24), (5, 12), (6, 6)]
Hydrological Event -> [6, 7]

```

## Topics per goal

Coloured: topics that belong to this goal only; grey: topics shared with other goals.

```Python
[viz.plot_lens_breadth](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_lens_breadth.html#gkgnet.viz.plot_lens_breadth)(lens, title="World Bank topics per goal in the SDG lens")

```

![World Bank topics per goal in the SDG lens](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_02_sdg_lens_001.png)

```
<Axes: title={'left': 'World Bank topics per goal in the SDG lens'}, ylabel='lens codes'>

```

## A custom lens

Any mapping of up to 62 groups is a lens. Here three groups of energy topics; the same object drives the SQL builders, the pandas twin and every analysis.

```Python
energy = [custom_lens](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.custom_lens.html#gkgnet.custom_lens)("energy", {
    "renewables": [525, 528, 529, 527],
    "grids": [510, 517, 522, 524],
    "efficiency": [533, 537, 538],
})
print(energy.groups, [energy.label(g) for g in energy.groups])
print(energy.article([528, 524, 1104]))       # (codes kept, groups touched, induced sets)

```

```
[1, 2, 3] ['renewables', 'grids', 'efficiency']
([524, 528], 3, )

```

## Parameter study: breadth and attention

Is a goal frequent in the news because it is broad in the mapping? Each point is a goal: the number of its topics against its share of SDG-coded articles over the twelve complete months.

```Python
m = [ds.monthly](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.monthly.html#gkgnet.datasets.monthly)(complete_only=True)
w = m[m.unit == "WORLD"].groupby("sdg").n.sum()
share = 100 * w.drop(index=0) / w[0]
n_topics = [np.array](https://numpy.org/doc/stable/reference/generated/numpy.array.html#numpy.array)([len(lens.group_codes([g])) for g in share.index])
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(4.8, 3.6))
ax.scatter(n_topics, share.values, s=60, color=[[viz.SDG_COLORS](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.SDG_COLORS)[g] for g in share.index], edgecolor="white")
for g, x, y in zip(share.index, n_topics, share.values):
    ax.annotate(str(g), (x, y), xytext=(4, 3), textcoords="offset points", fontsize=7.5)
r = [np.corrcoef](https://numpy.org/doc/stable/reference/generated/numpy.corrcoef.html#numpy.corrcoef)([np.log](https://numpy.org/doc/stable/reference/generated/numpy.log.html#numpy.log)(n_topics), share.values)[0, 1]
ax.set_xscale("log")
ax.set_xlabel("topics of the goal in the lens (log scale)", fontsize=8)
ax.set_ylabel("% of SDG-coded articles", fontsize=8)
ax.set_title(f"Breadth and share of the goals (r = {r:.2f} on log breadth)", loc="left", fontsize=10)
[viz.finish](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.finish.html#gkgnet.viz.finish)(ax, grid="both")
[plt.show](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.show.html#matplotlib.pyplot.show)()

```

![Breadth and share of the goals (r = 0.46 on log breadth)](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_02_sdg_lens_002.png)

**Total running time of the script:** (0 minutes 0.218 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
