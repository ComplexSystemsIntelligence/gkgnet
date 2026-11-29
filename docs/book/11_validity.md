# Validity, reproduction and limits

> *A monitoring tool is only as good as our knowledge of what it measures. This chapter reports the reproduction of the 2021 results, summarises the checks built into the package, and lists the limits of news-based monitoring of the goals.*

## Reproducing the 2021 tables

Before building the package we reproduced the published 2019 country table of the 2021 data article (Honti et al. 2021) from a systematic sample of twelve days (one per month), scaling counts by the number of days. With all location types, the sample reproduced the published country totals with a Spearman correlation of 0.996 over 254 countries and an aggregate ratio of 0.969; for water (SDG 6) the correlation was 0.989. For Hungary the estimate was 724 829 articles against 733 408 published. The second published table, of country--topic pairs, matched the city location types (3 and 4) up to a constant factor of about 0.83. With the location type hard-coded in the published scripts (type 4 only) the United States receives no articles, so the published tables cannot have been produced with exactly those scripts. We could not reproduce the total of 5 624 192 SDG 6 articles reported in the article. These differences do not change the qualitative conclusions of 2021, but they show why every selection must be a logged parameter.

Two smaller findings from the pilots are relevant for users. Only about 1.5% of articles have a tone outside $\pm 10$, so thresholds such as "tone below $-10$" select a small and unusual minority. And 63% of the weight of the 2019 SDG 6 topic network came from taxonomy-implied edges, a share that the 2026 data confirm (Chapter 10).

## Checks built into the package

- **SQL validity**: all builders validate their inputs (dates, table names, prefixes, region codes) before interpolating them into SQL.

- **Equivalence**: the pandas twin reproduces the BigQuery aggregates of a real article sample exactly (Chapter 5); the test runs on every installation.

- **Provenance**: the bundled data come with the executed SQL, row counts, checksums, thresholds and scan costs in a manifest; tests verify the checksums.

- **Earlier engine**: the slim-table SQL of the first prototype is checked against a pandas reference through a DuckDB translation.

## Limits of news-based monitoring

- **Coverage**: GDELT monitors a large but not complete and not stable set of sources, with uneven coverage of languages and regions. Shares are more robust than counts, and trends within a unit more robust than comparisons between units.

- **Classification**: themes are assigned automatically; topic assignment errors and the breadth of the expert mapping propagate into goal shares. Goals are not comparable in absolute terms.

- **Mentions are not subjects**: a location or topic may be mentioned in passing; country statistics measure association with the news, not national performance.

- **Structural artefacts**: mapping-induced co-occurrence and taxonomy-implied co-tagging must be separated from content; the package provides tools for both, but co-tagging at the level of goals (as in the ICT and Digital Government example) can only be diagnosed, not removed, without article-level data.

- **Attention is not impact**: rising attention may reflect a crisis, a policy response or a single event. Anomalies and emerging pairs are prompts to read the articles.

## Outlook

The same pipeline can refresh a public monitoring page every month for about 80 GB of scanning, well inside the free tier. Natural extensions are lenses built from GDELT's own environmental themes, event-based baselines for anomalies, and linking attention to indicator data, joining the news view of this book with the indicator networks of our earlier work.

Honti, Gergely, Tímea Czvetkó, Viktor Sebestyén, and János Abonyi. 2021. "Data Describing the Relationship Between World News and Sustainable Development Goals." *Data in Brief* 36: 106978. <https://doi.org/10.1016/j.dib.2021.106978>.
