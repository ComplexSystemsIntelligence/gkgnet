> Co-occurrence network post-processing. normalisation of raw co-occurrence counts (Jaccard, Salton cosine, association strength / lift, PMI, maximal confidence);

Source: https://complexsystemsintelligence.github.io/gkgnet/api/network.html

# Networks

Co-occurrence network post-processing.

- normalisation of raw co-occurrence counts (Jaccard, Salton cosine, association strength / lift, PMI, maximal confidence);

- detection of *taxonomy-implied* edges: GDELT tags parent topics together with their children, so many of the strongest raw edges (e.g. WB 137 Water - 1199 WSS - 139 Sanitation - 2003 Sanitation technologies in the SDG 6 pilot, with identical weights) reproduce the taxonomy rather than news content. An edge with `w/min(n_a,n_b)~1` means one label (almost) always implies the other;

- backbone extraction with the disparity filter (Serrano, Boguna, Vespignani 2009, PNAS 106:6483);

- conversion to NetworkX and GEXF export (Gephi, as used in the original data article).

Normalisations, taxonomy-implied edges, top-k and disparity backbones, graph conversion and GEXF export.

## Functions

| [`add_normalisations`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.add_normalisations.html#gkgnet.network.add_normalisations)(edges, *[, w, a, b, n]) | Return a copy with JACCARD, COSINE, LIFT (association strength), PMI, CONF_MAX columns. |
|---|---|
| [`flag_implied`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.flag_implied.html#gkgnet.network.flag_implied)(edges, *[, threshold, w, a, b]) | Flag edges where one endpoint (almost) always co-occurs with the other (taxonomy implication). |
| [`topic_edge_table`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.topic_edge_table.html#gkgnet.network.topic_edge_table)(topic_edges, topic_nodes[, ...]) | Topic edges in the column convention of this module, with the topic totals attached. |
| [`top_k_backbone`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.top_k_backbone.html#gkgnet.network.top_k_backbone)(edges[, k, score, w, a, b]) | Keep, for every node, its `k` strongest edges by `score` (the union over both endpoints). |
| [`disparity_filter`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.disparity_filter.html#gkgnet.network.disparity_filter)(G[, alpha, weight]) | Multiscale backbone (Serrano et al. 2009). |
| [`to_graph`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.to_graph.html#gkgnet.network.to_graph)(edges, *[, source, target, weight, ...]) | NetworkX graph from an edge table, keeping the other columns as edge attributes. |
| [`export_gexf`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.network.export_gexf.html#gkgnet.network.export_gexf)(G, path) | Write a graph as GEXF for Gephi (NaN and infinite attributes become 0). |
