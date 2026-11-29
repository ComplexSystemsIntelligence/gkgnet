# gkgnet

[![tests](https://github.com/ComplexSystemsIntelligence/gkgnet/actions/workflows/ci.yml/badge.svg)](https://github.com/ComplexSystemsIntelligence/gkgnet/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/gkgnet.svg)](https://pypi.org/project/gkgnet/)
[![docs](https://img.shields.io/badge/docs-gallery%20%2B%20API-285780)](https://complexsystemsintelligence.github.io/gkgnet/)
[![book](https://img.shields.io/badge/book-PDF%20%C2%B7%20EPUB%20%C2%B7%20web-D55E00)](https://complexsystemsintelligence.github.io/gkgnet/book/index.html)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24648015.svg)](https://doi.org/10.5281/zenodo.24648015)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**Networks of news attention from the GDELT Global Knowledge Graph on Google BigQuery.**

`gkgnet` scans the public GDELT Global Knowledge Graph (GKG 2.1) once, keeps a compact table of the
articles that touch a *lens* — for example the expert mapping of World Bank topics to the 17
Sustainable Development Goals — and turns it into statistics, goal interlinkages, attention time
series, multilayer country comparisons and hypergraphs of goal combinations. Every BigQuery
computation has a pandas twin, verified against BigQuery on real data.

- Cost-guarded BigQuery pipeline: dry run, byte caps, ledger, Parquet cache; works in the free sandbox.
- Lenses with bitmask encoding of articles and **mapping-aware co-occurrence** (separates goal links
  produced by topics mapped to several goals from content).
- Bundled data: **79.9 million SDG-coded articles, 1 Nov 2025 – 28 Nov 2026**, extracted at no cost.
- Analyses: association measures (lift, NPMI, G²), weekday adjustment, robust anomalies, Granger-type
  lead–lag with FDR control, relative attention, multiplex layers, closed itemsets, higher-order gain,
  topic backbones.
- Companion book *News attention networks with gkgnet* (PDF, EPUB, web) and an interactive gallery.

```bash
pip install gkgnet                  # analysis, bundled data, raw GKG files
pip install "gkgnet[bigquery]"      # + BigQuery pipeline
```

Cite as: Abonyi, J., Czvetkó, T., Ficsor, A., Honti, G., Sebestyén, V. (2026). *gkgnet: networks of news attention from the GDELT Global Knowledge Graph*, version 1.0. Zenodo. https://doi.org/10.5281/zenodo.24648015

```python
from gkgnet import datasets as ds, interlink
t = interlink.pair_table(ds.sdg_pairs(), ds.monthly(), region="WORLD")
t.sort_values("npmi_sup", ascending=False)[["sdg_a", "sdg_b", "n_supported", "npmi_sup"]].head()
```

Documentation and book: <https://complexsystemsintelligence.github.io/gkgnet/>

## Authors

János Abonyi, Tímea Czvetkó, Attila Ficsor, Gergely Honti, Viktor Sebestyén —
Complex Systems Intelligence, University of Pannonia (www.abonyilab.com).

## Data, licences, acknowledgement

Software: MIT. Book text and figures: CC BY 4.0. GDELT data: The GDELT Project
(<https://www.gdeltproject.org/>), used and redistributed under its open terms with citation.
World Bank → SDG mapping: Honti, Czvetkó, Sebestyén, Abonyi (2021), *Data in Brief* 36:106978,
CC BY 4.0. Supported by the NKFIH OTKA grant 143482.
