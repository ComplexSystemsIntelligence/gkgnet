# B The example gallery

> Every method of the toolbox has at least one runnable example script. The scripts work on the data bundled with the package and need no Google account;

Source: https://complexsystemsintelligence.github.io/gkgnet/book/b-the-example-gallery.html

## Appendix B
The example gallery

Every method of the toolbox has at least one runnable example script. The scripts work on the data bundled with the package and need no Google account; they explain the method in their comments and end with a study of the main parameter. The same scripts produce the gallery of the online documentation, the Jupyter notebooks, and every computed figure and code listing of this book. The tables below list them by folder of examples/, with the first figure of the book that each script produced.

### B.1 First steps: the bundled data, the SDG lens, the bitmask encoding

Folder examples/01_basics/. The methods are described in chapter [3](https://complexsystemsintelligence.github.io/gkgnet/book/03-lenses-from-thousands-of-themes.html#lenses-from-thousands-of-themes-to-a-few-goals).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_first_look.py | A first look at the bundled data | [1.3](https://complexsystemsintelligence.github.io/gkgnet/book/01-news-attention-as-a-sustainability.html#monthly-shares-of-the-goals-worldwide) |
|  |  |  |
| plot_02_sdg_lens.py | The SDG lens | [3.1](https://complexsystemsintelligence.github.io/gkgnet/book/03-lenses-from-thousands-of-themes.html#world-bank-topics-per-goal) |
|  |  |  |
| plot_03_bitmask.py | Bitmask encoding and mapping-induced links | [3.5](https://complexsystemsintelligence.github.io/gkgnet/book/03-lenses-from-thousands-of-themes.html#induced-sets-and-the-number-of-codes) |
|  |  |  |
|  |

### B.2 BigQuery: cost model, SQL builders and the pandas twin

Folder examples/02_bigquery/. The methods are described in chapter [5](https://complexsystemsintelligence.github.io/gkgnet/book/05-the-pipeline-one-scan-compact.html#the-pipeline-one-scan-compact-tables-verified-aggregates).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_cost_model.py | What a scan of the Global Knowledge Graph costs | [2.2](https://complexsystemsintelligence.github.io/gkgnet/book/02-the-global-knowledge-graph-on.html#scan-volume-of-four-designs) |
|  |  |  |
| plot_02_sql_builders.py | SQL builders: one scan, compact tables, long aggregates | [5.2](https://complexsystemsintelligence.github.io/gkgnet/book/05-the-pipeline-one-scan-compact.html#the-goalset-threshold) |
|  |  |  |
| plot_03_pandas_twin.py | The pandas twin and how large a sample must be | [5.3](https://complexsystemsintelligence.github.io/gkgnet/book/05-the-pipeline-one-scan-compact.html#bigquery-and-the-pandas-twin) |
|  |  |  |
|  |

### B.3 Attention over time: shares, weekly rhythm, anomalies, lead and lag

Folder examples/03_time/. The methods are described in chapter [6](https://complexsystemsintelligence.github.io/gkgnet/book/06-attention-over-time.html#attention-over-time).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_weekly_rhythm.py | The weekly rhythm of the news | [6.1](https://complexsystemsintelligence.github.io/gkgnet/book/06-attention-over-time.html#the-weekly-rhythm-of-the-news) |
|  |  |  |
| plot_02_nexus_year.py | Water, food, energy and climate over the year | [6.3](https://complexsystemsintelligence.github.io/gkgnet/book/06-attention-over-time.html#the-nexus-goals-over-the-year) |
|  |  |  |
| plot_03_anomalies.py | Robust anomalies against a trailing baseline | [6.5](https://complexsystemsintelligence.github.io/gkgnet/book/06-attention-over-time.html#robust-anomalies-of-the-sdg-share) |
|  |  |  |
| plot_04_lead_lag.py | Does attention to one goal lead another? | [6.7](https://complexsystemsintelligence.github.io/gkgnet/book/06-attention-over-time.html#leadlag-tests) |
|  |  |  |
|  |

### B.4 Interlinkages between the goals

Folder examples/04_interlinks/. The methods are described in chapter [7](https://complexsystemsintelligence.github.io/gkgnet/book/07-interlinkages-between-the-goals.html#interlinkages-between-the-goals).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_mapping_induced.py | How much co-occurrence does the mapping create? | [7.2](https://complexsystemsintelligence.github.io/gkgnet/book/07-interlinkages-between-the-goals.html#mappinginduced-share-of-goal-pairs) |
|  |  |  |
| plot_02_npmi_map.py | The interlinkage map of the goals | [7.5](https://complexsystemsintelligence.github.io/gkgnet/book/07-interlinkages-between-the-goals.html#the-interlinkage-map-of-the-goals) |
|  |  |  |
| plot_03_world_and_hungary.py | The nexus in the world and in Hungary | [7.7](https://complexsystemsintelligence.github.io/gkgnet/book/07-interlinkages-between-the-goals.html#goal-networks-of-the-world-and-of-hungary) |
|  |  |  |
| plot_04_emerging_pairs.py | Emerging pairs | [7.10](https://complexsystemsintelligence.github.io/gkgnet/book/07-interlinkages-between-the-goals.html#emerging-pairs-in-the-summer-of-) |
|  |  |  |
|  |

### B.5 Countries and layers: relative attention, similar profiles, multiplex networks

Folder examples/05_countries/. The methods are described in chapter [8](https://complexsystemsintelligence.github.io/gkgnet/book/08-countries-and-layers.html#countries-and-layers).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_relative_attention.py | Relative attention: which goals does the news about a country emphasise? | [8.1](https://complexsystemsintelligence.github.io/gkgnet/book/08-countries-and-layers.html#relative-attention-in-hungary-the-v-and-the-eu) |
|  |  |  |
| plot_02_similar_profiles.py | Countries with similar news profiles | [8.3](https://complexsystemsintelligence.github.io/gkgnet/book/08-countries-and-layers.html#countries-with-news-profiles-similar-to-hungarys) |
|  |  |  |
| plot_03_goal_layers.py | Goal layers of the country network | [8.5](https://complexsystemsintelligence.github.io/gkgnet/book/08-countries-and-layers.html#overlap-and-participation-of-the-goal-layers) |
|  |  |  |
|  |

### B.6 Beyond pairs: goal combinations as hypergraphs

Folder examples/06_hypergraphs/. The methods are described in chapter [9](https://complexsystemsintelligence.github.io/gkgnet/book/09-beyond-pairs-goal-combinations-as.html#beyond-pairs-goal-combinations-as-hypergraphs).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_goal_sets.py | Goal sets as weighted hyperedges | [9.2](https://complexsystemsintelligence.github.io/gkgnet/book/09-beyond-pairs-goal-combinations-as.html#number-of-goals-per-article) |
|  |  |  |
| plot_02_closed_itemsets.py | Frequent and closed itemsets of goals | [9.3](https://complexsystemsintelligence.github.io/gkgnet/book/09-beyond-pairs-goal-combinations-as.html#the-most-frequent-closed-goal-combinations) |
|  |  |  |
| plot_03_higher_order.py | Do triples of goals compose from pairs? | [9.5](https://complexsystemsintelligence.github.io/gkgnet/book/09-beyond-pairs-goal-combinations-as.html#higherorder-gain-of-goal-triples) |
|  |  |  |
|  |

### B.7 Topic networks: taxonomy-implied edges and backbones

Folder examples/07_topics/. The methods are described in chapter [10](https://complexsystemsintelligence.github.io/gkgnet/book/10-topic-networks-and-taxonomy-implied.html#topic-networks-and-taxonomyimplied-edges).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_implied_edges.py | Taxonomy-implied edges | [10.2](https://complexsystemsintelligence.github.io/gkgnet/book/10-topic-networks-and-taxonomy-implied.html#maximal-confidence-of-the-sdg-topic-edges) |
|  |  |  |
| plot_02_topic_backbone.py | A readable backbone of the water topics | [10.4](https://complexsystemsintelligence.github.io/gkgnet/book/10-topic-networks-and-taxonomy-implied.html#backbone-of-the-sdg-topics) |
|  |  |  |
|  |

### B.8 Validation: reproduction of the 2021 tables and provenance of the data

Folder examples/08_validation/. The methods are described in chapter [11](https://complexsystemsintelligence.github.io/gkgnet/book/11-validity-reproduction-and-limits.html#validity-reproduction-and-limits).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_reproduction_2019.py | Reproducing the 2019 country table of the 2021 package | [11.1](https://complexsystemsintelligence.github.io/gkgnet/book/11-validity-reproduction-and-limits.html#reproduction-of-the-country-table) |
|  |  |  |
| plot_02_provenance.py | Provenance of the bundled data | [11.3](https://complexsystemsintelligence.github.io/gkgnet/book/11-validity-reproduction-and-limits.html#daily-article-volume-of-the-bundled-window) |
|  |  |  |
|  |
