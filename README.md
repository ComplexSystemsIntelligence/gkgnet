<p align="center"><img src="https://raw.githubusercontent.com/ComplexSystemsIntelligence/gkgnet/main/docs/_static/banner.png" alt="gkgnet: networks of news attention from the GDELT Global Knowledge Graph"></p>

# gkgnet: networks of news attention from the GDELT Global Knowledge Graph

[![tests](https://github.com/ComplexSystemsIntelligence/gkgnet/actions/workflows/ci.yml/badge.svg)](https://github.com/ComplexSystemsIntelligence/gkgnet/actions/workflows/ci.yml)
[![docs](https://img.shields.io/badge/docs-gallery%20%2B%20API-285780)](https://complexsystemsintelligence.github.io/gkgnet)
[![book](https://img.shields.io/badge/book-PDF%20%C2%B7%20EPUB%20%C2%B7%20web-D55E00)](https://complexsystemsintelligence.github.io/gkgnet/book.html)
[![PyPI](https://img.shields.io/pypi/v/gkgnet.svg)](https://pypi.org/project/gkgnet/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24648014.svg)](https://doi.org/10.5281/zenodo.24648014)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/ComplexSystemsIntelligence/gkgnet/blob/main/LICENSE)

**gkgnet** turns the GDELT Global Knowledge Graph — the world's online news, tagged
every fifteen minutes with themes, locations and tone — into statistics and networks
of public attention. It scans the public table on Google BigQuery once, keeps a
compact record of the articles that touch a *lens* (the expert mapping of World Bank
topics to the 17 Sustainable Development Goals of Honti, Czvetkó, Sebestyén and
Abonyi, 2021, is bundled), and computes everything else from that record: attention
time series, goal interlinkages that separate content from artefacts of the mapping,
country profiles and multilayer networks, hypergraphs of goal combinations and topic
backbones. Every BigQuery computation has a pandas twin, verified against BigQuery on
real data, and twelve months of SDG news attention — 79.9 million articles, 1 November
2025 to 28 November 2026 — ship with the package.

How does gkgnet compare with other tools for the GDELT Global Knowledge Graph? See [choosing a package](https://complexsystemsintelligence.github.io/gkgnet/choosing.html).

| Module | Contents |
|---|---|
| `gkgnet.lens` | lenses of up to 62 groups over World Bank topics or GDELT themes; bitmask encoding of articles (`sm`, `uu`); mapping-induced and content-supported co-occurrence; the bundled SDG lens and `custom_lens` |
| `gkgnet.sql`, `gkgnet.bq`, `gkgnet.costs` | validated SQL builders for one-scan extraction into clustered compact tables and two-stage long-format aggregation; a cost-guarded session with dry runs, byte caps, ledger and Parquet cache; measured column costs, estimates and design scenarios |
| `gkgnet.local` | the pandas twin of the pipeline for raw GKG files and article samples, identical to BigQuery on a real sample |
| `gkgnet.datasets` | bundled monthly, daily, pair, goal-set, topic and country tables, an article-level sample, the 2019 reproduction table and a provenance manifest with the executed SQL and checksums |
| `gkgnet.timeseries` | shares, multiplicative weekday adjustment, robust anomalies (trailing median and MAD), Granger-type lead–lag tests with BIC lags and Benjamini–Hochberg control, cross-correlation |
| `gkgnet.interlink` | lift, PMI, NPMI, Jaccard and signed G² of goal pairs from raw and content-supported co-occurrence; mapping-induced shares; regional contrasts; emerging pairs |
| `gkgnet.multilayer` | goal profiles, relative attention (Balassa index), centred-cosine similarity and k-NN graphs, goal layers of the country co-mention network, layer overlap, multiplex participation |
| `gkgnet.hypergraph` | goal sets as weighted hyperedges, coverage, size distribution, weighted supports, closed itemsets, higher-order gain (Kirkwood), clique expansion |
| `gkgnet.network` | normalisations (Jaccard, cosine, lift, PMI, maximal confidence), taxonomy-implied edges, top-k and disparity backbones, GEXF export |
| `gkgnet.geo`, `gkgnet.taxonomy`, `gkgnet.reference`, `gkgnet.validate` | location types and presets, FIPS–ISO lookup, regions; the published 2021 package and the reproduction of its tables |
| `gkgnet.viz` | matplotlib views of all of the above in the house style, with the official SDG colours |

## Installation

```bash
pip install gkgnet                 # pandas, numpy, scipy, networkx, matplotlib; bundled data
pip install "gkgnet[bigquery]"     # + google-cloud-bigquery for the extraction pipeline
pip install "gkgnet[all]"          # + plotly for the interactive views
```

## Quick start

```python
from gkgnet import datasets as ds, interlink, timeseries as ts, viz

# attention over time: water, food, energy and climate, weekday-adjusted
share = ts.weekday_adjust(ts.shares(ds.daily(), "WORLD"))
viz.plot_share_lines(share, [2, 6, 7, 13], rolling=7)

# interlinkages from content-supported co-occurrence, Hungary, twelve complete months
months = sorted(ds.monthly(complete_only=True).month.unique())
t = interlink.pair_table(ds.sdg_pairs(), ds.monthly(), "HU", months)
print(t.nlargest(5, "npmi_sup")[["sdg_a", "sdg_b", "npmi_sup", "induced_share"]])

# your own extraction (needs a Google Cloud project; a free BigQuery sandbox is enough)
from gkgnet import bq, sql, sdg_lens
s = bq.GKGSession(project="my-project", max_gb_per_query=100)
q = sql.lens_materialize_sql("my-project.gkg.sdg_2026", sdg_lens(), "2025-11-01", "2026-11-29")
print(s.estimate_gb(q))            # free dry run: about 79 GB
```

## Documentation and book

* Documentation, gallery of 24 examples, interactive views and API reference:
  <https://complexsystemsintelligence.github.io/gkgnet>
* Book *Networks of News Attention in Python: Monitoring the Sustainable Development
  Goals with the GDELT Global Knowledge Graph* (PDF, EPUB, web), built from the same
  example scripts: <https://complexsystemsintelligence.github.io/gkgnet/book.html>

## Citing

J. Abonyi, T. Czvetkó, A. Ficsor, G. Honti, V. Sebestyén, *gkgnet: networks of news
attention from the GDELT Global Knowledge Graph*, 2026. Zenodo,
[doi:10.5281/zenodo.24648014](https://doi.org/10.5281/zenodo.24648014) (all versions) —
together with the data article of the mapping: G. Honti, T. Czvetkó, V. Sebestyén,
J. Abonyi, *Data in Brief* 36 (2021) 106978,
[doi:10.1016/j.dib.2021.106978](https://doi.org/10.1016/j.dib.2021.106978). See
`CITATION.cff` and the method lineage page of the documentation.

## Data and acknowledgement

GDELT data: The GDELT Project (<https://www.gdeltproject.org/>), used and redistributed
under its open terms with citation. World Bank → SDG mapping: CC BY 4.0. The research
summarized in this package was supported by the National Research, Development and
Innovation Office of Hungary (NKFIH) through the OTKA 143482 project. The package is
maintained by the Complex Systems Intelligence group
([abonyilab.com](https://www.abonyilab.com)) of the University of Pannonia, Veszprém.

## License

MIT (software); the book is published under CC BY 4.0.
