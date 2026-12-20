# 10 Topic networks and taxonomy-implied edges

> Below the goals lie the World Bank topics. Topic co-occurrence networks show how the problems and solutions of a goal are connected in the news, but many of their strongest edges restate the taxonomy: a parent topic is tagged…

Source: https://complexsystemsintelligence.github.io/gkgnet/book/10-topic-networks-and-taxonomy-implied.html

## Chapter 10
Topic networks and taxonomy-implied edges

Below the goals lie the World Bank topics. Topic co-occurrence networks show how the problems and solutions of a goal are connected in the news, but many of their strongest edges restate the taxonomy: a parent topic is tagged whenever one of its children is. This chapter shows how to detect such edges, how much of a network they account for, and how to extract a readable backbone from the rest, with water (SDG 6) as the example.

### 10.1 Implied edges

GDELT tags parent topics together with their children: an article tagged with Sanitation Technologies is usually also tagged with Sanitation and with Water Supply and Sanitation (fig. [10.1]). The co-occurrence of a child with its parent is then a property of the tagging, not of the article. For an edge between topics a and b with weight wab and topic totals na, nb, the maximal confidence

| confmax(a,b)=wabmin(na,nb) | (10.1) |
|---|---|

is the probability that the rarer topic appears together with the other; it is close to one when one topic (almost) always implies the other. network.flag_implied marks edges with confmax≥𝜃 and gives their direction, from the child (the rarer topic) to the parent; two topics with equal totals that always appear together are indistinguishable in the data.

![Figure 10.1](https://complexsystemsintelligence.github.io/gkgnet/book/main_web20x.svg)

Figure 10.1. Taxonomy-implied edges among water topics (arrows from child to parent). GDELT tags a parent whenever it tags a child, so the edge from the child to the parent – and to the grandparent, dashed – has a maximal confidence close to one. Such edges are among the heaviest of the network and say nothing about the article.

```
edges = network.topic_edge_table(ds.topic_edges(), ds.topic_nodes(), codes=lens.group_codes([6]))
edges = network.flag_implied(edges, threshold=0.9)
share = edges.loc[edges.IMPLIED, "Weight"].sum() / edges.Weight.sum()
print(len(edges), "edges,", int(edges.IMPLIED.sum()), "implied, carrying", f"{share:.1%}", "of the weight")
names = ds.topic_nodes().set_index("code").name.str.strip()
for r in edges[edges.IMPLIED].nlargest(3, "Weight").itertuples():   # child -> parent
    child, parent = (int(c) for c in r.IMPLIES.split("->"))
    print(f"{names[child]} -> {names[parent]}: {r.Weight:,}")

```

Among the 244 edges between SDG 6 topics with at least 2 000 articles in the bundled data, 60 have a maximal confidence of at least 0.9, and these carry 64.5 % of the total edge weight (fig. [10.2]). The heaviest implied edges are Water Supply and Sanitation, Agricultural Water Management and Irrigation and Drainage to Water. In the 2019 pilot the same share was 63 %. The distribution of the maximal confidence is bimodal – a gap separates the implied edges at the top from the content edges below 0.5 – so the result does not depend on the exact threshold (fig. [10.3]). The share differs strongly between goals: 86 % of the edge weight among energy topics (SDG 7) is implied, 52–56 % for food and health, and about 35 % for inequality and climate. A network of raw counts is therefore largely a picture of the taxonomy.

![Figure 10.2](https://complexsystemsintelligence.github.io/gkgnet/book/figures/07_topics/plot_01_implied_edges_1.png)

Figure 10.2. Distribution of the maximal confidence of the edges between SDG 6 topics, weighted by edge weight; edges to the right of the dashed line are taxonomy-implied. Produced by examples/07_topics/plot_01_implied_edges.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/07_topics/plot_01_implied_edges.ipynb)[Example `plot_01_implied_edges.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/07_topics/plot_01_implied_edges.html)

![Figure 10.3](https://complexsystemsintelligence.github.io/gkgnet/book/figures/07_topics/plot_01_implied_edges_2.png)

Figure 10.3. Share of the edge weight classified as taxonomy-implied for thresholds of the maximal confidence, for the six focus goals of the bundled topic table. Produced by examples/07_topics/plot_01_implied_edges.py.

### 10.2 A readable backbone

After the implied edges are set aside, the remaining weights are normalised by the cosine measure wab∕nanb, which removes the advantage of frequent topics, and each topic keeps its k strongest links (algorithm [10.1]). Unlike a global threshold, the rule keeps the local structure of weak topics. For larger graphs the disparity filter of Serrano, Boguñá, and Vespignani [[34]] keeps the edges whose weight is significantly larger than a uniform distribution of the node’s strength would give, for at least one endpoint.

![Algorithm\special {t4ht^+}](https://complexsystemsintelligence.github.io/gkgnet/book/main_web21x.svg)

```
edges = network.topic_edge_table(ds.topic_edges(), nodes, codes=lens.group_codes([6]))
edges = network.flag_implied(edges, threshold=0.9)
kept = network.add_normalisations(edges[~edges.IMPLIED], n=1.0)
bb = network.top_k_backbone(kept, k=2, score="COSINE")
B = nx.from_pandas_edgelist(bb, "Source", "Target", edge_attr=["Weight", "COSINE"])
print(B.number_of_nodes(), "topics,", B.number_of_edges(), "links")

```

Figure [10.4] shows the result for SDG 6: 31 topics and 81 links, with the large hubs Water and Ecosystems and a dense cluster of supply, sanitation, drainage, irrigation and wastewater topics. Keeping more links per topic adds edges quickly – 48 links for k=1, 154 for k=6, of 184 non-implied edges – while the disparity filter is much sparser on this small graph, keeping 18 links at α=0.05 (fig. [10.5]).

![Figure 10.4](https://complexsystemsintelligence.github.io/gkgnet/book/figures/07_topics/plot_02_topic_backbone_1.png)

Figure 10.4. Backbone of the SDG 6 topics: implied edges removed, two strongest cosine-normalised links per topic. Node size: articles mentioning the topic. Produced by examples/07_topics/plot_02_topic_backbone.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/07_topics/plot_02_topic_backbone.ipynb)[Example `plot_02_topic_backbone.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/07_topics/plot_02_topic_backbone.html)

![Figure 10.5](https://complexsystemsintelligence.github.io/gkgnet/book/figures/07_topics/plot_02_topic_backbone_2.png)

Figure 10.5. Number of links kept by the top-kbackbone (left) and by the disparity filter (right); dashed: all 184 non-implied edges. Produced by examples/07_topics/plot_02_topic_backbone.py.

Exporting networks

network.to_graph turns any edge table into a NetworkX graph with all columns as attributes, and network.export_gexf writes it for Gephi, the tool used in the 2021 data article. Keep the IMPLIED flag as an attribute rather than deleting the edges, so that the taxonomy remains visible as a separate layer.

In a nutshell: Topic backbones

Restrict the topic edges to the topics of a goal and attach the topic totals. Flag edges whose maximal confidence reaches 0.9 as taxonomy-implied and set them aside: in the bundled data they carry 64.5 % of the edge weight among water topics and 86 % among energy topics. Normalise the remaining weights (cosine, Jaccard or lift) and keep the k strongest links per topic, or apply the disparity filter. In gkgnet: network.topic_edge_table, flag_implied, add_normalisations, top_k_backbone, disparity_filter, to_graph, export_gexf.
