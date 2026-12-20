# 1 News attention as a sustainability signal

> Indicators of the Sustainable Development Goals measure outcomes; the news measures attention.

Source: https://complexsystemsintelligence.github.io/gkgnet/book/01-news-attention-as-a-sustainability.html

## Chapter 1
News attention as a sustainability signal

Indicators of the Sustainable Development Goals measure outcomes; the news measures attention. This chapter explains why attention is worth measuring, how a news archive adds a fourth view to the established ways of studying interactions between the goals, what the GDELT Global Knowledge Graph records, and what changed when the 2021 scripts became a package. It ends with a first session on the bundled data and a map of the book.

### 1.1 Attention is a resource

The indicators of the Sustainable Development Goals describe outcomes: access to safe water, emissions, undernourishment, school enrolment. They arrive with a delay of one or more years and say little about which problems societies are currently discussing. News coverage measures something different and complementary: the public attention a problem receives, the places it is associated with and the other problems it is discussed with.

Attention is a scarce resource. Public arenas have a limited carrying capacity, and problems compete for it [[3]]; issues rise into prominence and fade again even when the underlying conditions persist, a pattern first described for environmental questions as the issue-attention cycle [[4]]; and the salience that the media give to issues shapes the agenda of the public [[5]]. For a monitoring tool this makes attention a useful early signal of what is on the agenda – provided that its measurement is transparent about what it counts. Most of this book is about that proviso.

### 1.2 Four views of goal interactions

Interactions between the goals are a central question of sustainability research: progress towards one goal may support or hinder progress towards another, and policies need to know which [[6], [7]]. Our group has studied them from three directions: networks of the indicators and their correlations [[8], [9]], causality analysis of indicator time series [[10]], and text mining of the voluntary national reviews in which governments report on their strategies [[11]]. News adds a fourth view (fig. [1.1]). Two goals are linked when the same articles discuss them, which captures how problems are framed together rather than how outcomes covary. The four views answer different questions, and agreement between them is informative precisely because their sources are independent.

