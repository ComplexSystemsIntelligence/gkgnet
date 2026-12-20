> Empirical cost model for gdelt-bq.gdeltv2.gkg_partitioned (on-demand pricing). Numbers are BigQuery dry-run estimates measured on 2026-11-29 in the console (GB = 10^9 bytes as reported by the console).

Source: https://complexsystemsintelligence.github.io/gkgnet/api/costs.html

# Cost model

Empirical cost model for `gdelt-bq.gdeltv2.gkg_partitioned` (on-demand pricing).

Numbers are BigQuery dry-run estimates measured on 2026-11-29 in the console (GB = 10^9 bytes as reported by the console). Columnar billing: cost depends on the columns read and the partitions pruned, not on WHERE filters or on how many times a column is referenced in one query (verified: self-join / four-way UNION ALL of the same column is billed once).

Pricing at the time of writing: first 1 TiB per month free, then USD 6.25 per TiB (on-demand); always check the current price list.

Measured bytes per GKG column, estimates for windows and designs, prices.

## Functions

| [`estimate_gb`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.costs.estimate_gb.html#gkgnet.costs.estimate_gb)(columns, start, end) | Rough estimate by pro-rating 2019 per-column volumes; use `GKGSession.dry_run`for exact. |
|---|---|
| [`usd`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.costs.usd.html#gkgnet.costs.usd)(gb[, free_tib_left]) | On-demand price in USD of scanning `gb` gigabytes, after `free_tib_left` TiB of free tier. |
| [`scenario_table`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.costs.scenario_table.html#gkgnet.costs.scenario_table)([n_groups, analyses_per_group]) | Bytes processed for one full year (2019 volumes) under three designs. |

## Constants

gkgnet.costs.COLUMN_GB_2019

Full-year 2019 bytes per column (GB).

gkgnet.costs.SLIM_GB

Slim set (GKGRECORDID, Themes, Locations, V2Tone) for other periods (GB).

gkgnet.costs.SLIM_COLUMNS

Built-in immutable sequence.

If no argument is given, the constructor returns an empty tuple. If iterable is specified the tuple is initialized from iterable’s items.

If the argument is a tuple, the return value is the same object.

gkgnet.costs.MENDELEY_COLUMNS

Built-in immutable sequence.

If no argument is given, the constructor returns an empty tuple. If iterable is specified the tuple is initialized from iterable’s items.

If the argument is a tuple, the return value is the same object.

gkgnet.costs.USD_PER_TIB

Convert a string or number to a floating-point number, if possible.

gkgnet.costs.FREE_TIB_PER_MONTH

Convert a string or number to a floating-point number, if possible.

gkgnet.costs.ANALYSIS_GB_PER_12_DAYS

Measured on the 12-day slim table (2019 sample): bytes read by one analysis query.

gkgnet.costs.SLIM_TABLE_GB_PER_12_DAYS

Measured slim table size for 12 days (527,460,160 bytes, 3,451,241 rows).
