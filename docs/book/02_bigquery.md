# The Global Knowledge Graph on BigQuery

> *BigQuery bills by the bytes of the columns a query reads, so the design of every query starts with a cost model. This chapter describes the public GKG table, the measured cost of its columns, the limits of the free sandbox and the cost guard of `gkgnet`.*

## The public table

The GKG is published as `gdelt-bq.gdeltv2.gkg_partitioned`, with one partition per ingestion day addressed by the pseudo-column `_PARTITIONTIME`. A filter on this column prunes partitions before any byte is read; without it every query scans the whole history. The table is current: in our checks the newest records were less than an hour old.

Each article has a few dozen columns. `gkgnet` reads at most four of them. `Themes` holds the theme labels separated by semicolons; `Locations` holds location blocks of the form `type#name#country#adm1#lat#lon#feature`; `V2Tone` starts with the average tone of the article. The version-2 columns (`V2Themes`, `V2Locations`) add character offsets and are about twice as large. In a one-day test on 2019 data the theme sets extracted from the two versions differed for 0.014% of articles and the city-level location sets for 0.4%, so the cheaper version-1 columns are the default.

## What a scan costs

BigQuery's on-demand price is USD 6.25 per TiB scanned, and the first TiB of every month is free (Google Cloud 2026). A column referenced several times in one query is billed once. Dry runs, which report the bytes a query would read, are free. Table 2.1 lists the measured size of the relevant columns for 2019; the column set used for the SDG lens (`Themes`, `Locations`, `V2Tone`) costs about 0.19 GB per day in 2025–2026.

| Column             |   GB | Column      |    GB |
|:-------------------|-----:|:------------|------:|
| GKGRECORDID        |  3.1 | Themes      |  72.4 |
| DATE               |  1.2 | V2Themes    | 153.4 |
| SourceCommonName   |  2.2 | Locations   |  19.6 |
| DocumentIdentifier | 14.8 | V2Locations |  57.5 |
| V2Tone             | 14.3 | GCAM        |  1230 |

**Table 2.1.** Bytes scanned per column for the full year 2019 (BigQuery dry runs).

The extraction behind the bundled data read 79 GB for 393 days, and the two aggregation queries read 2.3 and 6.8 GB from the compact table. The whole pipeline, including test runs, stayed far below the free terabyte; on a billed account the extraction would cost about USD 0.48. The original 2021 column set, with the version-2 columns and the document URL, would read about 245 GB for a year, and the emotion dictionary column `GCAM` alone more than a terabyte.

## The sandbox

A BigQuery sandbox needs no billing account. It allows 10 GB of storage, and every table and partition expires 60 days after creation, where for a date-partitioned table the clock starts at the partition date. A compact table partitioned by publication date is therefore emptied at once when it holds older data, which happened in our first pilot. `gkgnet` clusters compact tables by date instead of partitioning them. Clustering keeps the pruning benefit: a query of one day of the bundled 7.3 GB table read 40 MB.

## The cost guard

Every query that `gkgnet` sends goes through `GKGSession`. The session first runs a dry run, refuses queries above a per-query or per-session cap, passes the cap to BigQuery as `maximum_bytes_billed` so that the server enforces it as well, writes each job to a ledger and caches results as Parquet files, so that repeated analyses cost nothing.

    from gkgnet import bq, sql, sdg_lens

    s = bq.GKGSession(project="my-project", max_gb_per_query=100)
    q = sql.lens_materialize_sql("my-project.gkg.sdg_2026", sdg_lens(),
                                 "2025-11-01", "2026-11-29")
    print(s.estimate_gb(q))       # free dry run
    s.execute(q)                   # one scan, ~79 GB

> **Method summary: cost-aware design**
>
> 1.  Read only the columns the analysis needs; prefer version-1 columns.
>
> 2.  Always filter on `_PARTITIONTIME`; dry-run before running.
>
> 3.  Scan the public table once and store a compact table in your project.
>
> 4.  Cluster (do not partition) compact tables in the sandbox.
>
> 5.  Compute every statistic from the compact table, cache results locally.

Google Cloud. 2026. "BigQuery Pricing." <https://cloud.google.com/bigquery/pricing>.
