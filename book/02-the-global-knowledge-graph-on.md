# 2 The Global Knowledge Graph on BigQuery

> BigQuery bills the bytes of the columns a query reads, not the rows it returns, so the design of every query starts with a cost model.

Source: https://complexsystemsintelligence.github.io/gkgnet/book/02-the-global-knowledge-graph-on.html

## Chapter 2
The Global Knowledge Graph on BigQuery

BigQuery bills the bytes of the columns a query reads, not the rows it returns, so the design of every query starts with a cost model. This chapter describes the public table of the Global Knowledge Graph, the measured cost of its columns, the consequences for the design of an analysis, the pitfalls of the free sandbox and the cost guard through which gkgnet sends every query.

### 2.1 The public table

The GKG is published as gdelt-bq.gdeltv2.gkg_partitioned, with one partition per ingestion day addressed by the pseudo-column _PARTITIONTIME. A filter on this column prunes partitions before any byte is read; without it, every query scans the whole archive since 2015. The table is current: in our checks the newest records were less than an hour old.

Each article has a few dozen columns, and gkgnet reads at most four of them. Themes holds the theme labels separated by semicolons; Locations holds location blocks of the form type#name#country#adm1#lat#lon#feature; V2Tone starts with the average tone of the article. The version-2 columns V2Themes and V2Locations add the character offsets of every mention and are two to three times larger. In a one-day test on 2019 data the World Bank topic sets extracted from the two versions differed for 28 of 203 223 articles (0.014 %) and the city-level location sets for 431 of 100 541 (0.4 %), so the cheaper version-1 columns are the default.

### 2.2 What a scan costs

BigQuery’s on-demand price is USD 6.25 per TiB scanned, and the first TiB of every month is free [[14]]. Billing is columnar (fig. [2.1]): a query pays for every column it references, in every partition it touches, regardless of how many rows its WHERE clause keeps; a column referenced several times in one query – even in a self-join – is billed once. Dry runs, which report the bytes a query would read, are free. Table [2.1] lists the measured size of the relevant columns for the year 2019.

