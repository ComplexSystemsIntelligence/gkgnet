# 11 Validity, reproduction and limits

> A monitoring tool is only as good as our knowledge of what it measures. This chapter reports the reproduction of the 2021 tables, describes the provenance record and the checks built into the package, and lists the limits of…

Source: https://complexsystemsintelligence.github.io/gkgnet/book/11-validity-reproduction-and-limits.html

## Chapter 11
Validity, reproduction and limits

A monitoring tool is only as good as our knowledge of what it measures. This chapter reports the reproduction of the 2021 tables, describes the provenance record and the checks built into the package, and lists the limits of news-based monitoring of the goals. It ends with an outlook on what the same pipeline can do next.

### 11.1 Reproducing the 2021 tables

Before building the package we reproduced the published 2019 country table of the 2021 data article [[1]] from a systematic sample of twelve days – the 15th of every month – and scaled the counts by 365∕12. validate.compare_totals reports the aggregate ratio, the rank (Spearman) and log (Pearson) correlations and the distribution of the per-country ratios.

```
res = validate.compare_totals(rep.sample_total.dropna(), rep.published_total.dropna(), scale=365 / 12)
print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in res.items()
       if k in ("n_common", "aggregate_ratio", "spearman", "pearson_log", "ratio_median")})
print("Hungary:", int(rep.loc["HU", "sample_total"] * 365 / 12), "estimated,",
      int(rep.loc["HU", "published_total"]), "published")

```

