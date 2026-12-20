> Topic edges in the column convention of this module, with the topic totals attached. gkgnet.datasets.topic_edges() and gkgnet.datasets.topic_nodes(). Keep only edges between these codes (e.g. lens.group_codes([6])).

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.topic_edge_table.html

# gkgnet.network.topic_edge_table

gkgnet.network.topic_edge_table(*topic_edges*, *topic_nodes*, *codes=None*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/network.html#topic_edge_table)

Topic edges in the column convention of this module, with the topic totals attached.

Parameters:

**topic_edges, topic_nodes**`DataFrame`

[`gkgnet.datasets.topic_edges()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.topic_edges.html#gkgnet.datasets.topic_edges) and [`gkgnet.datasets.topic_nodes()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.topic_nodes.html#gkgnet.datasets.topic_nodes).

**codes**[iterable](https://docs.python.org/3/glossary.html#term-iterable), `optional`

Keep only edges between these codes (e.g. `lens.group_codes([6])`).

Returns:

`DataFrame`

Columns `Source,Target,Weight,SOURCE_TOTAL,TARGET_TOTAL` plus the original columns.

## Examples using `gkgnet.network.topic_edge_table`

!

[Taxonomy-implied edges](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/07_topics/plot_01_implied_edges.html)

Taxonomy-implied edges

!

[A readable backbone of the water topics](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/07_topics/plot_02_topic_backbone.html)

A readable backbone of the water topics
