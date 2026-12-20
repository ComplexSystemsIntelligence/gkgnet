> Keep, for every node, its k strongest edges by score (the union over both endpoints). score is a column of add_normalisations() (COSINE by default) or any numeric column of edges.

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.top_k_backbone.html

# gkgnet.network.top_k_backbone

gkgnet.network.top_k_backbone(*edges*, *k=2*, *score='COSINE'*, ***, *w='Weight'*, *a='SOURCE_TOTAL'*, *b='TARGET_TOTAL'*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/network.html#top_k_backbone)

Keep, for every node, its `k` strongest edges by `score` (the union over both endpoints).

`score` is a column of [`add_normalisations()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.add_normalisations.html#gkgnet.network.add_normalisations) (`COSINE` by default) or any numeric column of `edges`. Unlike a global threshold, the rule keeps the local structure of weak nodes.

## Examples using `gkgnet.network.top_k_backbone`

!

[A readable backbone of the water topics](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/07_topics/plot_02_topic_backbone.html)

A readable backbone of the water topics
