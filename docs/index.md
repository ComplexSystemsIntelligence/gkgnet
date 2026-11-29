<div class="pe-band">
<h1>gkgnet</h1>
<p>Networks of news attention from the GDELT Global Knowledge Graph on Google BigQuery —
with the 17 Sustainable Development Goals as the bundled lens.</p>
</div>

**gkgnet** scans the public GDELT Global Knowledge Graph once, keeps a compact table of the articles
that touch a *lens* (for example the expert mapping of World Bank topics to the 17 SDGs), and turns it
into statistics, goal interlinkages, attention time series, multilayer country comparisons and
hypergraphs of goal combinations. Every BigQuery computation has a pandas twin, and the two are
verified against each other on real data.

```bash
pip install gkgnet              # analysis of the bundled data, raw GKG files
pip install "gkgnet[bigquery]"  # + cost-guarded BigQuery pipeline
```

```python
from gkgnet import datasets as ds, interlink
t = interlink.pair_table(ds.sdg_pairs(), ds.monthly(), region="HU")
t.sort_values("npmi_sup", ascending=False).head()
```

## What is in the box

- **Fresh data**: 79.9 million SDG-coded articles, 1 November 2025 – 28 November 2026, extracted on
  29 November 2026 inside the BigQuery free tier ([data description](data.md)).
- **The book** *News attention networks with gkgnet* — [web edition](book/index.md), [PDF](gkgnet-book.pdf) and [EPUB](gkgnet-book.epub).
- **Interactive gallery** of the case studies ([gallery](gallery/index.md)).
- **API reference** ([api](api.md)) · source on [GitHub](https://github.com/ComplexSystemsIntelligence/gkgnet) · [PyPI](https://pypi.org/project/gkgnet/) · DOI [10.5281/zenodo.24648015](https://doi.org/10.5281/zenodo.24648015).

![Goal networks, world and Hungary](_static/figures/fig_networks_world_hu.png)

## Three things the 2026 data show

1. Water news grew from 16% to 21% of SDG-coded coverage in July–August 2026 and became more strongly
   linked to climate, oceans, land and cities ([chapter 6](book/06_time.md), [chapter 7](book/07_interlinks.md)).
2. Up to 45% of the co-occurrence of some goal pairs (water–energy, poverty–inequality, climate–oceans)
   is produced by single topics mapped to both goals; gkgnet separates it from content ([chapter 3](book/03_lenses.md)).
3. The water–energy–climate nexus is discussed in pairs: articles covering all three goals are half as
   frequent as the pairwise links predict ([chapter 9](book/09_hypergraphs.md)).

```{toctree}
:maxdepth: 2
:hidden:

install
quickstart
data
gallery/index
book/index
api
citing
changelog
```
