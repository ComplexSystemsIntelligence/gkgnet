> Interlinkages between lens groups (SDG-SDG) measured by news co-occurrence. Two goals are interlinked in the news when articles mention them together more often than their individual frequencies would suggest.

Source: https://complexsystemsintelligence.github.io/gkgnet/api/interlink.html

# Interlinkages

Interlinkages between lens groups (SDG-SDG) measured by news co-occurrence.

Two goals are *interlinked in the news* when articles mention them together more often than their individual frequencies would suggest. With `N` articles, `n_a` and `n_b` articles mentioning goal `a` or `b` and `n_ab` mentioning both, the classical association measures are

- lift (association strength) `L=n_abN/(n_an_b)`, with `L=1` under independence,

- pointwise mutual information `PMI=logL`, and its normalised form `NPMI=PMI/(-log(n_ab/N))` in `[-1,1]` (Bouma 2009),

- Jaccard `n_ab/(n_a+n_b-n_ab)`,

- the log-likelihood ratio `G2` of the 2x2 contingency table (Dunning 1993) for significance.

Because one World Bank topic may be mapped to several goals, part of the raw co-occurrence is created by the mapping itself. `n_supported` excludes articles in which the two goals are linked only through a single shared topic, and every measure is available in a `_sup` variant.

Association measures of goal pairs from raw and content-supported co-occurrence; contrasts and emerging pairs.

## Functions

| [`pair_table`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.pair_table.html#gkgnet.interlink.pair_table)(pairs, monthly[, region, months]) | Association measures for every SDG pair in `region`over `months`(default: all). |
|---|---|
| [`matrix`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.matrix.html#gkgnet.interlink.matrix)(table[, value, groups, diagonal]) | Symmetric group x group matrix of one column of [`pair_table()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.pair_table.html#gkgnet.interlink.pair_table). |
| [`emerging`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.emerging.html#gkgnet.interlink.emerging)(pairs, monthly, month[, baseline, ...]) | Pairs whose co-occurrence rate in `month` departs from a baseline period. |
| [`contrast`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.contrast.html#gkgnet.interlink.contrast)(pairs, monthly, region_a, region_b) | Difference of an association measure between two regions (e.g. HU vs EU27). |
| [`g2`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.g2.html#gkgnet.interlink.g2)(n11, n1_, n_1, N) | Dunning's log-likelihood ratio for 2x2 tables (vectorised). |
| [`all_pairs`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.all_pairs.html#gkgnet.interlink.all_pairs)([groups]) | All unordered pairs of `groups` (136 pairs for the 17 goals). |
