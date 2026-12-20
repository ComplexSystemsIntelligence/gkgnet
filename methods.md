> Where the methods of gkgnet come from. Group marks methods and data developed by the authors at the University of Pannonia, new marks methods introduced in this package and its book;

Source: https://complexsystemsintelligence.github.io/gkgnet/methods.html

# Method lineage

Where the methods of `gkgnet` come from. *Group* marks methods and data developed by the authors at the University of Pannonia, *new* marks methods introduced in this package and its book; the other rows implement methods of the literature.

## Data and extraction

| Method | API | Origin |
|---|---|---|
| World Bank -> SDG mapping of 1120 topics (group) | [`sdg_lens()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.lens.sdg_lens.html#gkgnet.lens.sdg_lens), [`wb_sdg_mapping()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.lens.wb_sdg_mapping.html#gkgnet.lens.wb_sdg_mapping) | Honti, Czvetkó, Sebestyén, Abonyi, *Data in Brief* 36 (2021) 106978 |
| SDG news statistics and networks from the GKG (group) | [`gkgnet.reference`](https://complexsystemsintelligence.github.io/gkgnet/api/reference.html#module-gkgnet.reference), [`country_topic_sql()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.country_topic_sql.html#gkgnet.sql.country_topic_sql) | Honti et al. (2021); Czvetkó, Honti, Sebestyén, Abonyi, *Heliyon* 7 (2021) |
| Lenses with bitmask encoding and mapping-induced co-occurrence (new) | [`Lens`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.lens.Lens.html#gkgnet.lens.Lens), [`custom_lens()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.lens.custom_lens.html#gkgnet.lens.custom_lens) | this package |
| One-scan extraction, clustered compact tables, two-stage aggregation (new) | [`lens_materialize_sql()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.lens_materialize_sql.html#gkgnet.sql.lens_materialize_sql), [`lens_aggregate_sql()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.lens_aggregate_sql.html#gkgnet.sql.lens_aggregate_sql) | this package |
| Cost-guarded sessions: dry run, byte caps, ledger, cache (new) | [`GKGSession`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.bq.GKGSession.html#gkgnet.bq.GKGSession), [`gkgnet.costs`](https://complexsystemsintelligence.github.io/gkgnet/api/costs.html#module-gkgnet.costs) | this package; BigQuery on-demand pricing |
| pandas twin of the pipeline (new) | [`gkgnet.local`](https://complexsystemsintelligence.github.io/gkgnet/api/local.html#module-gkgnet.local) | this package, verified on a real article sample |
| The Global Knowledge Graph 2.1 | [`GKG_TABLE`](https://complexsystemsintelligence.github.io/gkgnet/api/sql.html#gkgnet.sql.GKG_TABLE) | Leetaru and Schrodt (2013); GDELT GKG 2.1 codebook (2015) |

## Analysis

| Method | API | Origin |
|---|---|---|
| Lift (association strength), PMI, Jaccard | [`pair_table()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.pair_table.html#gkgnet.interlink.pair_table) | van Eck and Waltman, *JASIST* 60 (2009); Church and Hanks (1990) |
| Normalised PMI | `npmi`, `npmi_sup` | Bouma, *Proc. GSCL* (2009) |
| Log-likelihood ratio G2 | [`g2()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.g2.html#gkgnet.interlink.g2) | Dunning, *Computational Linguistics* 19 (1993) |
| Content-supported association, mapping-induced share (new) | `n_supported`, `induced_share`, `*_sup` | this package |
| Emerging pairs: two-proportion test, log rate ratio | [`emerging()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.emerging.html#gkgnet.interlink.emerging) | standard two-sample proportion test |
| Weekday adjustment (multiplicative seasonal index) | [`weekday_adjust()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.weekday_adjust.html#gkgnet.timeseries.weekday_adjust) | classical seasonal decomposition |
| Robust anomalies with median and MAD | [`anomalies()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.anomalies.html#gkgnet.timeseries.anomalies) | Rousseeuw and Croux, *JASA* 88 (1993); Hampel identifier |
| Granger-type lead-lag tests, BIC lag selection | [`granger()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.granger.html#gkgnet.timeseries.granger), [`lead_lag()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.lead_lag.html#gkgnet.timeseries.lead_lag) | Granger, *Econometrica* 37 (1969) |
| Benjamini-Hochberg false discovery rate | [`bh()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.bh.html#gkgnet.timeseries.bh) | Benjamini and Hochberg, *JRSS B* 57 (1995) |
| Relative attention (Balassa-type index) | [`relative_attention()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.relative_attention.html#gkgnet.multilayer.relative_attention) | Balassa, *Manchester School* 33 (1965) |
| Multilayer networks of the goals (group) | [`layers()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.layers.html#gkgnet.multilayer.layers) | Sebestyén, Bulla, Rédey, Abonyi, *J. Environ. Manage.* 238 (2019) |
| Multiplex participation coefficient | [`participation()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.participation.html#gkgnet.multilayer.participation) | Battiston, Nicosia, Latora, *Phys. Rev. E* 89 (2014) |
| Hypergraphs of higher-order interactions | [`gkgnet.hypergraph`](https://complexsystemsintelligence.github.io/gkgnet/api/hypergraph.html#module-gkgnet.hypergraph) | Battiston et al., *Phys. Rep.* 874 (2020) |
| Closed itemsets | [`closed()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.hypergraph.closed.html#gkgnet.hypergraph.closed) | Pasquier, Bastide, Taouil, Lakhal, *ICDT* (1999) |
| Higher-order gain (Kirkwood superposition) | [`higher_order_gain()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.hypergraph.higher_order_gain.html#gkgnet.hypergraph.higher_order_gain) | Kirkwood, *J. Chem. Phys.* 3 (1935) |
| Taxonomy-implied edges by maximal confidence (new) | [`flag_implied()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.flag_implied.html#gkgnet.network.flag_implied) | this package |
| Disparity filter backbone | [`disparity_filter()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.disparity_filter.html#gkgnet.network.disparity_filter) | Serrano, Boguñá, Vespignani, *PNAS* 106 (2009) |
| Top-k backbone by cosine-normalised weight | [`top_k_backbone()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.top_k_backbone.html#gkgnet.network.top_k_backbone) | Salton cosine; k-nearest-neighbour sparsification |

Related work of the group on SDG interactions: indicator networks (Sebestyén, Bulla, Rédey, Abonyi 2019), causality analysis of indicator time series (Dörgő, Sebestyén, Abonyi 2018) and text mining of voluntary national reviews (Sebestyén, Domokos, Abonyi 2020); the full references are in the book.
