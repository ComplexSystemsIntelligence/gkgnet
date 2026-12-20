> Static visualizations (matplotlib) in the house style of the toolbox family. Every function returns its Axes (or Figure for multi-panel views) and accepts ax= where a single panel is drawn. Goals carry the official SDG colours;

Source: https://complexsystemsintelligence.github.io/gkgnet/api/viz.html

# Visualization

Static visualizations (matplotlib) in the house style of the toolbox family.

Every function returns its Axes (or Figure for multi-panel views) and accepts `ax=` where a single panel is drawn. Goals carry the official SDG colours; structure uses Pannon blue; the case-study units (HU, V4, EU27, WORLD) have fixed colours.

Matplotlib views of attention, interlinkages, countries, hypergraphs, topics and the pipeline.

## Functions

| [`plot_share_heatmap`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_share_heatmap.html#gkgnet.viz.plot_share_heatmap)(monthly[, unit, months, ...]) | Goal x month heatmap of the share (%) of lens articles that mention each goal. |
|---|---|
| [`plot_weekday_profile`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_weekday_profile.html#gkgnet.viz.plot_weekday_profile)(daily[, region, goal, axes]) | Two panels: the weekday profile of the article volume and of one goal's share. |
| [`plot_share_lines`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_share_lines.html#gkgnet.viz.plot_share_lines)(share, groups[, ax, ...]) | Daily shares of selected goals (in percent), optionally smoothed by a centred rolling mean. |
| [`plot_anomalies`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_anomalies.html#gkgnet.viz.plot_anomalies)(anom[, ax, label, color, ...]) | A series with its trailing median and the flagged days of [`gkgnet.timeseries.anomalies()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.anomalies.html#gkgnet.timeseries.anomalies). |
| [`plot_lead_lag`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_lead_lag.html#gkgnet.viz.plot_lead_lag)(ll[, value, ax, title]) | Cause x effect matrix of a lead-lag test table ([`gkgnet.timeseries.lead_lag()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.lead_lag.html#gkgnet.timeseries.lead_lag)). |
| [`plot_cross_correlation`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_cross_correlation.html#gkgnet.viz.plot_cross_correlation)(cc[, ax, title, n]) | Cross-correlation by lag ([`gkgnet.timeseries.cross_correlation()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.cross_correlation.html#gkgnet.timeseries.cross_correlation)); positive lags: x leads. |
| [`plot_induced_share`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_induced_share.html#gkgnet.viz.plot_induced_share)(table[, top, ax, title]) | Horizontal bars of the mapping-induced share of the `top` pairs of a `pair_table()`. |
| [`plot_lift_comparison`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_lift_comparison.html#gkgnet.viz.plot_lift_comparison)(table[, ax, annotate, ...]) | Lift from all co-occurrences against lift from content-supported co-occurrences (log-log). |
| [`plot_matrix`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_matrix.html#gkgnet.viz.plot_matrix)(M[, ax, vmax, cmap, title, ...]) | Symmetric goal x goal matrix on a diverging scale centred at zero. |
| [`plot_goal_network`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_goal_network.html#gkgnet.viz.plot_goal_network)(M, threshold[, ax, ...]) | Circular goal network: an edge for every pair with value >= `threshold`. |
| [`plot_emerging`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_emerging.html#gkgnet.viz.plot_emerging)(em[, top, ax, title, color]) | Pairs with the largest rise of the co-occurrence rate ([`gkgnet.interlink.emerging()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.emerging.html#gkgnet.interlink.emerging)). |
| [`plot_contrast`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_contrast.html#gkgnet.viz.plot_contrast)(ct[, top, ax, title, value_label]) | The pairs with the largest positive and negative differences of [`gkgnet.interlink.contrast()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.contrast.html#gkgnet.interlink.contrast). |
| [`plot_relative_attention`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_relative_attention.html#gkgnet.viz.plot_relative_attention)(R, units[, ax, ...]) | Grouped bars of the relative attention index on a log2 scale. |
| [`plot_similar_units`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_similar_units.html#gkgnet.viz.plot_similar_units)(sim, unit[, top, ax, ...]) | The `top` units whose goal profiles are most similar to `unit`. |
| [`plot_layer_overlap`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_layer_overlap.html#gkgnet.viz.plot_layer_overlap)(O[, labels, ax, title, vmin]) | Layer x layer overlap matrix ([`gkgnet.multilayer.layer_overlap()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.layer_overlap.html#gkgnet.multilayer.layer_overlap)). |
| [`plot_participation`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_participation.html#gkgnet.viz.plot_participation)(P[, highlight, ax, ...]) | Histogram of the multiplex participation coefficients with selected countries marked. |
| [`plot_set_sizes`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_set_sizes.html#gkgnet.viz.plot_set_sizes)(hyper[, ax, title]) | Share of articles by the number of goals they mention ([`gkgnet.hypergraph.size_distribution()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.hypergraph.size_distribution.html#gkgnet.hypergraph.size_distribution)). |
| [`plot_itemsets`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_itemsets.html#gkgnet.viz.plot_itemsets)(sup[, top, ax, title]) | Supports of the `top` itemsets ([`gkgnet.hypergraph.supports()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.hypergraph.supports.html#gkgnet.hypergraph.supports) or [`closed()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.hypergraph.closed.html#gkgnet.hypergraph.closed)) as bars. |
| [`plot_higher_order_gain`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_higher_order_gain.html#gkgnet.viz.plot_higher_order_gain)(hyper, triples[, ax, ...]) | Observed / pairwise-predicted support of goal triples (Kirkwood approximation). |
| [`plot_confidence`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_confidence.html#gkgnet.viz.plot_confidence)(edges[, threshold, ax, ...]) | Distribution of the maximal confidence of topic edges, weighted by edge weight. |
| [`plot_topic_backbone`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_topic_backbone.html#gkgnet.viz.plot_topic_backbone)(G, sizes, names[, ax, ...]) | Draw a topic backbone (NetworkX graph) with node size by article count. |
| [`plot_lens_breadth`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_lens_breadth.html#gkgnet.viz.plot_lens_breadth)(lens[, ax, title]) | Number of codes per group of a lens, split into codes owned by one group and shared codes. |
| [`plot_column_costs`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_column_costs.html#gkgnet.viz.plot_column_costs)([column_gb, highlight, ...]) | Bytes billed per GKG column for one year (log scale); the columns the lens pipeline reads are marked. |
| [`plot_cost_scenarios`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_cost_scenarios.html#gkgnet.viz.plot_cost_scenarios)(table[, ax, title, free_tib]) | Bars of the bytes scanned by alternative designs ([`gkgnet.costs.scenario_table()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.costs.scenario_table.html#gkgnet.costs.scenario_table)). |
| [`plot_equivalence`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_equivalence.html#gkgnet.viz.plot_equivalence)(local, reference[, ax, title]) | Counts from the pandas twin against the BigQuery reference (log-log); exact agreement lies on the diagonal. |
| [`sdg_label`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.sdg_label.html#gkgnet.viz.sdg_label)(g[, width]) | `"6Cleanwaterandsanitation"`, shortened with an ellipsis to `width` characters. |
| [`finish`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.finish.html#gkgnet.viz.finish)(ax[, title, grid]) | Common finish: light grid on one axis, left-aligned title, recessive spines. |
| [`despine`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.despine.html#gkgnet.viz.despine)(ax[, keep]) | Hide the spines not listed in `keep` and use a recessive grey for the others. |

## Constants

gkgnet.viz.BRAND

str(object=’’) -> str str(bytes_or_buffer[, encoding[, errors]]) -> str

Create a new string object from the given object. If encoding or errors is specified, then the object must expose a data buffer that will be decoded using the given encoding and error handler. Otherwise, returns the result of object.__str__() (if defined) or repr(object). encoding defaults to sys.getdefaultencoding(). errors defaults to ‘strict’.

gkgnet.viz.NAVY

str(object=’’) -> str str(bytes_or_buffer[, encoding[, errors]]) -> str

Create a new string object from the given object. If encoding or errors is specified, then the object must expose a data buffer that will be decoded using the given encoding and error handler. Otherwise, returns the result of object.__str__() (if defined) or repr(object). encoding defaults to sys.getdefaultencoding(). errors defaults to ‘strict’.

gkgnet.viz.INK

str(object=’’) -> str str(bytes_or_buffer[, encoding[, errors]]) -> str

Create a new string object from the given object. If encoding or errors is specified, then the object must expose a data buffer that will be decoded using the given encoding and error handler. Otherwise, returns the result of object.__str__() (if defined) or repr(object). encoding defaults to sys.getdefaultencoding(). errors defaults to ‘strict’.

gkgnet.viz.GRAY

str(object=’’) -> str str(bytes_or_buffer[, encoding[, errors]]) -> str

Create a new string object from the given object. If encoding or errors is specified, then the object must expose a data buffer that will be decoded using the given encoding and error handler. Otherwise, returns the result of object.__str__() (if defined) or repr(object). encoding defaults to sys.getdefaultencoding(). errors defaults to ‘strict’.

gkgnet.viz.VERM

str(object=’’) -> str str(bytes_or_buffer[, encoding[, errors]]) -> str

Create a new string object from the given object. If encoding or errors is specified, then the object must expose a data buffer that will be decoded using the given encoding and error handler. Otherwise, returns the result of object.__str__() (if defined) or repr(object). encoding defaults to sys.getdefaultencoding(). errors defaults to ‘strict’.

gkgnet.viz.BRAND_SEQ

Colormap objects based on lookup tables using linear segments.

The lookup table is generated using linear interpolation for each primary color, with the 0-1 domain divided into any number of segments.

gkgnet.viz.DIVERGING

Colormap objects based on lookup tables using linear segments.

The lookup table is generated using linear interpolation for each primary color, with the 0-1 domain divided into any number of segments.

gkgnet.viz.OKABE_ITO

Built-in mutable sequence.

If no argument is given, the constructor creates a new empty list. The argument must be an iterable if specified.

gkgnet.viz.CATEGORICAL

Built-in mutable sequence.

If no argument is given, the constructor creates a new empty list. The argument must be an iterable if specified.

gkgnet.viz.REGION_COLORS

gkgnet.viz.SDG_COLORS

gkgnet.viz.SDG_LINE_COLORS
