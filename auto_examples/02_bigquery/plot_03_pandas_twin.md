> gkgnet.local implements the definitions of the BigQuery pipeline in pandas. It runs on raw GKG files, on article samples and in the tests.

Source: https://complexsystemsintelligence.github.io/gkgnet/auto_examples/02_bigquery/plot_03_pandas_twin.html

# The pandas twin and how large a sample must be

`gkgnet.local` implements the definitions of the BigQuery pipeline in pandas. It runs on raw GKG files, on article samples and in the tests. The bundled sample (a deterministic 10 % of the SDG-coded articles of 25 November 2026) was aggregated in BigQuery with all thresholds set to one; recomputing the aggregates locally must give exactly the same rows.

## Equivalence on real data

```Python
import matplotlib.pyplot as plt
import numpy as np

from gkgnet import datasets as ds
from gkgnet import local, [sdg_lens](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sdg_lens.html#gkgnet.sdg_lens), viz

lens = [sdg_lens](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sdg_lens.html#gkgnet.sdg_lens)()
art = [ds.articles](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.articles.html#gkgnet.datasets.articles)()
ref = [ds.sample_reference](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.sample_reference.html#gkgnet.datasets.sample_reference)()
ones = dict(hs_world=1, hs_region=1, te=1, ce_all=1, ce_group=1)
mine = [local.aggregate](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.local.aggregate.html#gkgnet.local.aggregate)(art, lens, thresholds=ones)
key = ["kind", "p", "a", "b", "c"]
ref["b"] = ref["b"].astype(int)
both = ref.merge(mine, on=key, suffixes=("_bq", "_py"))
print(len(ref), "BigQuery rows,", len(mine), "local rows,", (both.n_bq == both.n_py).sum(), "identical counts")
print("largest difference of mean tones:", float(np.abs(both.m_bq - both.m_py).max()))
idx = both.set_index(key)
[viz.plot_equivalence](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_equivalence.html#gkgnet.viz.plot_equivalence)(idx["n_py"], idx["n_bq"], title="Aggregate counts, 25 Nov 2026 sample")

```

![Aggregate counts, 25 Nov 2026 sample](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_03_pandas_twin_001.png)

```
40338 BigQuery rows, 40338 local rows, 40338 identical counts
largest difference of mean tones: 1.4210854715202004e-14

<Axes: title={'left': 'Aggregate counts, 25 Nov 2026 sample'}, xlabel='BigQuery', ylabel='pandas twin'>

```

## Parameter study: sample size

The full-day goal shares are known from the daily table. Subsamples of the 10 % sample show how the largest error of the 17 estimated shares shrinks with the number of articles. The dashed line is the same error for simple random samples of the day (simulated). The error levels off well above it: the 10 % sample was drawn deterministically with a hash function and contains groups of identical article records (up to 110 with the same codes, countries and tone); a sample that keeps or drops such groups together behaves like a cluster sample, whose error exceeds the binomial one.

```Python
d = [ds.daily](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.daily.html#gkgnet.datasets.daily)()
day = d[(d.region == "WORLD") & (d.date == "2026-11-25")].set_index("sdg").n
truth = day.drop(index=0) / day[0]
rng = [np.random.default_rng](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng)(0)
fracs = [0.02, 0.05, 0.1, 0.2, 0.5, 1.0]
err = 
for f in fracs:
    e = 
    for _ in range(20 if f < 1 else 1):
        s = art.sample(frac=f, random_state=int(rng.integers(1e9))) if f < 1 else art
        bits = [np.array](https://numpy.org/doc/stable/reference/generated/numpy.array.html#numpy.array)([[(m >> (g - 1)) & 1 for g in range(1, 18)] for m in s.sm])
        e.append(100 * np.abs(bits.mean(0) - truth.values).max())
    err.append(([np.mean](https://numpy.org/doc/stable/reference/generated/numpy.mean.html#numpy.mean)(e), [np.min](https://numpy.org/doc/stable/reference/generated/numpy.min.html#numpy.min)(e), [np.max](https://numpy.org/doc/stable/reference/generated/numpy.max.html#numpy.max)(e)))
err = [np.array](https://numpy.org/doc/stable/reference/generated/numpy.array.html#numpy.array)(err)
n = [np.array](https://numpy.org/doc/stable/reference/generated/numpy.array.html#numpy.array)(fracs) * len(art)
srs = [[np.mean](https://numpy.org/doc/stable/reference/generated/numpy.mean.html#numpy.mean)([100 * np.abs(rng.binomial(int(k), truth.values) / int(k) - truth.values).max() for _ in range(200)])
       for k in n]
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(5.4, 3.0))
ax.fill_between(n, err[:, 1], err[:, 2], color=[viz.BRAND](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.BRAND), alpha=0.15, lw=0)
ax.plot(n, err[:, 0], marker="o", ms=4, color=[viz.BRAND](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.BRAND), label="subsamples of the 10 % sample")
ax.plot(n, srs, color=[viz.GRAY](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.GRAY), lw=1, ls="--", label="simple random samples (simulated)")
ax.legend(frameon=False, fontsize=7.5)
ax.set_xscale("log")
ax.set_xlabel("articles in the sample (one day)", fontsize=8)
ax.set_ylabel("largest error of a goal share (pp)", fontsize=8)
ax.set_title("Sampling error of the goal shares", loc="left", fontsize=10)
[viz.finish](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.finish.html#gkgnet.viz.finish)(ax, grid="both")
print("error with the full 10% sample (pp):", round(err[-1, 0], 2))
[plt.show](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.show.html#matplotlib.pyplot.show)()

```

![Sampling error of the goal shares](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_03_pandas_twin_002.png)

```
error with the full 10% sample (pp): 1.2

```

**Total running time of the script:** (0 minutes 4.323 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
