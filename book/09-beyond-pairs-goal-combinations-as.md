# 9 Beyond pairs: goal combinations as hypergraphs

> An article that discusses water, food and climate is one event involving three goals, not three separate links.

Source: https://complexsystemsintelligence.github.io/gkgnet/book/09-beyond-pairs-goal-combinations-as.html

## Chapter 9
Beyond pairs: goal combinations as hypergraphs

An article that discusses water, food and climate is one event involving three goals, not three separate links. This chapter treats the goal sets of articles as weighted hyperedges, finds the combinations that carry the news with frequent and closed itemsets, and asks whether triples of goals appear together as often as their pairwise links suggest. They do not: the news discusses the water–energy–climate nexus mostly in pairs.

### 9.1 Goal sets as hyperedges

The bitmask sm of an article is a set of goals, so the news defines a weighted hypergraph H on the 17 goals [[30]]: every distinct goal set is a hyperedge, weighted by the number of articles with exactly that set. A pairwise network is its clique expansion, in which every hyperedge is replaced by links between all its goals (fig. [9.1]). The expansion keeps the pair counts but loses which goals appeared together in the same article: a triangle of links can come from articles on all three goals or from three separate groups of articles on two goals each.

![Figure 9.1](https://complexsystemsintelligence.github.io/gkgnet/book/main_web18x.svg)

Figure 9.1. Two different hypergraphs with the same pairwise projection. A network of goal pairs cannot tell whether three goals are discussed together or in pairs; the hypergraph of goal sets can.

The bundled hs table keeps every goal set that appears in at least 1000 articles worldwide (100 in the regions): 3 661 sets covering 96.5 % of all articles. Supports computed from it are therefore slight underestimates; exact single-goal and pair counts come from the cm and pc tables.

```
sets = ds.sdg_sets()
H = hg.from_sets(sets, region="WORLD")
total = ds.manifest()["compact_table"]["articles"]
print(len(H), "goal sets; coverage of all articles:", f"{hg.coverage(sets, total):.1%}")
print(H.head(3)[["sdgs", "size", "n"]].to_string(index=False))

```

Articles touch many goals at once. Only 13.7 % mention a single goal, and about half mention five or more (fig. [9.2]); the distribution is almost the same in news about Hungary, the V4 and the EU27. The most frequent set is SDG 16 alone (5.8 million articles); the second is {9,11,12,16,17} (5.5 million), which no single topic maps to: it is produced by two topics that are almost always tagged together, Information and Communication Technologies (goals 9, 11, 12) and Digital Government (9, 16, 17). Frequent hyperedges, like strong network edges, can reflect co-tagging in the taxonomy rather than editorial combinations (chapter [10](https://complexsystemsintelligence.github.io/gkgnet/book/10-topic-networks-and-taxonomy-implied.html#topic-networks-and-taxonomyimplied-edges)).

![Figure 9.2](https://complexsystemsintelligence.github.io/gkgnet/book/figures/06_hypergraphs/plot_01_goal_sets_1.png)

Figure 9.2. Share of articles by the number of goals they mention, worldwide, twelve months. Produced by examples/06_hypergraphs/plot_01_goal_sets.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/06_hypergraphs/plot_01_goal_sets.ipynb)[Example `plot_01_goal_sets.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/06_hypergraphs/plot_01_goal_sets.html)

### 9.2 Frequent and closed itemsets

A set of goals S is frequent if its support – the share of articles whose goal set contains S – reaches a threshold σ, and closed if no proper superset has the same support [[31], [32]]. Closed itemsets summarise the frequent combinations without redundancy; this was the approach of our frequent-itemset study of climate news. With weighted hyperedges the supports are computed level-wise: a set of size k+1 can be frequent only if its subsets of size k are (algorithm [9.1]).

![Algorithm\special {t4ht^+}](https://complexsystemsintelligence.github.io/gkgnet/book/main_web19x.svg)

```
sup = hg.supports(H, max_size=4, min_support=0.05)
cl = hg.closed(sup)
print(len(sup), "frequent itemsets,", len(cl), "closed")
print(cl[cl["size"] >= 3].head(4).to_string(index=False))

```

With a 5 % threshold there are 483 frequent and 481 closed itemsets of up to four goals. The largest triples and quadruples all combine industry, cities, consumption, institutions and partnerships, such as {9,11,16} (28 % of articles) and {9,11,16,17} (25 %; fig. [9.3]). Nearly every frequent itemset is also closed (fig. [9.4]): with millions of articles, the supports of a set and of its supersets almost never coincide exactly, so here the minimum support, not closedness, does the pruning. For smaller corpora – a single region or month – closedness may remove more.

![Figure 9.3](https://complexsystemsintelligence.github.io/gkgnet/book/figures/06_hypergraphs/plot_02_closed_itemsets_1.png)

Figure 9.3. Supports of the fifteen most frequent closed itemsets of two to four goals, worldwide. Produced by examples/06_hypergraphs/plot_02_closed_itemsets.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/06_hypergraphs/plot_02_closed_itemsets.ipynb)[Example `plot_02_closed_itemsets.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/06_hypergraphs/plot_02_closed_itemsets.html)

![Figure 9.4](https://complexsystemsintelligence.github.io/gkgnet/book/figures/06_hypergraphs/plot_02_closed_itemsets_2.png)

Figure 9.4. Number of frequent and closed itemsets of up to four goals as a function of the minimum support. Produced by examples/06_hypergraphs/plot_02_closed_itemsets.py.

### 9.3 Do triples compose from pairs?

If goal pairs combined independently into triples, the support of a triple would follow from its pairs. The Kirkwood superposition approximation, introduced for the three-body correlations of fluids [[33]], gives the prediction

| p^abc=pabpacpbcpapbpc, | (9.1) |
|---|---|

and hypergraph.higher_order_gain returns the ratio κabc=pabc∕p^abc of the observed to the predicted support. Values above one indicate that the three goals appear together more often than their pairwise links suggest; values below one, that they are discussed in pairs.

```
triples = [(2, 6, 13), (6, 7, 13), (2, 6, 7), (2, 7, 13), (2, 3, 6), (6, 13, 14), (7, 9, 13), (9, 11, 12)]
gain = {t: round(float(hg.higher_order_gain(H, t)), 2) for t in triples}
print(gain)

```

For the water–energy–climate triple {6,7,13} the ratio is 0.49: articles discussing all three goals are half as frequent as the three pairwise links would suggest (fig. [9.5]). The same holds for water–climate–oceans {6,13,14} (0.55), more weakly for food–water–climate {2,6,13}(0.79), while food–water–energy {2,6,7} composes almost exactly as predicted (0.99). The news therefore discusses the nexus mostly in pairs – water with climate, energy with climate – but rarely all three in the same article. A pairwise network would present the nexus as more integrated than the coverage is.

![Figure 9.5](https://complexsystemsintelligence.github.io/gkgnet/book/figures/06_hypergraphs/plot_03_higher_order_1.png)

Figure 9.5. Observed support of goal triples divided by the support predicted from their pairs (Kirkwood approximation), worldwide; values below one indicate that the triple appears less often than its pairwise links suggest. Produced by examples/06_hypergraphs/plot_03_higher_order.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/06_hypergraphs/plot_03_higher_order.ipynb)[Example `plot_03_higher_order.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/06_hypergraphs/plot_03_higher_order.html)

The pattern holds in every region (fig. [9.6]). The water–energy–climate triple stays near one half in the world, the EU27, the V4 and Hungary; in Hungarian news, however, food, water and energy appear together more often than their pairs predict (1.34). The regional set tables keep sets with at least 100 articles, so their supports are lower bounds, and differences of this size between regions should be confirmed on article-level data before they are interpreted.

![Figure 9.6](https://complexsystemsintelligence.github.io/gkgnet/book/figures/06_hypergraphs/plot_03_higher_order_2.png)

Figure 9.6. Higher-order gain of four nexus triples in news about the world, the EU27, the V4 and Hungary. Produced by examples/06_hypergraphs/plot_03_higher_order.py.

In a nutshell: Hypergraph view

Treat each distinct goal set as a hyperedge weighted by its article count and report the coverage of the retained sets and the distribution of set sizes. Mine frequent itemsets level-wise with weighted supports and keep the closed ones. Compare the observed supports of triples with the pairwise Kirkwood prediction: the higher-order gain separates combinations that the news discusses jointly from those it discusses in pairs. The water–energy–climate triple has a gain of 0.49 worldwide. In gkgnet: hypergraph.from_sets, coverage, size_distribution, supports, closed, higher_order_gain, clique_expansion, incidence.
