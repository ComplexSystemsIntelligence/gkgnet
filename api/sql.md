> Validated SQL builders for the GDELT GKG on BigQuery. Design rule (from the 2026-11-29 pilot): scan the public GKG once with the cheapest column set that carries the needed information, materialise a slim article-level table in…

Source: https://complexsystemsintelligence.github.io/gkgnet/api/sql.html

# SQL builders

Validated SQL builders for the GDELT GKG on BigQuery.

Design rule (from the 2026-11-29 pilot): scan the public GKG **once** with the cheapest column set that carries the needed information, materialise a slim article-level table in the user’s own project, and compute every statistic and network from that table.

Measured on 2019 (BigQuery dry runs):

- original Mendeley column set (GKGRECORDID, SourceCommonName, DocumentIdentifier, V2Themes, V2Locations, V2Tone): ~245 GB per full-year scan;

- slim V1 column set (GKGRECORDID, Themes, Locations, V2Tone [+SourceCommonName]): ~109-112 GB;

- V1 vs V2 extraction differs for 0.014 % of articles (WB theme sets) and 0.4 % (type-4 location sets);

- statistics and networks from the slim table cost ~0.3 GB for a 12-day sample (vs 3.1 GB raw).

All builders return plain SQL strings (BigQuery Standard SQL). Every interpolated value is validated in `gkgnet._checks`.

Validated BigQuery SQL: one-scan lens extraction into compact tables, two-stage long-format aggregation, and the slim-table builders of the 2021 reproduction.

## Functions

| [`lens_extract_sql`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.lens_extract_sql.html#gkgnet.sql.lens_extract_sql)(lens[, start, end, days, ...]) | One scan of the public GKG -> compact lens table `d,tone,k,cs,sm,uu`. |
|---|---|
| [`lens_materialize_sql`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.lens_materialize_sql.html#gkgnet.sql.lens_materialize_sql)(dest, lens[, start, ...]) | `CREATEORREPLACETABLEdestCLUSTERBYdAS` + [`lens_extract_sql()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.lens_extract_sql.html#gkgnet.sql.lens_extract_sql). |
| [`lens_aggregate_sql`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.lens_aggregate_sql.html#gkgnet.sql.lens_aggregate_sql)(table, lens[, kinds, ...]) | Long-format aggregates `kind,p,a,b,c,n,m,x` from a compact lens table. |
| [`partition_filter`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.partition_filter.html#gkgnet.sql.partition_filter)([start, end, days]) | Partition-pruning predicate on `_PARTITIONTIME`. |
| [`sample_days`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.sample_days.html#gkgnet.sql.sample_days)(start, end[, every, offset]) | Systematic sample of days (e.g. one day per ~month) for cheap pilot estimates. |
| [`slim_select`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.slim_select.html#gkgnet.sql.slim_select)([start, end, days, keep_source, ...]) | Article-level slim extraction. |
| [`materialize_sql`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.materialize_sql.html#gkgnet.sql.materialize_sql)(dest, select_sql, *[, ...]) | `CREATEORREPLACETABLE` wrapper. |
| [`country_topic_sql`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.country_topic_sql.html#gkgnet.sql.country_topic_sql)(table, topics[, ...]) | Per country x topic statistics (cf. |
| [`country_group_sql`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.country_group_sql.html#gkgnet.sql.country_group_sql)(table, groups[, ...]) | Per country x topic *group* (e.g. SDG) statistics; an article counts once per group. |
| [`country_network_sql`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.country_network_sql.html#gkgnet.sql.country_network_sql)(table, topics[, ...]) | Country co-occurrence network (undirected, Source < Target) of articles on `topics`. |
| [`topic_network_sql`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.topic_network_sql.html#gkgnet.sql.topic_network_sql)(table, topics[, ...]) | Topic co-occurrence network with node totals (`SOURCE_TOTAL`, `TARGET_TOTAL`, `N_DOCS`). |
| [`daily_series_sql`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.daily_series_sql.html#gkgnet.sql.daily_series_sql)(table, topics[, loc_types, ...]) | Daily article counts and mean tone (per country), the basis of monitoring dashboards. |
| [`variants_summary_sql`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.variants_summary_sql.html#gkgnet.sql.variants_summary_sql)(table, topics[, ...]) | Compare location-type variants in one scan of the slim table (pilot query D1). |

## Constants

gkgnet.sql.GKG_TABLE

str(object=’’) -> str str(bytes_or_buffer[, encoding[, errors]]) -> str

Create a new string object from the given object. If encoding or errors is specified, then the object must expose a data buffer that will be decoded using the given encoding and error handler. Otherwise, returns the result of object.__str__() (if defined) or repr(object). encoding defaults to sys.getdefaultencoding(). errors defaults to ‘strict’.

gkgnet.sql.KINDS

Long-format output kinds of [`lens_aggregate_sql()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.lens_aggregate_sql.html#gkgnet.sql.lens_aggregate_sql) and [`gkgnet.local.aggregate()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.local.aggregate.html#gkgnet.local.aggregate).

gkgnet.sql.DEFAULT_THRESHOLDS
