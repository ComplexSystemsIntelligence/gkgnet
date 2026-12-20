# 5 The pipeline: one scan, compact tables, verified aggregates

> This chapter follows the data from the public table to the long-format aggregates that every analysis reads.

Source: https://complexsystemsintelligence.github.io/gkgnet/book/05-the-pipeline-one-scan-compact.html

## Chapter 5
The pipeline: one scan, compact tables, verified aggregates

This chapter follows the data from the public table to the long-format aggregates that every analysis reads. It shows the extraction query, explains why aggregation groups articles by their bitmask before it expands any goal, lists the seven kinds of output, and reports how the BigQuery and pandas implementations were checked against each other on real data. A closing study asks how large an article sample must be – and finds that its design matters as much as its size.

### 5.1 Overview

The pipeline has two stages in BigQuery and one on the analyst’s computer (fig. [5.1]). The public table is scanned once; everything else runs on a compact table in the user’s project and, after aggregation, on a few megabytes of long tables. The pandas twin produces the same long tables from raw GKG files or from article samples, without BigQuery.

![Figure 5.1](https://complexsystemsintelligence.github.io/gkgnet/book/main_web8x.svg)

Figure 5.1. The pipeline of gkgnet. The public table is scanned once into a compact table; aggregation produces small long-format tables; the pandas twin produces the same tables from raw files or samples. Byte counts are those of the bundled data.

### 5.2 Extraction

sql.lens_extract_sql builds a single query that reads Themes, Locations and V2Tone for a date range, keeps the lens codes of each article, looks up their goal masks in a constant array indexed by the code, and computes sm, tw and uu as in algorithm [3.1](https://complexsystemsintelligence.github.io/gkgnet/book/03-lenses-from-thousands-of-themes.html#x5-23005r1). Articles without any lens code are dropped. lens_materialize_sql wraps the query into a CREATE TABLE … CLUSTER BY d. The result has six columns: the date d, the tone, the codes k, the countries cs, and the masks sm and uu. For the bundled window it holds 79.9 million articles in 7.3 GB, on average 4.85 goals and 1.75 countries per article.

```
q = sql.lens_materialize_sql("my-project.gkg.sdg_week", lens, "2026-11-01", "2026-11-08")
print(re.sub(r"\[(\d+,){20,}\d+\]", "[...]", q))   # the two long inline arrays elided

```

Every value interpolated into SQL passes through a validator first – dates, table identifiers, prefixes, codes and region members – so that the builders cannot be used to inject SQL. The query built by the package is byte-identical to the one that produced the bundled data, which is shipped in gkgnet/data/sql.

### 5.3 Two-stage aggregation

A naive aggregation expands every article into its goals, goal pairs and country pairs, which multiplies 80 million rows by the number of goals or pairs. sql.lens_aggregate_sql instead groups articles by period, unit and bitmask first, summing counts and tones, and expands the bits only for the distinct masks (algorithm [5.1]). The number of distinct masks per month and unit is orders of magnitude smaller than the number of articles, and the cost of the query no longer depends on how many goals the lens has. The content-supported pair count needs the uu masks as well, so pairs are grouped by (sm,uu).

![Algorithm\special {t4ht^+}](https://complexsystemsintelligence.github.io/gkgnet/book/main_web9x.svg)

Seven kinds of output share one long format with the columns kind, p, a, b, c, n, m, x (table [5.1]). Thresholds keep the output small – for example, goal sets with at least 1000 articles worldwide; they are parameters and are recorded in the manifest of the bundled data.

Table 5.1. The seven kinds of long-format output.

| kind | content | rows (bundled) |
|---|---|---|
| cm | month×country or region×goal: articles, mean tone, negative articles | 59 871 |
| dd | day×region×goal | 28 296 |
| hs | goal sets (bitmasks) per region over the window | 12 249 |
| pc | month×region×goal pair:nandnsup | 7 072 |
| tn, te | topic nodes; topic edges among the codes of the focus goals | 852, 7 428 |
| ce | country co-mention edges, for all SDG news and for selected goals | 30 514 |

```
agg = sql.lens_aggregate_sql("my-project.gkg.sdg_week", lens, kinds=["cm", "dd", "hs", "pc"],
                             thresholds={"hs_world": 1000, "hs_region": 100})
print(sql.KINDS)
print(agg.count("GROUP BY"), "GROUP BY clauses,", len(agg), "characters")

```

Of the thresholds, the one of the goal sets matters most, because the number of distinct sets grows combinatorially with the number of goals an article touches. On the article sample of one day (fig. [5.2]), 2863 distinct sets occur; keeping those with at least ten articles leaves 313 sets that still represent three quarters of the articles. Section [11.2](https://complexsystemsintelligence.github.io/gkgnet/book/11-validity-reproduction-and-limits.html#provenance) repeats the study on the twelve-month table.

![Figure 5.2](https://complexsystemsintelligence.github.io/gkgnet/book/figures/02_bigquery/plot_02_sql_builders_1.png)

Figure 5.2. Distinct goal sets kept (left) and share of articles they represent (right) as a function of the minimum number of articles per set; pandas twin on the article sample of 25 November 2026. Produced by examples/02_bigquery/plot_02_sql_builders.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/02_bigquery/plot_02_sql_builders.ipynb)[Example `plot_02_sql_builders.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/02_bigquery/plot_02_sql_builders.html)

### 5.4 The pandas twin and its verification

local.aggregate implements the same definitions in pandas. It reads article frames built from raw GKG files (local.articles_from_gkg) or from the bundled sample. To verify that the two implementations agree, we drew a deterministic 10 % sample of the SDG-coded articles of 25 November 2026 (23 309 articles), exported it together with its BigQuery aggregates computed with all thresholds set to one, and recomputed the aggregates locally. All 40 338 aggregate rows matched: counts exactly, mean tones within 1.4×10−14 (fig. [5.3]); the per-article masks agreed for every article. The SQL builders of the package reproduce the executed extraction query byte for byte, and the aggregation builder, run again on the sample in BigQuery, returned identical row counts and sums for every kind. These checks are part of the test suite.

```
art = ds.articles()
ref = ds.sample_reference()
ones = dict(hs_world=1, hs_region=1, te=1, ce_all=1, ce_group=1)
mine = local.aggregate(art, lens, thresholds=ones)
key = ["kind", "p", "a", "b", "c"]
ref["b"] = ref["b"].astype(int)
both = ref.merge(mine, on=key, suffixes=("_bq", "_py"))
print(len(ref), "BigQuery rows,", len(mine), "local rows,", (both.n_bq == both.n_py).sum(), "identical counts")
print("largest difference of mean tones:", float(np.abs(both.m_bq - both.m_py).max()))

```

![Figure 5.3](https://complexsystemsintelligence.github.io/gkgnet/book/figures/02_bigquery/plot_03_pandas_twin_1.png)

Figure 5.3. Aggregate counts of the article sample computed by the pandas twin against those computed in BigQuery: all 40 338 rows are identical. Produced by examples/02_bigquery/plot_03_pandas_twin.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/02_bigquery/plot_03_pandas_twin.ipynb)[Example `plot_03_pandas_twin.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/02_bigquery/plot_03_pandas_twin.html)

### 5.5 How large must a sample be?

Samples are attractive: a 10 % sample of a year costs a tenth of the full extraction to store and to aggregate. The daily table gives the exact goal shares of 25 November 2026, so the article sample of that day can be judged against them (fig. [5.4]). Subsamples of the sample show the error of the 17 estimated shares falling with the number of articles – but it levels off at about 1.2 percentage points, about twice the error of simple random samples of the same size (0.6 points for 23 000 articles). The sample was drawn deterministically with a hash function, and it contains groups of identical article records (up to 110 articles with the same codes, countries and tone). A sample that keeps or drops such groups together behaves like a cluster sample, whose error exceeds the binomial one. For estimates from samples, the design of the sample matters as much as its size; the bundled long tables are therefore computed from all articles.

![Figure 5.4](https://complexsystemsintelligence.github.io/gkgnet/book/figures/02_bigquery/plot_03_pandas_twin_2.png)

Figure 5.4. Largest error of the 17 goal shares estimated from subsamples of the article sample of 25 November 2026 (line: mean, band: range of 20 draws) and from simulated simple random samples (dashed). Produced by examples/02_bigquery/plot_03_pandas_twin.py.

### 5.6 Refreshing the data

The script scripts/refresh_sample.py reruns the extraction and aggregation for the last twelve complete months and rebuilds the bundled files and their manifest. With the SDG lens a refresh reads about 80 GB and stays within the free tier; a monitoring page updated every month would scan less than a tenth of the free terabyte.

In a nutshell: From the Global Knowledge Graph to long tables

One query scans the public table and stores a clustered compact table with the date, tone, lens codes, countries and the bitmasks sm and uu of every article. The aggregation groups articles by period, unit and encoding before it expands any goal, so that its cost does not grow with the number of goals, and returns seven kinds of long-format output with recorded thresholds. The pandas twin computes the same tables from raw files or samples; on a real sample, all 40 338 aggregate rows agree exactly with BigQuery. In gkgnet: sql.lens_extract_sql, sql.lens_materialize_sql, sql.lens_aggregate_sql, local.articles_from_gkg, local.annotate, local.aggregate.
