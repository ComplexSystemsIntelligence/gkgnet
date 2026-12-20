> Two goals co-occur in an article when both are mentioned. When the only reason is one World Bank topic mapped to both goals, the co-occurrence is mapping-induced.

Source: https://complexsystemsintelligence.github.io/gkgnet/auto_examples/04_interlinks/plot_01_mapping_induced.html

# How much co-occurrence does the mapping create?

Two goals co-occur in an article when both are mentioned. When the only reason is one World Bank topic mapped to both goals, the co-occurrence is *mapping-induced*. The pair tables carry both the raw count `n` and the content-supported count `n_supported`; every association measure exists in both versions.

## The pair table

```Python
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import [spearmanr](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html#scipy.stats.spearmanr)

from gkgnet import datasets as ds
from gkgnet import interlink, viz

monthly, pairs = [ds.monthly](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.monthly.html#gkgnet.datasets.monthly)(), [ds.sdg_pairs](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.sdg_pairs.html#gkgnet.datasets.sdg_pairs)()
months = sorted([ds.monthly](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.monthly.html#gkgnet.datasets.monthly)(complete_only=True).month.unique())      # twelve complete months
t = [interlink.pair_table](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.pair_table.html#gkgnet.interlink.pair_table)(pairs, monthly, region="WORLD", months=months)
print(f"mapping-induced share of all co-occurrence: {1 - t.n_supported.sum() / t.n.sum():.1%}")
print(t.sort_values("induced_share", ascending=False)
       .head(4)[["sdg_a", "sdg_b", "induced_share", "lift", "lift_sup"]].round(2))
[viz.plot_induced_share](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_induced_share.html#gkgnet.viz.plot_induced_share)(t, top=12, title="Mapping-induced share of goal-pair co-occurrence, worldwide")

```

![Mapping-induced share of goal-pair co-occurrence, worldwide](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_01_mapping_induced_001.png)

```
mapping-induced share of all co-occurrence: 4.6%
     sdg_a  sdg_b  induced_share  lift  lift_sup
70       6      7           0.45  2.58      1.43
8        1     10           0.42  2.43      1.40
126     13     14           0.41  2.89      1.69
87       7     14           0.39  2.33      1.42

<Axes: title={'left': 'Mapping-induced share of goal-pair co-occurrence, worldwide'}, xlabel='% of co-occurrence produced by one shared topic'>

```

## Lift before and after the correction

```Python
[viz.plot_lift_comparison](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_lift_comparison.html#gkgnet.viz.plot_lift_comparison)(t, title="Removing mapping-induced links")

```

![Removing mapping-induced links](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_01_mapping_induced_002.png)

```
<Axes: title={'left': 'Removing mapping-induced links'}, xlabel='lift, all co-occurrences', ylabel='lift, content-supported only'>

```

## Parameter study: the ranking of the pairs

Rankings by raw and by content-supported NPMI agree overall, but individual pairs move far.

```Python
r_raw = t.npmi.rank(ascending=False)
r_sup = t.npmi_sup.rank(ascending=False)
rho = [spearmanr](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html#scipy.stats.spearmanr)(t.npmi, t.npmi_sup)[0]
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(4.4, 4.0))
moved = np.abs(r_raw - r_sup)
ax.scatter(r_raw, r_sup, s=14, color=[np.where](https://numpy.org/doc/stable/reference/generated/numpy.where.html#numpy.where)(moved > 30, [viz.OKABE_ITO](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.OKABE_ITO)[1], [viz.BRAND](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.BRAND)), alpha=0.85)
for i in [np.argsort](https://numpy.org/doc/stable/reference/generated/numpy.argsort.html#numpy.argsort)(-moved.values)[:4]:
    ax.annotate(f"{t.sdg_a.iloc[i]}–{t.sdg_b.iloc[i]}", (r_raw.iloc[i], r_sup.iloc[i]), xytext=(4, 2),
                textcoords="offset points", fontsize=7)
ax.plot([1, 136], [1, 136], color="#6B7785", lw=0.7, ls="--")
ax.set_xlabel("rank by raw NPMI", fontsize=8)
ax.set_ylabel("rank by content-supported NPMI", fontsize=8)
ax.set_title(f"Rank of the 136 pairs (Spearman {rho:.2f})", loc="left", fontsize=10)
[viz.finish](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.finish.html#gkgnet.viz.finish)(ax, grid="both")
[plt.show](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.show.html#matplotlib.pyplot.show)()

```

![Rank of the 136 pairs (Spearman 0.94)](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_01_mapping_induced_003.png)

**Total running time of the script:** (0 minutes 0.248 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
