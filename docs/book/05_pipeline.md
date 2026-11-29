# The pipeline: one scan, compact tables, verified aggregates

> *This chapter follows the data from the public table to the long-format aggregates that all analyses use, and reports how the BigQuery and pandas implementations were checked against each other on real data.*

<figure id="fig:pipeline">
<img src="../_static/figures/tikz_pipeline.png" />
<figcaption><strong>Figure 5.1.</strong> The <code>gkgnet</code> pipeline. The public GKG is scanned once; everything else runs on a compact table in the user’s project. The pandas twin produces the same long tables from raw GKG files or article samples.</figcaption>
</figure>

## Extraction

`sql.lens_extract_sql` builds a single query that reads `Themes`, `Locations` and `V2Tone` for a date range, keeps the lens codes of each article, looks up their goal masks in a constant array and computes `sm` and `uu` as in Chapter 3. Articles without any lens code are dropped. The result has six columns: date `d`, `tone`, codes `k`, countries `cs`, `sm` and `uu`. For the bundled window it holds 79.9 million articles in 7.3 GB, on average 4.85 goals and 1.75 countries per article.

## Two-stage aggregation

A naive aggregation would expand every article into its goals, goal pairs and country pairs. Instead, `sql.lens_aggregate_sql` first groups articles by period, unit and bitmask, summing counts and tones, and expands the bits only for the distinct masks. The number of distinct masks per month and unit is orders of magnitude smaller than the number of articles. Seven kinds of output share one long format with columns `kind, p, a, b, c, n, m, x`:

| kind       | content                                                                                |
|:-----------|:---------------------------------------------------------------------------------------|
| `cm`       | month $\times$ country or region $\times$ goal: articles, mean tone, negative articles |
| `dd`       | day $\times$ region $\times$ goal                                                      |
| `hs`       | goal sets (bitmasks) per region over the window                                        |
| `pc`       | month $\times$ region $\times$ goal pair: $n$ and $n_{\mathrm{sup}}$                   |
| `tn`, `te` | topic nodes; topic edges among the codes of selected goals                             |
| `ce`       | country co-mention edges, overall and for selected goals                               |

Thresholds keep the output small (for example, goal sets with at least 1000 articles worldwide); they are parameters and are recorded in the manifest of the bundled data.

## The pandas twin and its verification

`local.aggregate` implements the same definitions in pandas. It reads article frames built from raw GKG files (`local.articles_from_gkg`) or from the bundled sample. To verify that the two implementations agree, we drew a deterministic 10% sample of the SDG-coded articles of 25 November 2026 (23 309 articles), exported it together with its BigQuery aggregates computed with all thresholds set to one, and recomputed the aggregates locally. All 40 338 aggregate rows matched: counts exactly, mean tones within $1.4\times10^{-14}$. The per-article masks agreed for every article. The SQL builders of the package reproduce the executed extraction query byte for byte, and the aggregation builder, run again on the sample, returned identical row counts and sums for every kind. These checks are part of the test suite.

> **Method summary: from GKG to long tables**
>
> 1.  `lens_materialize_sql`: one scan of the public table into a clustered compact table.
>
> 2.  `lens_aggregate_sql`: group by period, unit and bitmask; expand bits; apply thresholds.
>
> 3.  Export the long tables (a few MB) and analyse them locally.
>
> 4.  For raw files or samples, `local.aggregate` gives the same tables without BigQuery.

## Refreshing the data

The script `scripts/refresh_sample.py` reruns the extraction and aggregation for the last twelve complete months and rebuilds the bundled files and their manifest. With the SDG lens a refresh reads about 80 GB and stays within the free tier.