![Figure 2.1](https://complexsystemsintelligence.github.io/gkgnet/book/main_web2x.svg)

Figure 2.1. Columnar billing and partition pruning. A query that reads Themes, Locations and V2Tone for three days pays for these three columns in these three partitions (shaded), however few rows survive its filters.

Table 2.1. Bytes scanned per column for the full year 2019 (BigQuery dry runs, GB).

| Column | GB | Column | GB | Column | GB |
|---|---|---|---|---|---|
| GKGRECORDID | 3.1 | Themes | 72.4 | V2Persons | 7.1 |
| DATE | 1.2 | V2Themes | 153.4 | V2Organizations | 10.6 |
| SourceCommonName | 2.2 | Locations | 19.6 | AllNames | 32.1 |
| DocumentIdentifier | 14.8 | V2Locations | 57.5 | Quotations | 2.0 |
| V2Tone | 14.3 |  |  | GCAM | 1230 |

The column set of the lens pipeline (Themes, Locations, V2Tone) costs about 0.2 GB per day in 2025–2026. The extraction behind the bundled data read 79 GB for 393 days, and the two aggregation queries read 2.3 and 6.8 GB from the compact table; on a billed account the extraction would cost under half a dollar. The column set of the 2021 scripts, with the version-2 columns and the document URL, reads about 245 GB for a year, and the emotion dictionary column GCAM alone more than a terabyte. The module gkgnet.costs turns the measurements into estimates; they use the 2019 volumes, which are about a third higher than those of 2025, and are therefore conservative.

```
cols = ["Themes", "Locations", "V2Tone"]
gb = costs.estimate_gb(cols, "2025-11-01", "2026-11-29")
print(f"lens columns, 393 days: {gb:.0f} GB (2019 volumes), USD {costs.usd(gb):.2f} on a billed account")
orig = costs.estimate_gb(costs.MENDELEY_COLUMNS, "2019-01-01", "2020-01-01")
print(f"2021 column set, one year: {orig:.0f} GB")

```

### 2.3 Designs and their cost

Because a scan is paid by the column and the partition, the expensive part of an analysis is the number of times it scans the public table. The 2021 scripts ran one query per analysis and per topic set, each of which scanned the year again. Figure [2.2] compares four designs for one year, 17 goals and three analyses per goal. Running the original scripts for every goal reads 12.5 TB, more than twelve months of free tier. Scanning once into a compact table and computing every analysis on that table reads 0.6 TB; grouping all goals into one query per analysis type, which the bitmask encoding of chapter [3](https://complexsystemsintelligence.github.io/gkgnet/book/03-lenses-from-thousands-of-themes.html#lenses-from-thousands-of-themes-to-a-few-goals) makes possible, reads 0.14 TB. Figure [2.3] shows how the cost of one extraction grows with the window: a whole year of the lens columns stays well inside one month of free tier.

![Figure 2.2](https://complexsystemsintelligence.github.io/gkgnet/book/figures/02_bigquery/plot_01_cost_model_2.png)

Figure 2.2. Bytes scanned for one year (2019 volumes), 17 goals and three analyses per goal under four designs; the dashed line is the monthly free tier. Produced by examples/02_bigquery/plot_01_cost_model.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/02_bigquery/plot_01_cost_model.ipynb)[Example `plot_01_cost_model.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/02_bigquery/plot_01_cost_model.html)

![Figure 2.3](https://complexsystemsintelligence.github.io/gkgnet/book/figures/02_bigquery/plot_01_cost_model_3.png)

Figure 2.3. Estimated bytes of one extraction as a function of the window, for the lens column set and for the column set of the 2021 scripts. Produced by examples/02_bigquery/plot_01_cost_model.py.

### 2.4 The sandbox

A BigQuery sandbox needs no billing account. It offers 10 GB of storage and 1 TiB of queries per month, and every table and partition expires 60 days after creation – where for a date-partitioned table the clock starts at the partition date. A compact table partitioned by publication date is therefore emptied at once when it holds older data, which happened in our first pilot: the table was created without error and contained no rows.

Cluster, do not partition, in the sandbox

gkgnet clusters compact tables by date (CLUSTER BY d) instead of partitioning them. Clustering keeps most of the pruning benefit – a query of one day of the bundled 7.3 GB compact table read 40 MB – and the expiry clock of a clustered table starts when the table is created. Copy results you want to keep out of the sandbox within 60 days; the bundled long tables are a few megabytes.

### 2.5 The cost guard

Every query that gkgnet sends goes through a GKGSession (algorithm [2.1]). The session dry-runs the query, refuses it before any byte is billed if it exceeds the per-query cap or the remaining session budget, passes the cap to BigQuery as maximum_bytes_billed so that the server enforces it as well, writes the job to a ledger and caches the result as a Parquet file, so that repeating an analysis costs nothing.

![Algorithm\special {t4ht^+}](https://complexsystemsintelligence.github.io/gkgnet/book/main_web3x.svg)

bq.GKGSession(project, max_gb_per_query=50, max_gb_per_session=200, cache_dir=None, ledger_path=None, sandbox=False)

estimate_gb(sql) returns the dry-run estimate; query(sql) runs a SELECT within the caps and returns a DataFrame; execute(sql) runs DDL such as the CREATE TABLE of an extraction (scripts cannot be dry-run reliably, so estimate the SELECT part first); spent_gb() reports the session total. Credentials come from the Google Cloud default (gcloud auth application-default login, or the Colab authentication).

In a nutshell: Cost-aware design

BigQuery bills the referenced columns of the selected partitions. Read only the columns the analysis needs and prefer the version-1 columns; always filter on _PARTITIONTIME and dry-run before running; scan the public table once into a compact table and compute every statistic from it; in the sandbox, cluster rather than partition; cache results locally. A twelve-month extraction with the SDG lens reads about 80 GB, and the analyses of this book read less than 10 GB more. In gkgnet: bq.GKGSession, costs.estimate_gb, costs.scenario_table, costs.usd.
