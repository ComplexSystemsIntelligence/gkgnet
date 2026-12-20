# 8 Countries and layers

> Countries differ in which goals their news emphasises and in which other countries they are discussed with.

Source: https://complexsystemsintelligence.github.io/gkgnet/book/08-countries-and-layers.html

## Chapter 8
Countries and layers

Countries differ in which goals their news emphasises and in which other countries they are discussed with. This chapter measures the over-representation of goals in news about Hungary, the V4 and the EU27, finds the countries whose news profiles resemble Hungary’s, and treats the goal-specific co-mention networks of the countries as layers of a multiplex network, following our earlier multilayer analysis of the SDG indicators.

### 8.1 Relative attention

The goal profile of a unit u – a country or a region – is the vector of shares su,g=nu,g∕nu of its SDG-coded articles that mention each goal. To compare units of very different size we use a Balassa-type index [[28]], the relative attention

| RAIu,g=su,gsref,g, | (8.1) |
|---|---|

with the world as reference: values above one mean that goal g is over-represented in the news about unit u. The index is a ratio of shares, so the breadth of a goal in the mapping (section [3.1](https://complexsystemsintelligence.github.io/gkgnet/book/03-lenses-from-thousands-of-themes.html#the-world-bank-taxonomy-and-the-sdg-mapping)) cancels, and goals can be compared with each other.

```
P = multilayer.profiles(ds.monthly(), months=months, min_articles=50000)
R = multilayer.relative_attention(P, reference="WORLD")
print(len(P), "units with at least 50,000 articles")
print(R.loc["HU"].sort_values().round(2).iloc[[0, 1, 2, -3, -2, -1]].to_dict())

```

In news mentioning Hungary, energy is the most over-represented goal (RAI 1.46), followed by partnerships (1.27) and climate action (1.18), while gender equality (0.65), health (0.69), food (0.74) and water (0.83) are under-represented (fig. [8.1]). The V4 shares the energy and climate emphasis in weaker form (1.24 and 1.17) and under-represents gender equality even more strongly (0.55); the EU27 profile stays within −5 and +11% of the world’s for every goal.

![Figure 8.1](https://complexsystemsintelligence.github.io/gkgnet/book/figures/05_countries/plot_01_relative_attention_1.png)

Figure 8.1. Relative attention (log2scale) of each goal in news mentioning Hungary, the V4 and the EU27, relative to all SDG-coded news, twelve complete months. Produced by examples/05_countries/plot_01_relative_attention.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/05_countries/plot_01_relative_attention.ipynb)[Example `plot_01_relative_attention.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/05_countries/plot_01_relative_attention.html)

Small units have noisy profiles, so profiles are computed only for units with enough articles. Figure [8.2] shows how the spread of the energy index over the countries depends on the threshold: the band of the middle 80 % of countries hardly narrows, and Hungary’s value, 1.46, stays above the median country for every threshold. The analyses below use the 151 countries with at least 50 000 SDG-coded articles in twelve months.

![Figure 8.2](https://complexsystemsintelligence.github.io/gkgnet/book/figures/05_countries/plot_01_relative_attention_2.png)

Figure 8.2. Distribution of the relative attention to energy (SDG 7) over countries as a function of the minimum number of articles of a country; dashed: Hungary. Produced by examples/05_countries/plot_01_relative_attention.py.

### 8.2 Similar profiles

Two countries are similar when the news that mentions them is distributed over the goals in the same way. Raw profiles are dominated by the common pattern – every country’s news mentions SDG 16 often and SDG 5 rarely – so profiles are first centred on the mean profile of all units, and the cosine of the centred profiles,

| cos(u,v)=(𝐬u−𝐬¯)𝖳(𝐬v−𝐬¯)∥𝐬u−𝐬¯∥∥𝐬v−𝐬¯∥, | (8.2) |
|---|---|

measures how similarly two countries deviate from it. Without centring, all similarities are close to one.

```
S = multilayer.similarity(P, method="cosine", center=True)
top = S.loc["HU"].drop("HU").nlargest(8)
print({geo.fips_name(c): round(v, 2) for c, v in top.items()})

```

The countries whose news looks most like Hungary’s are Russia (0.92), Ukraine (0.90), Belarus (0.88), Azerbaijan (0.86) and Armenia (0.85), with Estonia, Latvia and Poland next (fig. [8.3]); correlation instead of cosine gives the same order. The similarity concerns the composition of coverage, which in this period is shaped strongly by energy supply and regional security, not the countries’ development outcomes. A k-nearest-neighbour graph of the profiles connects the 151 countries into two components for k=2 and into one for k≥5, which makes it a natural input for community detection.

![Figure 8.3](https://complexsystemsintelligence.github.io/gkgnet/book/figures/05_countries/plot_02_similar_profiles_1.png)

Figure 8.3. The ten countries whose goal profiles are most similar to Hungary’s (centred cosine similarity, countries with at least 50 000 articles). Produced by examples/05_countries/plot_02_similar_profiles.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/05_countries/plot_02_similar_profiles.ipynb)[Example `plot_02_similar_profiles.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/05_countries/plot_02_similar_profiles.html)

### 8.3 Goal layers of the country network

Two countries are linked in a layer when articles on that goal mention both. The bundled ce table provides one layer for all SDG-coded news and one each for SDG 2, 6, 7 and 13, with 5 000–7 000 links among about 220 countries per layer (fig. [8.4]). Following our earlier multilayer analysis of the SDG indicators [[8], [9]] and the multiplex measures of Battiston, Nicosia, and Latora [[29]], multilayer offers two summaries.

![Figure 8.4](https://complexsystemsintelligence.github.io/gkgnet/book/main_web16x.svg)

Figure 8.4. Goal layers of the country co-mention network. Every layer has the same nodes (countries) and its own links: two countries are linked when articles on the goal mention both. Dashed lines join the copies of a country. The overlap compares the strongest links of two layers; the participation measures how evenly a country’s links spread over the layers.

The overlap of the strongest links of two layers – the Jaccard index of their top-k edge sets – shows how far two goals share their geography of news. The multiplex participation coefficient

| Pi=MM−1(1−∑α=1M(siαoi)2), | (8.3) |
|---|---|

with siα the strength of country i in layer α, oi=∑αsiα its total strength and M the number of layers, is close to one when a country’s links are spread evenly over the layers and zero when they are concentrated in one (algorithm [8.1]).

![Algorithm\special {t4ht^+}](https://complexsystemsintelligence.github.io/gkgnet/book/main_web17x.svg)

```
L = multilayer.layers(ds.country_edges(), groups=(0, 2, 6, 7, 13))
print({g: (G.number_of_nodes(), G.number_of_edges()) for g, G in L.items()})
O = multilayer.layer_overlap(L, top=200)
P = multilayer.participation({g: L[g] for g in (2, 6, 7, 13)})
print(O.round(2))
print("Hungary:", round(P["HU"], 3), " median:", round(P.median(), 3))

```

Energy and climate are nearly the same network (overlap 0.90 of the 200 strongest links); food and water differ most (0.69; fig. [8.5], left). Hungary’s participation over the four goal layers is 0.967, close to the median of all countries (0.961): values close to one are typical, because the strongest country pairs appear in every layer, so the coefficient discriminates little for these layers and is more informative for lenses with more heterogeneous groups (fig. [8.5], right). The overlap depends on how deep into the ranking one looks (fig. [8.6]): the energy–climate overlap stays at about 0.9 from 50 to 2000 links, whereas food and water overlap least at every depth, rising from 0.67 to 0.84.

![Figure 8.5](https://complexsystemsintelligence.github.io/gkgnet/book/figures/05_countries/plot_03_goal_layers_1.png)

Figure 8.5. Left: Jaccard overlap of the 200 strongest country links of the goal layers. Right: multiplex participation of the countries over the layers of SDG 2, 6, 7 and 13, with Hungary, the United States and China marked. Produced by examples/05_countries/plot_03_goal_layers.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/05_countries/plot_03_goal_layers.ipynb)[Example `plot_03_goal_layers.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/05_countries/plot_03_goal_layers.html)

![Figure 8.6](https://complexsystemsintelligence.github.io/gkgnet/book/figures/05_countries/plot_03_goal_layers_2.png)

Figure 8.6. Jaccard overlap of four pairs of goal layers as a function of the number of strongest links compared. Produced by examples/05_countries/plot_03_goal_layers.py.

In a nutshell: Country comparison

Build goal profiles of units with enough articles and divide them by the world profile to obtain the relative attention, plotted on a log scale; it removes the breadth of the goals in the mapping. Compare profiles with the cosine of centred profiles and connect units with k-nearest-neighbour graphs. Treat goal-specific co-mention networks as layers of a multiplex network and summarise them by the overlap of their strongest links and by the participation of the countries. In the bundled data energy is the most over-represented goal in news about Hungary (RAI 1.46), and the energy and climate layers share 90 % of their strongest links. In gkgnet: multilayer.profiles, relative_attention, similarity, knn_graph, layers, layer_overlap, participation.