![Figure 1.1](https://complexsystemsintelligence.github.io/gkgnet/book/main_web0x.svg)

Figure 1.1. Four views of the interactions between the goals. Each starts from a different source (top), uses a different method (middle) and answers a different question (bottom). The news view of this book measures which problems are discussed together.

### 1.3 The Global Knowledge Graph

The GDELT Project monitors print, broadcast and web news worldwide and publishes structured records every fifteen minutes [[12]]. The Global Knowledge Graph (GKG, version 2.1) has one record per article with, among others, the themes detected in the text, the locations mentioned, persons, organisations and a tone vector [[13]]. The themes include the World Bank topical taxonomy, with codes such as WB_139_SANITATION or WB_507_ENERGY_AND_EXTRACTIVES. The whole archive is a public table on Google BigQuery, partitioned by ingestion day, and anyone with a Google account can query it; the first terabyte scanned each month is free [[14]].

GDELT is not a census of the news. Its source list is large but neither complete nor stable, and comparisons with other news archives find substantial differences in scale and in the sources covered, although the geography of the news agrees well [[15]]. Counts are therefore best read as shares and compared within one unit over time; chapter [11](https://complexsystemsintelligence.github.io/gkgnet/book/11-validity-reproduction-and-limits.html#validity-reproduction-and-limits) returns to these limits.

### 1.4 From the 2021 scripts to a package

The 2021 data article [[1]] shipped an expert mapping of 1120 World Bank topics to the 17 goals, SQL scripts for the year 2019 and the resulting tables, and demonstrated them on SDG 6 [[2]]. Rebuilding them as a package meant turning every fixed choice into a parameter, and it exposed three choices that change results. They run through the book.

- Location types. A country can be “mentioned” as a country, a state or a city. The published scripts keep cities outside the United States only, which assigns no article at all to the United States; the published country table corresponds to using every type (chapter [4](https://complexsystemsintelligence.github.io/gkgnet/book/04-where-the-news-is-about.html#where-the-news-is-about-locations-and-regions)).
- Mapping-induced links. One World Bank topic may belong to several goals. An article that mentions only that topic then links those goals, although its content says nothing about their relation. For some pairs this is close to half of all co-occurrence (chapters [3](https://complexsystemsintelligence.github.io/gkgnet/book/03-lenses-from-thousands-of-themes.html#lenses-from-thousands-of-themes-to-a-few-goals) and [7](https://complexsystemsintelligence.github.io/gkgnet/book/07-interlinkages-between-the-goals.html#interlinkages-between-the-goals)).
- Taxonomy-implied edges. GDELT tags a parent topic together with its children, so the strongest edges of a topic network often restate the taxonomy (chapter [10](https://complexsystemsintelligence.github.io/gkgnet/book/10-topic-networks-and-taxonomy-implied.html#topic-networks-and-taxonomyimplied-edges)).

The package has four layers (fig. [1.2]). The extraction layer builds and runs validated SQL that scans the public table once and stores a compact table in the user’s project, with dry runs, byte caps and a ledger guarding the cost. The lens layer maps themes to analytical groups; the SDG lens is bundled, and any mapping of up to 62 groups can be defined. The aggregation layer produces a small number of long-format tables, either in BigQuery or with an equivalent pandas implementation. The analysis layer contains the methods of chapters 6 to 10, and gkgnet.viz draws their results.

![Figure 1.2](https://complexsystemsintelligence.github.io/gkgnet/book/main_web1x.svg)

Figure 1.2. The layers of gkgnet. A lens drives the extraction; the aggregation turns the compact table into long-format tables, which every analysis module reads; viz draws the results.

### 1.5 A first session

The bundled data need no account. The monthly table has one row per month, unit (a country or a region) and goal; the goal 0 counts every SDG-coded article of the unit, so that shares are ratios of two rows. The manifest records where the data come from.

```
monthly = ds.monthly()
info = ds.manifest()
print(info["source"]["window"], f’{info["compact_table"]["articles"]:,} articles’)
world = monthly[(monthly.unit == "WORLD") & (monthly.sdg == 0)]
print(world.set_index("month")["n"].tail(3))

```

One function draws the monthly shares of all goals (fig. [1.3]). Two features stand out and recur throughout the book. First, the goals differ strongly in level: two thirds of SDG-coded news touches peace, justice and institutions (SDG 16), but only 2–3 % gender equality (SDG 5). This reflects how broadly the topics of a goal are tagged as much as editorial attention (section [3.1](https://complexsystemsintelligence.github.io/gkgnet/book/03-lenses-from-thousands-of-themes.html#the-world-bank-taxonomy-and-the-sdg-mapping)), so each row is best read over time rather than compared with the others. Second, the rows move: water (SDG 6) rises from 16–17 % in the winter to 21 % in July and August 2026, and life below water (SDG 14) and life on land (SDG 15) follow it (chapter [6](https://complexsystemsintelligence.github.io/gkgnet/book/06-attention-over-time.html#attention-over-time)).

```
viz.plot_share_heatmap(monthly, unit="WORLD", vmax=70,
                       title="Share of SDG-coded news that mentions each goal, worldwide (%)")

```

![Figure 1.3](https://complexsystemsintelligence.github.io/gkgnet/book/figures/01_basics/plot_01_first_look_1.png)

Figure 1.3. Share of SDG-coded articles that mention each goal, by month, worldwide; the last column covers 1–28 November 2026. Produced by examples/01_basics/plot_01_first_look.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/01_basics/plot_01_first_look.ipynb)[Example `plot_01_first_look.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/01_basics/plot_01_first_look.html)

Reading the shares

A share is the fraction of the SDG-coded articles of a unit that mention a goal, not the fraction of all news. An article mentions 4.85 goals on average, so the shares of the 17 goals add up to far more than 100 %. Compare a goal with itself over time or across units, and compare goals with each other only through relative measures such as those of chapters [7](https://complexsystemsintelligence.github.io/gkgnet/book/07-interlinkages-between-the-goals.html#interlinkages-between-the-goals) and [8](https://complexsystemsintelligence.github.io/gkgnet/book/08-countries-and-layers.html#countries-and-layers).

### 1.6 Map of the book

Chapter [2](https://complexsystemsintelligence.github.io/gkgnet/book/02-the-global-knowledge-graph-on.html#the-global-knowledge-graph-on-bigquery) describes the Global Knowledge Graph on BigQuery and the cost model of the package. Chapter [3](https://complexsystemsintelligence.github.io/gkgnet/book/03-lenses-from-thousands-of-themes.html#lenses-from-thousands-of-themes-to-a-few-goals) introduces lenses and the bitmask encoding of articles, chapter [4](https://complexsystemsintelligence.github.io/gkgnet/book/04-where-the-news-is-about.html#where-the-news-is-about-locations-and-regions) the geography of mentions and chapter [5](https://complexsystemsintelligence.github.io/gkgnet/book/05-the-pipeline-one-scan-compact.html#the-pipeline-one-scan-compact-tables-verified-aggregates) the extraction pipeline and its verification. Chapters 6 to 10 analyse the bundled data: attention over time, interlinkages between the goals, countries and layers, goal combinations as hypergraphs, and topic networks. Chapter [11](https://complexsystemsintelligence.github.io/gkgnet/book/11-validity-reproduction-and-limits.html#validity-reproduction-and-limits) reports what could and could not be reproduced from 2021 and lists the limits of news-based monitoring.
