> Twelve complete months (and the first 28 days of November 2026) of news attention to the 17 Sustainable Development Goals, extracted on 29 November 2026 from the public GKG table with the SDG lens and aggregated with the…

Source: https://complexsystemsintelligence.github.io/gkgnet/data.html

# The bundled data

Twelve complete months (and the first 28 days of November 2026) of news attention to the 17 Sustainable Development Goals, extracted on 29 November 2026 from the public GKG table with the SDG lens and aggregated with the package’s own SQL.

| source | `gdelt-bq.gdeltv2.gkg_partitioned`, columns `Themes`, `Locations`and `V2Tone` |
|---|---|
| window | 1 November 2025 – 28 November 2026 (393 days) |
| articles | 79,873,737 SDG-coded articles (on average 203,000 per day); 4.85 goals and 1.75 countries per article |
| lens | World Bank -> SDG mapping of Honti et al. (2021): 1120 topics, 1601 topic-goal pairs (CC BY 4.0) |
| locations | all GKG location types (1-5); FIPS 10-4 country codes with an ISO lookup |
| regions | WORLD, HU, V4 (HU, PL, EZ, LO), EU27 |
| scan cost | 79 GB extraction, 2.3 + 6.8 GB aggregation; within the free tier of a BigQuery sandbox |

## Loaders

| function | content |
|---|---|
| [`monthly()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.monthly.html#gkgnet.datasets.monthly) | month x unit (country or region) x goal; `sdg=0` counts all SDG-coded articles |
| [`daily()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.daily.html#gkgnet.datasets.daily) | day x region x goal |
| [`sdg_pairs()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.sdg_pairs.html#gkgnet.datasets.sdg_pairs) | month x region x goal pair, raw and content-supported co-occurrence |
| [`sdg_sets()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.sdg_sets.html#gkgnet.datasets.sdg_sets) | goal sets (hyperedges) with at least 1000 articles worldwide, 100 in the regions |
| [`topic_nodes()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.topic_nodes.html#gkgnet.datasets.topic_nodes), [`topic_edges()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.topic_edges.html#gkgnet.datasets.topic_edges) | World Bank topics and their co-occurrence among the topics of SDG 2, 3, 6, 7, 10 and 13 |
| [`country_edges()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.country_edges.html#gkgnet.datasets.country_edges) | countries mentioned together, for all SDG news and for SDG 2, 6, 7 and 13 |
| [`articles()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.articles.html#gkgnet.datasets.articles) | a deterministic 10 % sample of the SDG-coded articles of 25 November 2026 (article level) |
| [`sample_reference()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.sample_reference.html#gkgnet.datasets.sample_reference) | the BigQuery aggregates of that sample (all thresholds = 1), for equivalence tests |
| [`reproduction_2019()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.reproduction_2019.html#gkgnet.datasets.reproduction_2019) | the published 2019 country totals of the 2021 package and a 12-day re-extraction |
| [`manifest()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.manifest.html#gkgnet.datasets.manifest) | provenance: window, lens, thresholds, scan costs, row counts, checksums, validation results |

The executed SQL is shipped in `gkgnet/data/sql`; the checksums of the data files are verified by the tests and in the [provenance example](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/08_validation/plot_02_provenance.html).

## Terms and refresh

GDELT data may be used and redistributed without restriction provided that the GDELT Project is cited with a link to [https://www.gdeltproject.org/](https://www.gdeltproject.org/). The mapping is CC BY 4.0. The country lookup uses the open `datasets/country-codes` package and the NOAA list of FIPS codes.

`pythonscripts/refresh_sample.py--projectmy-project--datasetgkg` reruns the extraction and aggregation for the last twelve complete months and rebuilds the files and their manifest (about 80 GB scanned).
