# C Method index and migration

> This appendix lists the methods of the book with their functions in gkgnet and their origins, and explains how to move from the 2021 scripts to the package.

Source: https://complexsystemsintelligence.github.io/gkgnet/book/c-method-index-and-migration.html

## Appendix C
Method index and migration

This appendix lists the methods of the book with their functions in gkgnet and their origins, and explains how to move from the 2021 scripts to the package. Group marks methods and data developed by the authors at the University of Pannonia, new methods introduced in this book; the others implement methods of the literature. 

|  |
|---|
| Method | API | Origin |
|  |
|  |  |  |
| Data and extraction |
|  |  |  |
| World Bank – SDG mapping of 1120 topics (group) | sdg_lens, wb_sdg_mapping | [[1],[16]] |
| SDG news statistics and networks from the GKG (group) | reference, sql.country_topic_sql | [[1],[2]] |
| Global Knowledge Graph 2.1 | sql.GKG_TABLE | [[12],[13]] |
| Lenses, bitmask encoding, mapping-induced co-occurrence (new) | Lens, custom_lens, Lens.article | chapter [3](https://complexsystemsintelligence.github.io/gkgnet/book/03-lenses-from-thousands-of-themes.html#lenses-from-thousands-of-themes-to-a-few-goals) |
| One-scan extraction into clustered compact tables (new) | sql.lens_materialize_sql | chapter [5](https://complexsystemsintelligence.github.io/gkgnet/book/05-the-pipeline-one-scan-compact.html#the-pipeline-one-scan-compact-tables-verified-aggregates) |
| Two-stage aggregation by bitmask (new) | sql.lens_aggregate_sql, local.aggregate | chapter [5](https://complexsystemsintelligence.github.io/gkgnet/book/05-the-pipeline-one-scan-compact.html#the-pipeline-one-scan-compact-tables-verified-aggregates) |
| Cost guard and cost model (new) | bq.GKGSession, costs | chapter [2](https://complexsystemsintelligence.github.io/gkgnet/book/02-the-global-knowledge-graph-on.html#the-global-knowledge-graph-on-bigquery), [[14]] |
| Location-type presets, FIPS lookup (new) | geo.PRESETS, geo.countries | chapter [4](https://complexsystemsintelligence.github.io/gkgnet/book/04-where-the-news-is-about.html#where-the-news-is-about-locations-and-regions) |
|  |  |  |
| Attention over time |
|  |  |  |
| Shares and multiplicative weekday adjustment | shares, weekday_adjust | classical seasonal indices |
| Robust anomalies (median, MAD, trailing window) | anomalies | [[20],[21],[22]] |
| Granger-type lead–lag tests with BIC lags | granger, lead_lag | [[23]] |
| False discovery rate control | bh | [[24]] |
|  |  |  |
| Interlinkages |
|  |  |  |
| Lift (association strength), Jaccard | pair_table | [[25]] |
| Normalised PMI | pair_table (npmi) | [[26]] |
| Log-likelihood ratioG2 | g2 | [[27]] |
| Content-supported measures, induced share (new) | pair_table (*_sup) | chapter [7](https://complexsystemsintelligence.github.io/gkgnet/book/07-interlinkages-between-the-goals.html#interlinkages-between-the-goals) |
| Regional contrasts, emerging pairs | contrast, emerging | two-proportion test |
|  |  |  |
| Countries, hypergraphs, topics |
|  |  |  |
| Relative attention (Balassa index) | relative_attention | [[28]] |
| Multilayer networks of the goals (group) | multilayer.layers | [[8],[9]] |
| Multiplex participation coefficient | participation | [[29]] |
| Hypergraphs of goal sets | hypergraph | [[30]] |
| Frequent and closed itemsets | supports, closed | [[31],[32]] |
| Higher-order gain (Kirkwood superposition, new use) | higher_order_gain | [[33]] |
| Taxonomy-implied edges by maximal confidence (new) | network.flag_implied | chapter [10](https://complexsystemsintelligence.github.io/gkgnet/book/10-topic-networks-and-taxonomy-implied.html#topic-networks-and-taxonomyimplied-edges) |
| Disparity filter backbone | network.disparity_filter | [[34]] |
| Top-kcosine backbone | network.top_k_backbone | chapter [10](https://complexsystemsintelligence.github.io/gkgnet/book/10-topic-networks-and-taxonomy-implied.html#topic-networks-and-taxonomyimplied-edges) |
|  |

### Migration from the 2021 scripts



The 2021 data package [[1], [16]] consists of the World Bank – SDG mapping, BigQuery scripts for the year 2019 and the resulting tables of country–topic counts; the accompanying articles analysed country and topic networks in Gephi. Table [C.2] maps them to the package. Three differences matter in practice. First, every fixed choice of the scripts is a parameter: the period, the topic set (a lens of up to 62 groups instead of one goal per run), the location types (the preset mendeley_scripts reproduces type 4 alone) and the tone thresholds. Second, the scripts scanned the public table once per analysis; the package scans it once in total and computes every analysis from the compact table, which reduces the bytes scanned by one to two orders of magnitude (section [2.3](https://complexsystemsintelligence.github.io/gkgnet/book/02-the-global-knowledge-graph-on.html#designs-and-their-cost)). Third, pair statistics come in two versions, from all and from content-supported co-occurrence, and topic networks carry a flag for taxonomy-implied edges.

Table C.2. The 2021 scripts and their counterparts in gkgnet.

| 2021 package | gkgnet |
|---|---|
| mapping world_bank_to_sdg.csv | sdg_lens() (bundled, duplicates removed), taxonomy.load_wb_sdg (from Mendeley Data) |
| year 2019, fixed in the SQL | start, end or days of every builder; sql.sample_days for systematic samples |
| one goal (topic set) per run | one lens with all groups per scan; custom_lens for other mappings |
| location type 4 only | loc_types (default "all"; "mendeley_scripts" reproduces the scripts) |
| country–topic table | sql.country_topic_sql on a slim table, reference.country_topic in pandas; the kind cm of the lens pipeline |
| country network for Gephi | sql.country_network_sql, the kind ce; network.export_gexf |
| topic network for Gephi | sql.topic_network_sql, the kinds tn and te; network.flag_implied |
| positive and negative news: tone>10,<−10 | parameters pos, neg; the lens pipeline counts articles with negative tone |
| version-2 columns and document URL | version-1 columns by default; keep_url and keep_source of sql.slim_select |
