# Beyond pairs: goal combinations as hypergraphs

> *An article that discusses water, food and climate is one event involving three goals, not three separate links. This chapter treats the goal sets of articles as weighted hyperedges, finds the combinations that carry the news with closed itemsets, and asks whether triples of goals appear together as often as their pairwise links suggest.*

## Goal sets as hyperedges

Each article's bitmask `sm` is a set of goals, so the news defines a weighted hypergraph on the 17 goals (Battiston et al. 2020). The bundled `hs` table keeps every goal set that appears in at least 1000 articles worldwide (100 in the regions): 3 661 sets covering 96.5% of all articles. Supports computed from it are therefore slight underestimates; exact single-goal and pair counts come from the `cm` and `pc` tables.

Articles touch many goals at once. Only 13.7% mention a single goal and about half mention five or more (Figure 9.1, left). The most frequent set is SDG 16 alone (5.8 million articles), the second is $\{9,11,12,16,17\}$ (5.5 million). No single topic maps to that set: it is produced by two topics that are almost always tagged together, *Information and Communication Technologies* (goals 9, 11, 12) and *Digital Government* (9, 16, 17). Frequent hyperedges, like strong network edges, can reflect co-tagging in the taxonomy rather than editorial combinations (Chapter 10).

## Closed itemsets

A set of goals is frequent if the share of articles containing it exceeds a threshold, and closed if no superset has the same support (Pasquier et al. 1999). Closed itemsets summarise frequent combinations without redundancy; this was the approach of our frequent-itemset study of climate news. `hypergraph.supports` and `hypergraph.closed` compute them from the weighted sets. With a 5% threshold there are 481 closed itemsets of up to four goals; the largest triples and quadruples all combine industry, cities, consumption, institutions and partnerships, such as $\{9,11,16\}$ (28% of articles) and $\{9,11,16,17\}$ (25%).

## Do triples compose from pairs?

If goal pairs combined independently into triples, the support of a triple would follow from its pairs. The Kirkwood superposition approximation (Kirkwood 1935) gives the prediction $\hat p_{abc}=p_{ab}p_{ac}p_{bc}/(p_a p_b p_c)$; `hypergraph.higher_order_gain` returns the ratio of the observed to the predicted support. For the water--energy--climate triple $\{6,7,13\}$ the ratio is 0.49: articles discussing all three goals are half as frequent as the three pairwise links would suggest (Figure 9.1, right). The same holds for water--climate--oceans $\{6,13,14\}$ (0.55), more weakly for food--water--climate $\{2,6,13\}$ (0.79), while food--water--energy $\{2,6,7\}$ composes almost exactly as predicted (0.99). In other words, the news discusses the nexus mostly in pairs: water with climate, energy with climate, but rarely all three in the same article. A pairwise network would present the nexus as more integrated than the coverage is.

<figure id="fig:hyper">
<img src="../_static/figures/fig_hypergraph.png" />
<figcaption><strong>Figure 9.1.</strong> Left: number of goals per article. Right: observed support of goal triples divided by the support predicted from their pairs (Kirkwood approximation); values below one indicate that the triple appears less often than its pairwise links suggest.</figcaption>
</figure>

> **Method summary: hypergraph view**
>
> 1.  Treat each distinct goal set as a hyperedge weighted by its article count.
>
> 2.  Report the coverage of the retained sets and the distribution of set sizes.
>
> 3.  Mine frequent and closed itemsets with weighted support.
>
> 4.  Compare observed triple supports with the pairwise (Kirkwood) prediction.

Battiston, Federico, Giulia Cencetti, Iacopo Iacopini, Vito Latora, Maxime Lucas, Alice Patania, Jean-Gabriel Young, and Giovanni Petri. 2020. "Networks Beyond Pairwise Interactions: Structure and Dynamics." *Physics Reports* 874: 1–92. <https://doi.org/10.1016/j.physrep.2020.05.004>.

Kirkwood, John G. 1935. "Statistical Mechanics of Fluid Mixtures." *The Journal of Chemical Physics* 3 (5): 300–313. <https://doi.org/10.1063/1.1749657>.

Pasquier, Nicolas, Yves Bastide, Rafik Taouil, and Lotfi Lakhal. 1999. "Discovering Frequent Closed Itemsets for Association Rules." In *Database Theory -- ICDT'99*, 1540:398–416. Lecture Notes in Computer Science. Springer. <https://doi.org/10.1007/3-540-49257-7_25>.
