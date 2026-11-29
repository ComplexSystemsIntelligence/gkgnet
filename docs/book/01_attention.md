# News attention as a sustainability signal

> *This chapter explains why news coverage is worth measuring for sustainability policy, what the GDELT Global Knowledge Graph records, what the 2021 package did and what `gkgnet` changes. It ends with a map of the rest of the book.*

## Attention is a resource

Indicators of the Sustainable Development Goals describe outcomes: access to water, emissions, undernourishment. They arrive late and say little about which problems societies are currently discussing. News coverage measures something different and complementary: the public attention a problem receives, the places it is associated with, and the other problems it is discussed with. Attention is limited, it shifts quickly, and it shapes which issues reach political agendas. For a monitoring tool this makes it a useful early signal, provided that its measurement is transparent about what it counts.

Interactions between the goals are a central question of SDG research (Nilsson, Griggs, and Visbeck 2016; Pradhan et al. 2017). Our earlier work studied them through indicator networks (Sebestyén et al. 2019b, 2019a), causality analysis of indicator time series (Dörgő, Sebestyén, and Abonyi 2018) and text mining of voluntary national reviews (Sebestyén, Domokos, and Abonyi 2020). News adds a fourth view: two goals are linked when the same articles discuss them, which captures how problems are framed together rather than how outcomes covary.

## The Global Knowledge Graph

The GDELT Project monitors print, broadcast and web news worldwide and publishes structured records every fifteen minutes (Leetaru and Schrodt 2013). The Global Knowledge Graph (GKG, version 2.1) has one record per article with, among others, the themes detected in the text, the locations mentioned, persons, organisations and a tone vector (The GDELT Project 2015). The themes include the World Bank topical taxonomy: codes such as `WB_139_SANITATION` or `WB_507_ENERGY_AND_EXTRACTIVES`. The full GKG is available as a public BigQuery table, partitioned by ingestion day, and anyone with a Google account can query it; the first terabyte scanned each month is free (Google Cloud 2026).

## From the 2021 scripts to a package

The 2021 data article (Honti et al. 2021) shipped an expert mapping of 1120 World Bank topics to the 17 goals, SQL scripts for 2019 and the resulting tables, and demonstrated them on SDG 6. Rebuilding it as a package meant generalising every fixed choice into a parameter, but it also exposed choices that change results. Three of them run through this book:

- **Location types.** A country can be "mentioned" as a country, a state or a city. The published scripts keep foreign cities only, which assigns no articles at all to the United States; the published country table corresponds to using every type (Chapter 4).

- **Mapping-induced links.** One World Bank topic may belong to several goals. An article that mentions only that topic then links those goals although its content says nothing about their relation. For some pairs this is close to half of all co-occurrence (Chapter 7).

- **Taxonomy-implied edges.** GDELT tags a parent topic together with its children, so the strongest edges of a topic network often restate the taxonomy (Chapter 10).

## What gkgnet offers

The package has four layers. The *extraction layer* builds and runs validated SQL that scans the public GKG once and stores a compact table in the user's project, with dry runs, byte caps and a ledger guarding the cost. The *lens layer* maps themes to analytical groups; the SDG lens is bundled, and any mapping of up to 62 groups can be defined. The *aggregation layer* produces a small number of long-format tables, either in BigQuery or with an equivalent pandas implementation. The *analysis layer* contains the methods of Chapters 6–10.

    import gkgnet
    from gkgnet import datasets as ds, interlink

    monthly, pairs = ds.monthly(), ds.sdg_pairs()
    table = interlink.pair_table(pairs, monthly, region="WORLD")
    table.sort_values("npmi_sup", ascending=False).head()

## Map of the book

Chapter 2 describes the GKG on BigQuery and the cost model. Chapter 3 introduces lenses and the bitmask encoding of articles, Chapter 4 the geography of mentions and Chapter 5 the extraction pipeline and its validation. Chapters 6–10 analyse the bundled data: attention over time, goal interlinkages, countries and layers, goal combinations as hypergraphs, and topic networks. Chapter 11 reports what we could and could not reproduce from 2021 and lists the limits of news-based monitoring.

Dörgő, Gyula, Viktor Sebestyén, and János Abonyi. 2018. "Evaluating the Interconnectedness of the Sustainable Development Goals Based on the Causality Analysis of Sustainability Indicators." *Sustainability* 10 (10): 3766. <https://doi.org/10.3390/su10103766>.

Google Cloud. 2026. "BigQuery Pricing." <https://cloud.google.com/bigquery/pricing>.

Honti, Gergely, Tímea Czvetkó, Viktor Sebestyén, and János Abonyi. 2021. "Data Describing the Relationship Between World News and Sustainable Development Goals." *Data in Brief* 36: 106978. <https://doi.org/10.1016/j.dib.2021.106978>.

Leetaru, Kalev, and Philip A. Schrodt. 2013. "GDELT: Global Data on Events, Location, and Tone, 1979–2012." In *International Studies Association Annual Convention*. San Francisco.

Nilsson, Måns, Dave Griggs, and Martin Visbeck. 2016. "Policy: Map the Interactions Between Sustainable Development Goals." *Nature* 534: 320–22. <https://doi.org/10.1038/534320a>.

Pradhan, Prajal, Luís Costa, Diego Rybski, Wolfgang Lucht, and Jürgen P. Kropp. 2017. "A Systematic Study of Sustainable Development Goal (SDG) Interactions." *Earth's Future* 5 (11): 1169–79. <https://doi.org/10.1002/2017EF000632>.

Sebestyén, Viktor, Miklós Bulla, Ákos Rédey, and János Abonyi. 2019a. "Data-Driven Multilayer Complex Networks of Sustainable Development Goals." *Data in Brief* 25: 104049. <https://doi.org/10.1016/j.dib.2019.104049>.

---------. 2019b. "Network Model-Based Analysis of the Goals, Targets and Indicators of Sustainable Development for Strategic Environmental Assessment." *Journal of Environmental Management* 238: 126–35. <https://doi.org/10.1016/j.jenvman.2019.02.096>.

Sebestyén, Viktor, Endre Domokos, and János Abonyi. 2020. "Focal Points for Sustainable Development Strategies---Text Mining-Based Comparative Analysis of Voluntary National Reviews." *Journal of Environmental Management* 263: 110414. <https://doi.org/10.1016/j.jenvman.2020.110414>.

The GDELT Project. 2015. "The GDELT Global Knowledge Graph (GKG) Data Format Codebook, Version 2.1." <https://www.gdeltproject.org/data.html>.
