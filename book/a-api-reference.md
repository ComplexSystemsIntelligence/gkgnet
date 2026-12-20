# A API reference

> This appendix lists every public class, function and constant of gkgnet, module by module, with the first sentence of its docstring.

Source: https://complexsystemsintelligence.github.io/gkgnet/book/a-api-reference.html

## Appendix A
API reference

This appendix lists every public class, function and constant of gkgnet, module by module, with the first sentence of its docstring. The lists are generated from the __all__ attribute of each module by book/build_api_appendix.py, so they are complete by construction; the full signatures and parameters are in the online documentation and in the docstrings (help(gkgnet.interlink.pair_table)). Analyses take the tidy tables of gkgnet.datasets or the long-format output of an own extraction (table [5.1](https://complexsystemsintelligence.github.io/gkgnet/book/05-the-pipeline-one-scan-compact.html#the-seven-kinds-of-longformat-output)) and return pandas objects; every function of gkgnet.viz returns its matplotlib Axes.

### A.1 gkgnet: Core objects



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| Lens | class | A theme -> group mapping |
| sdg_lens | function | The 17-goal SDG lens over World Bank topics |
| custom_lens | function | Build a lens from {group_label: [codes...]} |
|  |

### A.2 gkgnet.lens: Lenses



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| Lens | class | A theme -> group mapping |
| sdg_lens | function | The 17-goal SDG lens over World Bank topics |
| custom_lens | function | Build a lens from {group_label: [codes...]} |
| wb_sdg_mapping | function | The expert World Bank -> SDG mapping (Honti et al. 2021, CC BY 4.0), duplicates removed |
| SDG_NAMES | constant | Short English names of the 17 goals |
| SDG_COLORS | constant | Official colours of the 17 goals |
| SDG_LINE_COLORS | constant | Darker variants of four goal colours for thin lines |
| MAX_GROUPS | constant | Maximal number of groups of a lens (62) |
|  |

### A.3 gkgnet.sql: SQL builders



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| GKG_TABLE | constant | Identifier of the public GKG table on BigQuery |
| KINDS | constant | Kinds of the long-format output and their content |
| DEFAULT_THRESHOLDS | constant | Default minimum counts of the aggregation |
| lens_extract_sql | function | One scan of the public GKG -> compact lens table d, tone, k, cs, sm, uu |
| lens_materialize_sql | function | CREATE OR REPLACE TABLE dest CLUSTER BY d AS + lens_extract_sql |
| lens_aggregate_sql | function | Long-format aggregates kind, p, a, b, c, n, m, x from a compact lens table |
| partition_filter | function | Partition-pruning predicate on _PARTITIONTIME |
| sample_days | function | Systematic sample of days (e.g. one day per ~month) for cheap pilot estimates |
| slim_select | function | Article-level slim extraction |
| materialize_sql | function | CREATE OR REPLACE TABLE wrapper |
| country_topic_sql | function | Per country x topic statistics (cf |
| country_group_sql | function | Per country x topic group (e.g. SDG) statistics; an article counts once per group |
| country_network_sql | function | Country co-occurrence network (undirected, Source < Target) of articles on topics |
| topic_network_sql | function | Topic co-occurrence network with node totals (SOURCE_TOTAL, TARGET_TOTAL, N_DOCS) |
| daily_series_sql | function | Daily article counts and mean tone (per country), the basis of monitoring dashboards |
| variants_summary_sql | function | Compare location-type variants in one scan of the slim table (pilot query D1) |
|  |

### A.4 gkgnet.bq: BigQuery session



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| GKGSession | class | Cost-guarded BigQuery session |
| BudgetExceeded | class | Raised when a dry-run estimate exceeds the configured byte cap |
|  |

### A.5 gkgnet.costs: Cost model



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| estimate_gb | function | Rough estimate by pro-rating 2019 per-column volumes; use GKGSession.dry_run for exact |
| usd | function | On-demand price in USD of scanning gb gigabytes, after free_tib_left TiB of free tier |
| scenario_table | function | Bytes processed for one full year (2019 volumes) under three designs |
| COLUMN_GB_2019 | constant | Measured bytes per GKG column for 2019 |
| SLIM_GB | constant | Measured bytes of the slim column set for some periods |
| SLIM_COLUMNS | constant | Columns of the slim extraction |
| MENDELEY_COLUMNS | constant | Columns read by the 2021 scripts |
| USD_PER_TIB | constant | On-demand price per TiB |
| FREE_TIB_PER_MONTH | constant | Free tier per month |
| ANALYSIS_GB_PER_12_DAYS | constant | Measured bytes of one analysis on a 12-day slim table |
| SLIM_TABLE_GB_PER_12_DAYS | constant | Measured size of a 12-day slim table |
|  |

### A.6 gkgnet.local: pandas twin



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| articles_from_gkg | function | Article frame from raw GKG 2.1 records (columns DATE, Themes or V2Themes, Locations, V2Tone) |
| annotate | function | Add k (lens codes only), sm and uu; optionally drop articles outside the lens |
| aggregate | function | All long-format aggregates (see KINDS) from an annotated article frame |
| LONG_COLUMNS | constant | Columns of the long-format tables |
|  |

### A.7 gkgnet.datasets: Data sets



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| monthly | function | Columns: month, unit, is_region, sdg, n, tone, n_neg |
| daily | function | Columns: date, region, sdg, n, tone, n_neg (sdg = 0: any SDG) |
| sdg_sets | function | Columns: region, mask, sdgs, size, n, tone, n_neg (sets with >= 1000 articles worldwide, >= 100 in the regions) |
| sdg_pairs | function | Columns: month, region, sdg_a, sdg_b, n, n_supported, tone |
| topic_nodes | function | Columns: code, name, sdgs, n, tone, n_neg for every World Bank topic of the lens |
| topic_edges | function | Columns: source, target, n, tone, n_neg (World Bank topics of SDGs 2, 3, 6, 7, 10, 13; edges with >= 2000 articles) |
| country_edges | function | Columns: source, target, sdg, n, tone, n_neg |
| articles | function | Article-level sample (2026-11-25): d, tone, k, cs (+ sm, uu with annotate) |
| sample_reference | function | BigQuery aggregates of articles (all thresholds = 1), for equivalence tests |
| reproduction_2019 | function | Published 2019 country totals of the 2021 package next to a 12-day re-extraction |
| long_table | function | The raw long-format tables (kind, p, a, b, c, n, m, x) as exported from BigQuery |
| manifest | function | Provenance of the bundled data: window, executed SQL, row counts, checksums, scan costs, validation |
| sdg_label | function | "SDG 6 Clean water and sanitation" (or "SDG 6" with short=True) |
| REGIONS | constant | Regions of the bundled data |
|  |

### A.8 gkgnet.timeseries: Attention over time



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| shares | function | Date x group table of the share of lens articles that mention each group |
| weekday_profile | function | Mean weekday profile of a daily series, normalised to mean 1 (Monday = 0) |
| weekday_adjust | function | Divide by the mean weekday profile (multiplicative seasonal index, mean 1) |
| anomalies | function | Robust z-scores against the trailing window (excluding the day itself) |
| granger | function | Does the past of x improve the prediction of y beyond y’s own past? |
| lead_lag | function | Pairwise Granger tests on differenced log shares; columns cause, effect, lag, F, p, q |
| bh | function | Benjamini-Hochberg adjusted p-values |
| cross_correlation | function | corr(x_{t-k}, y_t) for k = -maxlag..maxlag on differenced log values (k > 0: x leads) |
|  |

### A.9 gkgnet.interlink: Interlinkages



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| pair_table | function | Association measures for every SDG pair in region over months (default: all) |
| matrix | function | Symmetric group x group matrix of one column of pair_table |
| emerging | function | Pairs whose co-occurrence rate in month departs from a baseline period |
| contrast | function | Difference of an association measure between two regions (e.g. HU vs EU27) |
| g2 | function | Dunning’s log-likelihood ratio for 2x2 tables (vectorised) |
| all_pairs | function | All unordered pairs of groups (136 pairs for the 17 goals) |
|  |

### A.10 gkgnet.multilayer: Countries and layers



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| profiles | function | Unit x goal matrix of shares s_ug = n_ug / n_u for units with at least min_articles |
| relative_attention | function | Balassa-type relative attention RAI_ug = s_ug / s_reference,g (> 1: over-represented) |
| similarity | function | Unit x unit similarity of goal profiles (profiles centred on the column means by default) |
| knn_graph | function | Graph linking every unit to its k most similar units (edge weight = similarity) |
| layers | function | One country co-mention graph per goal (0 = all lens articles) from country_edges |
| layer_overlap | function | Jaccard overlap of the (strongest top) edge sets of every pair of layers |
| participation | function | Multiplex participation coefficient P_i = M/(M-1) (1 - sum_a (s_i^a / o_i)^2) |
|  |

### A.11 gkgnet.hypergraph: Hypergraphs



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| from_sets | function | Weighted hyperedges of one region: columns sdgs, size, n, tone, largest first |
| coverage | function | Share of total articles represented by the retained goal sets of region |
| incidence | function | Hyperedge x goal 0/1 matrix (rows in the order of hyper) |
| supports | function | Weighted support of every itemset up to max_size (share of articles in hyper) |
| closed | function | Closed itemsets: no proper superset has the same support |
| size_distribution | function | Share of articles by the number of goals they mention (hyperedge size) |
| clique_expansion | function | Pairwise projection: edge weight = articles whose set contains both goals |
| higher_order_gain | function | Observed support of a triple / the support predicted from its pairs (Kirkwood approximation) |
|  |

### A.12 gkgnet.network: Networks



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| add_normalisations | function | Return a copy with JACCARD, COSINE, LIFT (association strength), PMI, CONF_MAX columns |
| flag_implied | function | Flag edges where one endpoint (almost) always co-occurs with the other (taxonomy implication) |
| topic_edge_table | function | Topic edges in the column convention of this module, with the topic totals attached |
| top_k_backbone | function | Keep, for every node, its k strongest edges by score (the union over both endpoints) |
| disparity_filter | function | Multiscale backbone (Serrano et al. 2009) |
| to_graph | function | NetworkX graph from an edge table, keeping the other columns as edge attributes |
| export_gexf | function | Write a graph as GEXF for Gephi (NaN and infinite attributes become 0) |
|  |

### A.13 gkgnet.geo: Geography



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| LOCATION_TYPES | constant | Location types of the GKG |
| PRESETS | constant | Named selections of location types |
| DEFAULT_REGIONS | constant | Regions of the case studies (HU, V4, EU27) |
| EU27_FIPS | constant | FIPS codes of the 27 EU member states |
| V4_FIPS | constant | FIPS codes of the Visegrád countries |
| resolve | function | Return a sorted tuple of location type codes from a preset name or an iterable |
| countries | function | Bundled country lookup: FIPS 10-4 code, ISO 3166-1 alpha-3/alpha-2, English name, UN M49 region |
| fips_name | function | English short name of a FIPS country code (the code itself if unknown) |
| fips_iso_conflicts | function | Return ISO3 codes that several FIPS codes map to (a source of silent double counting) |
|  |

### A.14 gkgnet.taxonomy: Taxonomy of the 2021 package



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| load_wb_sdg | function | WB->SDG mapping with columns WB_NUM, SDG, WB_SHORT, WB_NAME, WB_LVL (duplicates removed) |
| fetch_mendeley | function | Download one file of the Mendeley dataset into the cache and return its path |
| read_table | function | Read a Mendeley CSV/TSV (separator sniffed) |
| sdg_topics | function | World Bank topic ids mapped to goal sdg |
| sdg_groups | function | {SDG: [WB codes]} for country_group_sql |
| wb_labels | function | World Bank topic id -> topic name |
| MENDELEY_DATASET | constant | Identifier of the 2021 data set on Mendeley Data |
| MENDELEY_VERSION | constant | Version of the 2021 data set |
|  |

### A.15 gkgnet.reference: Reference implementation of the 2021 analyses



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| read_gkg_csv | function | Read a raw GKG 2.1 file (tab separated, no header; .zip accepted) |
| parse_wb | function | World Bank topic ids of a GKG Themes field |
| parse_loc | function | (type, country) pairs of a GKG Locations field |
| parse_tone | function | Average tone (first value) of a GKG V2Tone field |
| slim_from_raw | function | Raw GKG rows -> slim records (id, d, src, tone, wb, loc), identical to sql.slim_select |
| country_topic | function | Country x topic table of the 2021 package (counts, mean tone, positive and negative counts) |
| country_network | function | Country co-mention edges of the 2021 package (weight, mean tone, positive and negative weights) |
| topic_network | function | Topic co-occurrence edges of the 2021 package with topic totals and the number of documents |
|  |

### A.16 gkgnet.validate: Validation



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| compare_totals | function | Compare per-country (or per-topic) totals |
|  |

### A.17 gkgnet.viz: Visualization



|  |
|---|
| Name | Kind | Description |
|  |
|  |  |  |
| plot_share_heatmap | function | Goal x month heatmap of the share (%) of lens articles that mention each goal |
| plot_weekday_profile | function | Two panels: the weekday profile of the article volume and of one goal’s share |
| plot_share_lines | function | Daily shares of selected goals (in percent), optionally smoothed by a centred rolling mean |
| plot_anomalies | function | A series with its trailing median and the flagged days of anomalies |
| plot_lead_lag | function | Cause x effect matrix of a lead-lag test table (lead_lag) |
| plot_cross_correlation | function | Cross-correlation by lag (cross_correlation); positive lags: x leads |
| plot_induced_share | function | Horizontal bars of the mapping-induced share of the top pairs of a pair_table |
| plot_lift_comparison | function | Lift from all co-occurrences against lift from content-supported co-occurrences (log-log) |
| plot_matrix | function | Symmetric goal x goal matrix on a diverging scale centred at zero |
| plot_goal_network | function | Circular goal network: an edge for every pair with value >= threshold |
| plot_emerging | function | Pairs with the largest rise of the co-occurrence rate (emerging) |
| plot_contrast | function | The pairs with the largest positive and negative differences of contrast |
| plot_relative_attention | function | Grouped bars of the relative attention index on a log2 scale |
| plot_similar_units | function | The top units whose goal profiles are most similar to unit |
| plot_layer_overlap | function | Layer x layer overlap matrix (layer_overlap) |
| plot_participation | function | Histogram of the multiplex participation coefficients with selected countries marked |
| plot_set_sizes | function | Share of articles by the number of goals they mention (size_distribution) |
| plot_itemsets | function | Supports of the top itemsets (supports or closed) as bars |
| plot_higher_order_gain | function | Observed / pairwise-predicted support of goal triples (Kirkwood approximation) |
| plot_confidence | function | Distribution of the maximal confidence of topic edges, weighted by edge weight |
| plot_topic_backbone | function | Draw a topic backbone (NetworkX graph) with node size by article count |
| plot_lens_breadth | function | Number of codes per group of a lens, split into codes owned by one group and shared codes |
| plot_column_costs | function | Bytes billed per GKG column for one year (log scale); the columns the lens pipeline reads are marked |
| plot_cost_scenarios | function | Bars of the bytes scanned by alternative designs (scenario_table) |
| plot_equivalence | function | Counts from the pandas twin against the BigQuery reference (log-log); exact agreement lies on the diagonal |
| sdg_label | function | "6 Clean water and sanitation", shortened with an ellipsis to width characters |
| finish | function | Common finish: light grid on one axis, left-aligned title, recessive spines |
| despine | function | Hide the spines not listed in keep and use a recessive grey for the others |
| BRAND | constant | Pannon blue, the structure colour |
| NAVY | constant | Dark background colour |
| INK | constant | Text colour |
| GRAY | constant | Recessive grey |
| VERM | constant | Vermilion accent |
| BRAND_SEQ | constant | Sequential colour map (white to navy) |
| DIVERGING | constant | Diverging colour map (vermilion – white – blue) |
| OKABE_ITO | constant | Okabe–Ito categorical palette |
| CATEGORICAL | constant | Okabe–Ito palette extended to 16 colours |
| REGION_COLORS | constant | Colours of the case-study units |
| SDG_COLORS | constant | Official colours of the 17 goals |
| SDG_LINE_COLORS | constant | Darker variants of four goal colours for thin lines |
|  |
