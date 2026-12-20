> Bundled sample data: twelve months (plus the latest weeks) of SDG news attention from the GKG.

Source: https://complexsystemsintelligence.github.io/gkgnet/api/datasets.html

# Data sets

Bundled sample data: twelve months (plus the latest weeks) of SDG news attention from the GKG.

All tables were produced on 2026-11-29 with [`gkgnet.sql.lens_materialize_sql()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.lens_materialize_sql.html#gkgnet.sql.lens_materialize_sql) and [`gkgnet.sql.lens_aggregate_sql()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.lens_aggregate_sql.html#gkgnet.sql.lens_aggregate_sql) (SDG lens, all location types) from the public table `gdelt-bq.gdeltv2.gkg_partitioned`. The window is 2025-11-01 to 2026-11-28: 79.9 million SDG-coded articles in 393 days. Provenance, row counts, checksums and the validation results are in [`manifest()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.manifest.html#gkgnet.datasets.manifest); the executed SQL is shipped in `gkgnet/data/sql`.

Loaders return tidy [`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame) objects:

| function | content |
|---|---|
| monthly() | month x unit (country or region) x SDG; `sdg=0` means any SDG |
| daily() | day x region (WORLD, HU, V4, EU27) x SDG |
| sdg_sets() | combinations of SDGs that appear together in articles (hyperedges) |
| sdg_pairs() | month x region x SDG pair; raw and content-supported co-occurrence |
| topic_nodes() | World Bank topics of the SDG lens with article counts |
| topic_edges() | co-occurrence of World Bank topics of the nexus SDGs (2, 3, 6, 7, 10, 13) |
| country_edges() | countries mentioned together, for all SDG news and for SDG 2, 6, 7, 13 |
| articles() | 1/10 sample of the SDG-coded articles of 2026-11-25 (article level) |
| reproduction_2019 | published 2019 country totals of the 2021 package and a 12-day re-extraction |

Data terms: GDELT data may be used and redistributed without restriction, provided the GDELT Project is cited with a link to [https://www.gdeltproject.org/](https://www.gdeltproject.org/). The WB->SDG mapping is CC BY 4.0 (Honti et al. 2021).

The bundled SDG news attention data, the article sample and the 2019 reproduction.

## Functions

| [`monthly`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.monthly.html#gkgnet.datasets.monthly)([complete_only]) | Columns: `month,unit,is_region,sdg,n,tone,n_neg`. |
|---|---|
| [`daily`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.daily.html#gkgnet.datasets.daily)() | Columns: `date,region,sdg,n,tone,n_neg` (`sdg=0`: any SDG). |
| [`sdg_sets`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.sdg_sets.html#gkgnet.datasets.sdg_sets)() | Columns: `region,mask,sdgs,size,n,tone,n_neg` (sets with >= 1000 articles worldwide, >= 100 in the regions). |
| [`sdg_pairs`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.sdg_pairs.html#gkgnet.datasets.sdg_pairs)() | Columns: `month,region,sdg_a,sdg_b,n,n_supported,tone`. |
| [`topic_nodes`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.topic_nodes.html#gkgnet.datasets.topic_nodes)() | Columns: `code,name,sdgs,n,tone,n_neg` for every World Bank topic of the lens. |
| [`topic_edges`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.topic_edges.html#gkgnet.datasets.topic_edges)() | Columns: `source,target,n,tone,n_neg` (World Bank topics of SDGs 2, 3, 6, 7, 10, 13; edges with >= 2000 articles). |
| [`country_edges`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.country_edges.html#gkgnet.datasets.country_edges)([sdg]) | Columns: `source,target,sdg,n,tone,n_neg`. |
| [`articles`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.articles.html#gkgnet.datasets.articles)([annotate]) | Article-level sample (2026-11-25): `d,tone,k,cs` (+ `sm,uu` with `annotate`). |
| [`sample_reference`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.sample_reference.html#gkgnet.datasets.sample_reference)() | BigQuery aggregates of [`articles()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.articles.html#gkgnet.datasets.articles) (all thresholds = 1), for equivalence tests. |
| [`reproduction_2019`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.reproduction_2019.html#gkgnet.datasets.reproduction_2019)() | Published 2019 country totals of the 2021 package next to a 12-day re-extraction. |
| [`long_table`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.long_table.html#gkgnet.datasets.long_table)([which]) | The raw long-format tables (`kind,p,a,b,c,n,m,x`) as exported from BigQuery. |
| [`manifest`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.manifest.html#gkgnet.datasets.manifest)() | Provenance of the bundled data: window, executed SQL, row counts, checksums, scan costs, validation. |
| [`sdg_label`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.sdg_label.html#gkgnet.datasets.sdg_label)(g[, short]) | `"SDG6Cleanwaterandsanitation"` (or `"SDG6"` with `short=True`). |

## Constants

gkgnet.datasets.REGIONS

Built-in immutable sequence.

If no argument is given, the constructor returns an empty tuple. If iterable is specified the tuple is initialized from iterable’s items.

If the argument is a tuple, the return value is the same object.
