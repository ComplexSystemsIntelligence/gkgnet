> Release history of gkgnet: new methods, changes and fixes in every version.

Source: https://complexsystemsintelligence.github.io/gkgnet/changelog.html

# Changelog

## Changelog

### 1.1 — 2026-11-29

Redesign in the house style of the toolbox family (fuzzyclust, graphclust, nocad, hatvis, spmviz, mvtsa, visibgraph, eqdisco).

- New `gkgnet.viz` subpackage: 25 figure functions for attention, interlinkages, countries, hypergraphs, topics and the pipeline, in the house palette with the official SDG colours; `gkgnet.plotting` keeps the four version 1.0 functions as aliases.

- New `network.topic_edge_table` and `network.top_k_backbone`; new `datasets.reproduction_2019` (published 2019 country totals of the 2021 package and the 12-day re-extraction).

- `__all__` and docstrings for every public name; matplotlib is now a core dependency.

- Example gallery of 24 sphinx-gallery scripts in eight sections, each ending with a parameter study; they run as notebooks (Binder, Colab) and produce every figure and listing of the book.

- Documentation rebuilt with the PyData theme: landing page with cards, installation, bundled data, gallery, interactive views, API reference generated from `__all__`, method lineage, book and citing pages.

- The book *Networks of News Attention in Python* rebuilt in the house layout (pdfLaTeX, Libertinus, Raleway, IBM Plex Mono, biblatex): data-generated cover, roadmaps, TikZ concept figures, algorithm boxes, summaries, generated appendices (API reference, example catalogue, method index and migration from the 2021 scripts); EPUB and web editions from the same sources.

- Two numbers of the 1.0 book corrected (NPMI of SDG 9–12 is 0.59, of SDG 2–13 0.14); the test suite now recomputes the numbers quoted in the book.

- Workflows as in the sister projects: tests, documentation and book on the gh-pages branch, book assets, release to PyPI with trusted publishing.

### 1.0 — 2026-11-29

First public release.

- Lens abstraction (numeric World Bank topics or full GDELT theme labels, up to 62 groups) with bitmask article encoding and mapping-aware co-occurrence; bundled SDG lens (Honti et al. 2021).

- One-scan lens extraction and two-stage long-format aggregation in BigQuery (`sql.lens_extract_sql`, `lens_materialize_sql`, `lens_aggregate_sql`).

- pandas twin (`local`) verified against BigQuery on a real article sample (40,338 aggregate rows).

- New analysis modules: `interlink`, `timeseries`, `multilayer`, `hypergraph`, `plotting`.

- Bundled data 2025-11-01 .. 2026-11-28 with manifest, executed SQL and checksums.

- Country lookup (FIPS ↔ ISO, UN regions) and default regions (HU, V4, EU27).

- Companion book (PDF, EPUB, web edition), Sphinx documentation and interactive gallery.

### 0.1.0.dev0 — 2026-11-29

Prototype: slim extraction, cost guard, 2019 reproduction of the 2021 data article.
