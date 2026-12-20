> Flag edges where one endpoint (almost) always co-occurs with the other (taxonomy implication). IMPLIES gives the direction child -> parent (the endpoint with the smaller total);

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.flag_implied.html

# gkgnet.network.flag_implied

gkgnet.network.flag_implied(*edges*, ***, *threshold=0.98*, *w='Weight'*, *a='SOURCE_TOTAL'*, *b='TARGET_TOTAL'*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/network.html#flag_implied)

Flag edges where one endpoint (almost) always co-occurs with the other (taxonomy implication).

`IMPLIES` gives the direction child -> parent (the endpoint with the smaller total); `a<->b` marks labels that always appear together (indistinguishable in the data).

## Examples using `gkgnet.network.flag_implied`

!

[Taxonomy-implied edges](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/07_topics/plot_01_implied_edges.html)

Taxonomy-implied edges

!

[A readable backbone of the water topics](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/07_topics/plot_02_topic_backbone.html)

A readable backbone of the water topics
