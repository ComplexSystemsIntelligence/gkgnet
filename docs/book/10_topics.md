# Topic networks and taxonomy-implied edges

> *Below the goals lie the World Bank topics. Topic co-occurrence networks show how a goal's problems and solutions are connected in the news, but many of their strongest edges restate the taxonomy. This chapter shows how to detect such edges and extract a readable backbone, using water (SDG 6) as the example.*

## Implied edges

GDELT tags parent topics together with their children: an article tagged with *Sanitation Technologies* is usually also tagged with *Sanitation* and *Water Supply and Sanitation*. For an edge between topics $a$ and $b$ with weight $w_{ab}$ and topic totals $n_a,n_b$, the maximal confidence $w_{ab}/\min(n_a,n_b)$ is close to one when one topic (almost) always implies the other. `network.flag_implied` marks such edges and gives their direction.

Among the 244 edges between SDG 6 topics with at least 2 000 articles in the bundled data, 60 have a maximal confidence of at least 0.9, and these carry 64.5% of the total edge weight. In the 2019 pilot the same share was 63%. A network of raw counts is therefore largely a picture of the taxonomy.

## A readable backbone

After removing implied edges, the remaining weights are normalised by the cosine measure $w_{ab}/\sqrt{n_a n_b}$ and each topic keeps its two strongest links. Figure 10.1 shows the result: 31 topics and 81 links, with the large hubs *Water* and *Ecosystems* and a dense cluster of supply, sanitation, drainage, irrigation and wastewater topics. For larger graphs the disparity filter of Serrano, Boguñá, and Vespignani (2009) (`network.disparity_filter`) keeps the edges that are significant for at least one endpoint.

<figure id="fig:sdg6">
<img src="../_static/figures/fig_sdg6_backbone.png" />
<figcaption><strong>Figure 10.1.</strong> Backbone of SDG 6 topics: implied edges removed, two strongest cosine-normalised links per topic. Node size: articles mentioning the topic.</figcaption>
</figure>

> **Method summary: topic backbones**
>
> 1.  Restrict the `te` edges to the topics of the goal; attach topic totals.
>
> 2.  Flag edges with maximal confidence $\ge 0.9$ as taxonomy-implied and set them aside.
>
> 3.  Normalise the rest (cosine, Jaccard, lift); keep the $k$ strongest links per topic or apply the disparity filter.
>
> 4.  Export to GEXF for Gephi with `network.export_gexf` if needed.

Serrano, M. Ángeles, Marián Boguñá, and Alessandro Vespignani. 2009. "Extracting the Multiscale Backbone of Complex Weighted Networks." *Proceedings of the National Academy of Sciences* 106 (16): 6483–88. <https://doi.org/10.1073/pnas.0808904106>.
