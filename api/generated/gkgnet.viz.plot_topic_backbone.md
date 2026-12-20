> Draw a topic backbone (NetworkX graph) with node size by article count. Backbone with an edge attribute cos (or weight) for the line widths. Topic -> number of articles.

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_topic_backbone.html

# gkgnet.viz.plot_topic_backbone

gkgnet.viz.plot_topic_backbone(*G*, *sizes*, *names*, *ax=None*, *n_labels=16*, *color=None*, *title=None*, *seed=0*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/viz/topics.html#plot_topic_backbone)

Draw a topic backbone (NetworkX graph) with node size by article count.

Parameters:

**G**[`networkx.Graph`](https://networkx.org/documentation/stable/reference/classes/graph.html#networkx.Graph)

Backbone with an edge attribute `cos` (or `weight`) for the line widths.

**sizes**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

Topic -> number of articles.

**names**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

Topic -> label; the `n_labels` largest topics are labelled.

## Examples using `gkgnet.viz.plot_topic_backbone`

!

[A readable backbone of the water topics](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/07_topics/plot_02_topic_backbone.html)

A readable backbone of the water topics
