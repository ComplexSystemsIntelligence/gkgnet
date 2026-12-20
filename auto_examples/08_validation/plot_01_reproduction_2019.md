> Before the package was built, the published 2019 country table of the 2021 data article (Honti et al., 2021) was re-extracted from a systematic sample of twelve days – the 15th of every month – and scaled by 365/12.

Source: https://complexsystemsintelligence.github.io/gkgnet/auto_examples/08_validation/plot_01_reproduction_2019.html

# Reproducing the 2019 country table of the 2021 package

Before the package was built, the published 2019 country table of the 2021 data article (Honti et al., 2021) was re-extracted from a systematic sample of twelve days – the 15th of every month – and scaled by 365/12. `validate.compare_totals` reports the aggregate ratio, rank and log correlations and the spread of the per-country ratios.

## All articles with a World Bank topic

```Python
import matplotlib.pyplot as plt
import numpy as np

from gkgnet import datasets as ds
from gkgnet import validate, viz

rep = [ds.reproduction_2019](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.reproduction_2019.html#gkgnet.datasets.reproduction_2019)().set_index("fips")
res = [validate.compare_totals](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.validate.compare_totals.html#gkgnet.validate.compare_totals)(rep.sample_total.dropna(), rep.published_total.dropna(), scale=365 / 12)
print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in res.items()
       if k in ("n_common", "aggregate_ratio", "spearman", "pearson_log", "ratio_median")})
print("Hungary:", int(rep.loc["HU", "sample_total"] * 365 / 12), "estimated,",
      int(rep.loc["HU", "published_total"]), "published")
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(7.6, 3.4))
for ax, col, title in [(axes[0], "total", "All articles with a World Bank topic"),
                       (axes[1], "water", "Articles with topic 137 (Water)")]:
    d = rep[[f"sample_{col}", f"published_{col}"]].dropna()
    x, y = d[f"sample_{col}"] * 365 / 12, d[f"published_{col}"]
    ax.scatter(x, y, s=10, color=[viz.BRAND](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.BRAND), alpha=0.7, edgecolor="none")
    for c in ["US", "CH", "HU"]:
        ax.annotate(c, (x[c], y[c]), xytext=(4, -3), textcoords="offset points", fontsize=7)
    lo, hi = 10, max(x.max(), y.max()) * 2
    ax.plot([lo, hi], [lo, hi], color="#6B7785", lw=0.7, ls="--")
    ax.set_xscale("log")
    ax.set_yscale("log")
    r = [validate.compare_totals](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.validate.compare_totals.html#gkgnet.validate.compare_totals)(d[f"sample_{col}"], d[f"published_{col}"], scale=365 / 12)
    ax.set_title(f"{title}\nSpearman {r['spearman']:.3f}, ratio {r['aggregate_ratio']:.3f}", loc="left", fontsize=9)
    ax.set_xlabel("12-day sample x 365/12", fontsize=8)
    [viz.finish](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.finish.html#gkgnet.viz.finish)(ax, grid="both")
axes[0].set_ylabel("published 2019 total", fontsize=8)
fig.tight_layout()

```

![All articles with a World Bank topic Spearman 0.996, ratio 0.969, Articles with topic 137 (Water) Spearman 0.989, ratio 0.975](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_01_reproduction_2019_001.png)

```
{'n_common': 254, 'aggregate_ratio': 0.969, 'spearman': 0.996, 'pearson_log': 0.995, 'ratio_median': 0.978}
Hungary: 724829 estimated, 733408 published

```

## Parameter study: small countries

The day sample is noisy for small countries. The interquartile range of the published/estimated ratio narrows as the minimum size of a country grows.

```Python
mins = [1e3, 1e4, 3e4, 1e5, 3e5, 1e6]
iqr = [[validate.compare_totals](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.validate.compare_totals.html#gkgnet.validate.compare_totals)(rep.sample_total.dropna(), rep.published_total.dropna(), scale=365 / 12,
                               min_published=m)["ratio_iqr"] for m in mins]
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(4.8, 2.8))
ax.fill_between(mins, [a for a, _ in iqr], [b for _, b in iqr], color=[viz.BRAND](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.BRAND), alpha=0.2, lw=0)
ax.plot(mins, [[np.mean](https://numpy.org/doc/stable/reference/generated/numpy.mean.html#numpy.mean)(q) for q in iqr], color=[viz.BRAND](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.BRAND), lw=1.3)
ax.axhline(1, color="#1F2A36", lw=0.6)
ax.set_xscale("log")
ax.set_xlabel("minimum published articles of a country", fontsize=8)
ax.set_ylabel("published / estimated (IQR)", fontsize=8)
[viz.finish](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.finish.html#gkgnet.viz.finish)(ax, grid="both")
[plt.show](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.show.html#matplotlib.pyplot.show)()

```

![plot 01 reproduction 2019](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_01_reproduction_2019_002.png)

**Total running time of the script:** (0 minutes 0.556 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
