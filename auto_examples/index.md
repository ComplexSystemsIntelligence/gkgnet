> Every example works on the data bundled with the package – twelve months (and the latest weeks) of news attention to the 17 Sustainable Development Goals, extracted from the GDELT Global Knowledge Graph on Google BigQuery: 79.9…

Source: https://complexsystemsintelligence.github.io/gkgnet/auto_examples/index.html

# Example gallery

Every example works on the data bundled with the package – twelve months (and the latest weeks) of news attention to the 17 Sustainable Development Goals, extracted from the GDELT Global Knowledge Graph on Google BigQuery: 79.9 million SDG-coded articles between 1 November 2025 and 28 November 2026, with an article-level sample of one day and the published 2019 tables of the 2021 data article. No example needs a Google account. Each one explains its method, draws the result and ends with a short study of the main parameter. The same scripts produce the figures of the book; the code printed in the book is extracted from them.

## First steps: the bundled data, the SDG lens, the bitmask encoding

!

[A first look at the bundled data](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/01_basics/plot_01_first_look.html)

A first look at the bundled data

!

[The SDG lens](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/01_basics/plot_02_sdg_lens.html)

The SDG lens

!

[Bitmask encoding and mapping-induced links](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/01_basics/plot_03_bitmask.html)

Bitmask encoding and mapping-induced links

## BigQuery: cost model, SQL builders and the pandas twin

!

[What a scan of the Global Knowledge Graph costs](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/02_bigquery/plot_01_cost_model.html)

What a scan of the Global Knowledge Graph costs

!

[SQL builders: one scan, compact tables, long aggregates](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/02_bigquery/plot_02_sql_builders.html)

SQL builders: one scan, compact tables, long aggregates

!

[The pandas twin and how large a sample must be](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/02_bigquery/plot_03_pandas_twin.html)

The pandas twin and how large a sample must be

## Attention over time: shares, weekly rhythm, anomalies, lead and lag

!

[The weekly rhythm of the news](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/03_time/plot_01_weekly_rhythm.html)

The weekly rhythm of the news

!

[Water, food, energy and climate over the year](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/03_time/plot_02_nexus_year.html)

Water, food, energy and climate over the year

!

[Robust anomalies against a trailing baseline](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/03_time/plot_03_anomalies.html)

Robust anomalies against a trailing baseline

!

[Does attention to one goal lead another?](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/03_time/plot_04_lead_lag.html)

Does attention to one goal lead another?

## Interlinkages between the goals

!

[How much co-occurrence does the mapping create?](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/04_interlinks/plot_01_mapping_induced.html)

How much co-occurrence does the mapping create?

!

[The interlinkage map of the goals](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/04_interlinks/plot_02_npmi_map.html)

The interlinkage map of the goals

!

[The nexus in the world and in Hungary](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/04_interlinks/plot_03_world_and_hungary.html)

The nexus in the world and in Hungary

!

[Emerging pairs](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/04_interlinks/plot_04_emerging_pairs.html)

Emerging pairs

## Countries and layers: relative attention, similar profiles, multiplex networks

!

[Relative attention: which goals does the news about a country emphasise?](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/05_countries/plot_01_relative_attention.html)

Relative attention: which goals does the news about a country emphasise?

!

[Countries with similar news profiles](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/05_countries/plot_02_similar_profiles.html)

Countries with similar news profiles

!

[Goal layers of the country network](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/05_countries/plot_03_goal_layers.html)

Goal layers of the country network

## Beyond pairs: goal combinations as hypergraphs

!

[Goal sets as weighted hyperedges](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/06_hypergraphs/plot_01_goal_sets.html)

Goal sets as weighted hyperedges

!

[Frequent and closed itemsets of goals](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/06_hypergraphs/plot_02_closed_itemsets.html)

Frequent and closed itemsets of goals

!

[Do triples of goals compose from pairs?](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/06_hypergraphs/plot_03_higher_order.html)

Do triples of goals compose from pairs?

## Topic networks: taxonomy-implied edges and backbones

!

[Taxonomy-implied edges](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/07_topics/plot_01_implied_edges.html)

Taxonomy-implied edges

!

[A readable backbone of the water topics](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/07_topics/plot_02_topic_backbone.html)

A readable backbone of the water topics

## Validation: reproduction of the 2021 tables and provenance of the data

!

[Reproducing the 2019 country table of the 2021 package](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/08_validation/plot_01_reproduction_2019.html)

Reproducing the 2019 country table of the 2021 package

!

[Provenance of the bundled data](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/08_validation/plot_02_provenance.html)

Provenance of the bundled data

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