With all location types, the sample reproduced the published country totals with a Spearman correlation of 0.996 over 254 countries and an aggregate ratio of 0.969 (fig. [11.1]); for the topic Water (WB 137) the correlation was 0.989. For Hungary the estimate was 724 829 articles against 733 408 published. The ratio of published to estimated totals scatters around one for small countries, whose day samples are noisy, and settles slightly below one for the large ones (fig. [11.2]). The second published table, of country–topic pairs, matched the city location types (3 and 4) up to a constant factor of about 0.83. With the location type hard-coded in the published scripts (type 4 only) the United States receives no articles (table [4.1](https://complexsystemsintelligence.github.io/gkgnet/book/04-where-the-news-is-about.html#location-types-and-country-statistics)), so the published tables cannot have been produced with exactly those scripts. We could not reproduce the total of 5 624 192 SDG 6 articles reported in the article. These differences do not change the qualitative conclusions of 2021, but they show why every selection must be a logged parameter.

![Figure 11.1](https://complexsystemsintelligence.github.io/gkgnet/book/figures/08_validation/plot_01_reproduction_2019_1.png)

Figure 11.1. Published 2019 country totals of the 2021 package against the scaled re-extraction from twelve days of 2019, for all articles with a World Bank topic (left) and for the topic Water (right). Produced by examples/08_validation/plot_01_reproduction_2019.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/08_validation/plot_01_reproduction_2019.ipynb)[Example `plot_01_reproduction_2019.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/08_validation/plot_01_reproduction_2019.html)

![Figure 11.2](https://complexsystemsintelligence.github.io/gkgnet/book/figures/08_validation/plot_01_reproduction_2019_2.png)

Figure 11.2. Interquartile range of the published/estimated ratio of the country totals as a function of the minimum size of a country. Produced by examples/08_validation/plot_01_reproduction_2019.py.

Two smaller findings of the pilots matter for users. In the SDG 6 articles of the 2019 sample only 1.5 % have a tone outside ±10, so thresholds such as “tone below −10”, used for the counts of negative news in 2021, select a small and unusual minority; the package counts articles with negative tone instead. And 63 % of the weight of the 2019 SDG 6 topic network came from taxonomy-implied edges, a share that the 2026 data confirm (chapter [10](https://complexsystemsintelligence.github.io/gkgnet/book/10-topic-networks-and-taxonomy-implied.html#topic-networks-and-taxonomyimplied-edges)).

### 11.2 Provenance

The bundled data come with a manifest that records the source table and window, the lens and the checksum of its mapping, the regions, the thresholds of the aggregation, the bytes scanned, the row counts and SHA-256 checksums of the files and the results of the validation runs; the executed SQL is shipped with the package.

```
man = ds.manifest()
print(man["source"]["table"], man["source"]["window"], man["cost"]["extraction_gb_processed"], "GB scanned")
for name, meta in man["files"].items():
    data = (resources.files("gkgnet") / "data" / name).read_bytes()
    print(name, "checksum ok" if hashlib.sha256(data).hexdigest() == meta["sha256"] else "MODIFIED")
print(sorted(p.name for p in (resources.files("gkgnet") / "data" / "sql").iterdir()))

```

The window has no gaps: every one of the 393 days carries between 110 000 and 271 000 SDG-coded articles, with the weekly rhythm throughout (fig. [11.3]). The goal-set table keeps sets with at least 1000 articles worldwide; raising the threshold would lose coverage quickly – sets with at least 100 000 articles cover only 61 % of the articles (fig. [11.4]).

![Figure 11.3](https://complexsystemsintelligence.github.io/gkgnet/book/figures/08_validation/plot_02_provenance_1.png)

Figure 11.3.Daily number of SDG-coded articles worldwide, 1 November 2025 – 28 November 2026. Produced by examples/08_validation/plot_02_provenance.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/08_validation/plot_02_provenance.ipynb)[Example `plot_02_provenance.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/08_validation/plot_02_provenance.html)

![Figure 11.4](https://complexsystemsintelligence.github.io/gkgnet/book/figures/08_validation/plot_02_provenance_2.png)

Figure 11.4. Share of the articles covered by the goal sets with at least a given number of articles, worldwide, twelve months; labels: number of sets kept. Produced by examples/08_validation/plot_02_provenance.py.

### 11.3 Checks built into the package

Table [11.1] lists the checks that run with the test suite on every installation.

Table 11.1. Checks built into the package and its test suite.

| Check | What is verified |
|---|---|
| SQL validity | all builders validate their inputs (dates, table names, prefixes, codes, region members) before interpolating them into SQL |
| Equivalence | the pandas twin reproduces the BigQuery aggregates of a real article sample exactly (section [5.4](https://complexsystemsintelligence.github.io/gkgnet/book/05-the-pipeline-one-scan-compact.html#the-pandas-twin-and-its-verification)); the per-article masks agree with BigQuery |
| Executed SQL | the extraction SQL built by the package is byte-identical to the executed query |
| Provenance | the checksums of the bundled files match the manifest |
| Book numbers | the numbers quoted in the book are recomputed from the bundled data and compared |
| Earlier engine | the slim-table SQL of the first prototype is checked against a pandas reference through a DuckDB translation |
| Cost guard | a fake BigQuery client verifies the dry run before a capped run, the refusal of queries over the per-query and session budgets |

### 11.4 Limits of news-based monitoring

- Coverage. GDELT monitors a large but not complete and not stable set of sources, with uneven coverage of languages and regions [[15]]. Shares are more robust than counts, and trends within a unit more robust than comparisons between units.
- Classification. Themes are assigned automatically; errors in the assignment of topics and the breadth of the expert mapping propagate into the goal shares. Goals are not comparable in absolute terms (section [3.1](https://complexsystemsintelligence.github.io/gkgnet/book/03-lenses-from-thousands-of-themes.html#the-world-bank-taxonomy-and-the-sdg-mapping)).
- Mentions are not subjects. A location or topic may be mentioned in passing; country statistics measure association with the news, not national performance (chapter [4](https://complexsystemsintelligence.github.io/gkgnet/book/04-where-the-news-is-about.html#where-the-news-is-about-locations-and-regions)).
- Structural artefacts. Mapping-induced co-occurrence and taxonomy-implied co-tagging must be separated from content. The package provides tools for both, but co-tagging at the level of goals – as in the example of Information and Communication Technologies and Digital Government (section [9.1](https://complexsystemsintelligence.github.io/gkgnet/book/09-beyond-pairs-goal-combinations-as.html#goal-sets-as-hyperedges)) – can only be diagnosed, not removed, without article-level data.
- Samples. Deterministic samples of articles can behave like cluster samples because identical records travel together (section [5.5](https://complexsystemsintelligence.github.io/gkgnet/book/05-the-pipeline-one-scan-compact.html#how-large-must-a-sample-be)); compute the published statistics from all articles.
- Attention is not impact. Rising attention may reflect a crisis, a policy response or a single event, and attention rises and fades on its own rhythm [[4]]. Anomalies and emerging pairs are prompts to read the articles.

### 11.5 Outlook

The same pipeline can refresh a public monitoring page every month for about 80 GB of scanning, well inside the free tier. Natural extensions are lenses built from GDELT’s own environmental themes, event-based baselines for anomalies, and linking attention to indicator data – joining the news view of this book with the indicator networks, causality analyses and text mining of our earlier work (section [1.2](https://complexsystemsintelligence.github.io/gkgnet/book/01-news-attention-as-a-sustainability.html#four-views-of-goal-interactions)) into one picture of how the goals interact in outcomes, in policy and in public attention.

In a nutshell: Validity

The 2019 country table of the 2021 package is reproduced with a rank correlation of 0.996 when all location types are used, and not at all for the location type hard-coded in the published scripts: every selection must be an explicit, logged parameter. The bundled data carry a manifest with the executed SQL, thresholds, scan costs and checksums; the test suite verifies the equivalence of the BigQuery and pandas implementations on real data and recomputes the numbers quoted in the book. News measures attention, not outcomes, and its coverage, classification and structural artefacts limit what it can show. In gkgnet: validate.compare_totals, datasets.reproduction_2019, datasets.manifest, reference.
