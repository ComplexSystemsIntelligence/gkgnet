# The bundled data

| item | value |
|---|---|
| source | `gdelt-bq.gdeltv2.gkg_partitioned` (columns Themes, Locations, V2Tone) |
| window | 1 November 2025 – 28 November 2026 (393 days) |
| extracted | 29 November 2026 |
| articles | 79,873,737 SDG-coded articles (average 203,000 per day) |
| lens | World Bank → SDG mapping, 1120 topics, 1601 topic–goal pairs (Honti et al. 2021, CC BY 4.0) |
| locations | all GKG location types (1–5), FIPS 10-4 country codes |
| regions | WORLD, HU, V4 (HU, PL, EZ, LO), EU27 |
| cost | 79 GB extraction + 9 GB aggregation; within the free tier |

Loaders (`gkgnet.datasets`): `monthly`, `daily`, `sdg_sets`, `sdg_pairs`, `topic_nodes`,
`topic_edges`, `country_edges`, `articles` (a 1/10 sample of 25 November 2026) and `manifest`.
The executed SQL is in `gkgnet/data/sql/`; checksums and row counts are in `MANIFEST.json` and are
verified by the tests.

**Terms.** GDELT data may be used and redistributed without restriction provided the GDELT Project is
cited with a link to <https://www.gdeltproject.org/>. The mapping is CC BY 4.0. The country lookup
uses the open `datasets/country-codes` package and the NOAA list of FIPS codes.

**Refresh.** `python scripts/refresh_sample.py --project my-project --dataset gkg` rebuilds the files
for the last twelve complete months (about 80 GB scanned).
