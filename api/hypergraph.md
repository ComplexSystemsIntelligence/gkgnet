> Hypergraph view of goal combinations. An article that mentions goals {2, 6, 13} is a hyperedge on the goal set, not three separate pairwise links.

Source: https://complexsystemsintelligence.github.io/gkgnet/api/hypergraph.html

# Hypergraphs

Hypergraph view of goal combinations.

An article that mentions goals {2, 6, 13} is a hyperedge on the goal set, not three separate pairwise links. The weighted hyperedges of [`gkgnet.datasets.sdg_sets()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.sdg_sets.html#gkgnet.datasets.sdg_sets) therefore keep the higher-order structure that a pairwise network flattens (Battiston et al. 2020, Phys. Rep. 874:1-92). Frequent and closed itemsets (Pasquier et al. 1999) summarise which combinations carry the news without redundancy; this is the approach of our frequent-itemset hypergraph study of climate news.

Note on completeness: the bundled set table keeps sets with at least 1000 articles worldwide (100 in the regions). Supports computed from it are therefore lower bounds; [`coverage()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.hypergraph.coverage.html#gkgnet.hypergraph.coverage) reports the share of articles represented. Exact supports of single goals and pairs come from [`gkgnet.datasets.monthly()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.monthly.html#gkgnet.datasets.monthly) and [`gkgnet.datasets.sdg_pairs()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.sdg_pairs.html#gkgnet.datasets.sdg_pairs), or compute everything from article-level data with [`gkgnet.local`](https://complexsystemsintelligence.github.io/gkgnet/api/local.html#module-gkgnet.local).

Goal sets as weighted hyperedges, supports, closed itemsets, higher-order gain.

## Functions

| [`from_sets`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.hypergraph.from_sets.html#gkgnet.hypergraph.from_sets)(sets[, region]) | Weighted hyperedges of one region: columns `sdgs,size,n,tone`, largest first. |
|---|---|
| [`coverage`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.hypergraph.coverage.html#gkgnet.hypergraph.coverage)(sets, total[, region]) | Share of `total` articles represented by the retained goal sets of `region`. |
| [`incidence`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.hypergraph.incidence.html#gkgnet.hypergraph.incidence)(hyper[, groups]) | Hyperedge x goal 0/1 matrix (rows in the order of `hyper`). |
| [`supports`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.hypergraph.supports.html#gkgnet.hypergraph.supports)(hyper[, max_size, min_support, groups]) | Weighted support of every itemset up to `max_size` (share of articles in `hyper`). |
| [`closed`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.hypergraph.closed.html#gkgnet.hypergraph.closed)(sup[, tol]) | Closed itemsets: no proper superset has the same support. |
| [`size_distribution`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.hypergraph.size_distribution.html#gkgnet.hypergraph.size_distribution)(hyper) | Share of articles by the number of goals they mention (hyperedge size). |
| [`clique_expansion`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.hypergraph.clique_expansion.html#gkgnet.hypergraph.clique_expansion)(hyper) | Pairwise projection: edge weight = articles whose set contains both goals. |
| [`higher_order_gain`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.hypergraph.higher_order_gain.html#gkgnet.hypergraph.higher_order_gain)(hyper, triple) | Observed support of a triple / the support predicted from its pairs (Kirkwood approximation). |
