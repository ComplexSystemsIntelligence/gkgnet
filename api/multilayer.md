> Country profiles and multilayer comparison. Countries are compared through how the news that mentions them is distributed over the goals, following the multilayer view of our earlier work on SDG indicator networks (Sebestyén…

Source: https://complexsystemsintelligence.github.io/gkgnet/api/multilayer.html

# Countries and layers

Country profiles and multilayer comparison.

Countries are compared through how the news that mentions them is distributed over the goals, following the multilayer view of our earlier work on SDG indicator networks (Sebestyén, Bulla, Rédey, Abonyi 2019, J. Environ. Manage. 238:126-135): every goal defines a layer, and countries are linked in a layer when the news connects them on that goal.

- [`profiles()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.profiles.html#gkgnet.multilayer.profiles) - unit x goal share matrix (the share of a unit’s lens articles that mention each goal);

- [`relative_attention()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.relative_attention.html#gkgnet.multilayer.relative_attention) - Balassa-type index `RAI=share_unit/share_reference`; `RAI>1` means the goal is over-represented in news about the unit;

- [`similarity()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.similarity.html#gkgnet.multilayer.similarity) - cosine / correlation similarity of profiles and k-nearest-neighbour graphs;

- [`layers()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.layers.html#gkgnet.multilayer.layers) - one country co-mention network per goal from [`gkgnet.datasets.country_edges()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.country_edges.html#gkgnet.datasets.country_edges);

- [`layer_overlap()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.layer_overlap.html#gkgnet.multilayer.layer_overlap) and [`participation()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.participation.html#gkgnet.multilayer.participation) - edge overlap between layers and the multiplex participation coefficient of Battiston, Nicosia and Latora (2014, Phys. Rev. E 89:032804).

Goal profiles, relative attention, profile similarity, goal layers, overlap and multiplex participation.

## Functions

| [`profiles`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.profiles.html#gkgnet.multilayer.profiles)(monthly[, months, groups, ...]) | Unit x goal matrix of shares `s_ug=n_ug/n_u`for units with at least `min_articles`. |
|---|---|
| [`relative_attention`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.relative_attention.html#gkgnet.multilayer.relative_attention)(prof[, reference]) | Balassa-type relative attention `RAI_ug=s_ug/s_reference,g` (> 1: over-represented). |
| [`similarity`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.similarity.html#gkgnet.multilayer.similarity)(prof[, method, center]) | Unit x unit similarity of goal profiles (profiles centred on the column means by default). |
| [`knn_graph`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.knn_graph.html#gkgnet.multilayer.knn_graph)(sim[, k]) | Graph linking every unit to its `k` most similar units (edge weight = similarity). |
| [`layers`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.layers.html#gkgnet.multilayer.layers)(country_edges[, groups, weight]) | One country co-mention graph per goal (`0` = all lens articles) from [`gkgnet.datasets.country_edges()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.country_edges.html#gkgnet.datasets.country_edges). |
| [`layer_overlap`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.layer_overlap.html#gkgnet.multilayer.layer_overlap)(L[, top, weight]) | Jaccard overlap of the (strongest `top`) edge sets of every pair of layers. |
| [`participation`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.participation.html#gkgnet.multilayer.participation)(L[, weight]) | Multiplex participation coefficient `P_i=M/(M-1)(1-sum_a(s_i^a/o_i)^2)`. |
