# gkgnet — design contract

This document is the single source of truth for notation, API conventions and
code organisation. Every module, docstring, example and book chapter follows it.
The visual identity and the book conventions are shared with the sister projects
`fuzzyclust`, `graphclust`, `nocad`, `hatvis`, `spmviz`, `mvtsa`, `visibgraph` and
`eqdisco` (ComplexSystemsIntelligence).

## 1. Unified notation (docstrings, Sphinx and the book)

| Symbol | Meaning | Code name |
|---|---|---|
| $N$ | lens articles of a unit and period | `N` (column of `pair_table`), `n` of `sdg = 0` |
| $n_g$, $n_{ab}$ | articles mentioning goal $g$; goals $a$ and $b$ | `n_a`, `n_b`, `n` |
| $n^{\mathrm{sup}}_{ab}$ | content-supported co-occurrence | `n_supported` |
| $E_{ab}=n_a n_b/N$ | expected co-occurrence under independence | `expected` |
| $L_{ab}=n_{ab}/E_{ab}$ | lift (association strength) | `lift`, `lift_sup` |
| $\mathrm{NPMI}_{ab}=\log L_{ab}/(-\log(n_{ab}/N))$ | normalised PMI | `npmi`, `npmi_sup` |
| $G^2$ | log-likelihood ratio (signed) | `g2`, `g2_sup` |
| $1-n^{\mathrm{sup}}_{ab}/n_{ab}$ | mapping-induced share | `induced_share` |
| $K$ | lens codes of an article | `k` |
| $\mathcal{G}(c)$, $m_c$ | goals of code $c$ and their bitmask | `lens.masks[c]` |
| $\mathtt{sm}=\bigvee_{c\in K}m_c$ | goals touched by an article | `sm` |
| $\mathtt{tw}=\bigvee_{c<c'}(m_c\wedge m_{c'})$ | goals explained at least twice | (internal) |
| $\mathtt{uu}$ | masks of goals explained by one shared code only | `uu` |
| $s_g(t)=n_g(t)/n(t)$ | share of lens articles mentioning goal $g$ | `timeseries.shares` |
| $\tilde s_g(t)$ | weekday-adjusted share | `timeseries.weekday_adjust` |
| $z(t)$ | robust score against a trailing median and MAD | `anomalies(...)["z"]` |
| $\mathrm{RAI}_{u,g}=s_{u,g}/s_{\mathrm{ref},g}$ | relative attention | `multilayer.relative_attention` |
| $P_i$ | multiplex participation coefficient | `multilayer.participation` |
| $p_S$ | weighted support of a goal set $S$ | `hypergraph.supports` |
| $\kappa_{abc}=p_{abc}/\hat p_{abc}$ | higher-order gain (Kirkwood) | `hypergraph.higher_order_gain` |
| $\mathrm{conf}_{\max}=w_{ab}/\min(n_a,n_b)$ | maximal confidence of a topic edge | `CONF_MAX`, `flag_implied` |

Conventions:

* Goals (groups) are 1-based integers; group `0` means "any group" in every table.
* Units are FIPS 10-4 country codes or region names (`WORLD`, `HU`, `V4`, `EU27`);
  never join them with ISO codes without `geo.countries()`.
* Months are `"YYYY-MM"` strings; the running month is excluded by
  `monthly(complete_only=True)`.
* Every pair statistic exists for all co-occurrences and for content-supported
  co-occurrence (suffix `_sup`).
* Analyses take tidy pandas tables and return pandas objects; SQL builders return
  strings and validate every interpolated value; nothing is sent to BigQuery
  except through `bq.GKGSession`.

## 2. Code organisation

```
src/gkgnet/
  lens.py         Lens, sdg_lens, custom_lens; bitmask encoding of articles
  sql.py          SQL builders: lens extraction and aggregation, 2021 slim-table builders
  bq.py           GKGSession: dry run, byte caps, ledger, cache
  costs.py        measured column sizes, estimates, scenarios, prices
  local.py        pandas twin of the lens pipeline
  datasets.py     bundled data and loaders; data/ holds the files, the manifest and the executed SQL
  timeseries.py   shares, weekday adjustment, anomalies, lead-lag tests
  interlink.py    association measures of goal pairs, contrasts, emerging pairs
  multilayer.py   profiles, relative attention, similarity, layers, overlap, participation
  hypergraph.py   goal sets as hyperedges, supports, closed itemsets, higher-order gain
  network.py      normalisations, implied edges, backbones, GEXF export
  geo.py          location types, FIPS lookup, regions
  taxonomy.py, reference.py, validate.py   the 2021 package and its reproduction
  viz/            _style, attention, interlinks, countries, hypergraphs, topics, pipeline
  plotting.py     aliases of the version 1.0 plotting helpers
```

## 3. Examples and book

* Every example is a sphinx-gallery script `examples/<section>/plot_xx_name.py`
  with a docstring title, `# %%` cells, `# [snippet:name]` / `# [/snippet:name]`
  markers for the code printed in the book, and `plt.show()` at the end.
* Every example works on the bundled data (no Google account) and ends with a
  short parameter study.
* `book/build_figures.py` runs all scripts and writes their figures to
  `book/figures/<section>/<script>_<n>.pdf`; chapters include them with
  `\exfig` and the code with `\pysnippet`.
* Book chapters start with a roadmap box, explain concepts with TikZ figures,
  state algorithms in `algobox` and end their method sections with a
  `summarybox`. Every number quoted in the book is recomputed by
  `tests/test_book_numbers.py`.

## 4. Visual identity

Pannon blue `#285780` for structure, the Okabe–Ito palette for categories and the
official SDG colours for goals (`viz._style`, with darker line variants for
SDG 2, 6, 7 and 13), Raleway for display type, IBM Plex Mono for code (see
`book/cover/brand.tex` and `docs/_static/custom.css`). The logo is an article
whose topics link three goals: a weighted hyperedge with its pairwise links.
