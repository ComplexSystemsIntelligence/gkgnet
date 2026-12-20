# 7 Interlinkages between the goals

> Which goals does the news discuss together? This chapter defines association measures for goal pairs, shows how much of the raw co-occurrence the mapping itself produces and how removing it changes the picture, maps the…

Source: https://complexsystemsintelligence.github.io/gkgnet/book/07-interlinkages-between-the-goals.html

## Chapter 7
Interlinkages between the goals

Which goals does the news discuss together? This chapter defines association measures for goal pairs, shows how much of the raw co-occurrence the mapping itself produces and how removing it changes the picture, maps the content-supported interlinkages of the world and compares them with Hungary and the European Union, and finds the pairs whose co-occurrence rose during the summer of 2026.

### 7.1 Measuring association

For a region and a period let N be the number of SDG-coded articles, na and nb the numbers mentioning goals a and b, and nab the number mentioning both (fig. [7.1]). Under independence one expects Eab=nanb∕N joint mentions. The lift, also called association strength [[25]],

| Lab=nabEab=nabNnanb, | (7.1) |
|---|---|

is one under independence. Its logarithm is the pointwise mutual information, and the normalised version

| NPMIab=log⁡Lab−log⁡(nab∕N)∈[−1,1] | (7.2) |
|---|---|

is 1 when the two goals always appear together, 0 under independence and tends to −1 when they never do; unlike the lift it does not grow without bound for rare pairs [[26]]. The Jaccard index nab∕(na+nb−nab) measures overlap, and the log-likelihood ratio G2 of the 2×2 table measures significance [[27]]. With tens of millions of articles almost every deviation is significant, so effect sizes – NPMI and lift – carry the interpretation. interlink.pair_table computes all of these, each also from nsupab, the content-supported co-occurrence of section [3.3](https://complexsystemsintelligence.github.io/gkgnet/book/03-lenses-from-thousands-of-themes.html#mappinginduced-cooccurrence).

![Figure 7.1](https://complexsystemsintelligence.github.io/gkgnet/book/main_web13x.svg)

Figure 7.1. The2×2contingency table of a goal pair amongNarticles. Association measures compare the joint count with its expectation under independence.

![Algorithm\special {t4ht^+}](https://complexsystemsintelligence.github.io/gkgnet/book/main_web14x.svg)

### 7.2 How much of the co-occurrence does the mapping create?

Across all pairs, 4.6 % of the co-occurrences in the twelve complete months are mapping-induced. The share is very uneven (fig. [7.2]): 45 % for water and energy (SDG 6–7), 42 % for poverty and inequality (1–10), 41 % for climate and oceans (13–14) and 39 % for energy and oceans (7–14). The raw lift of the water–energy pair, 2.58, falls to 1.43 when only content-supported articles are counted (fig. [7.3]).

```
t = interlink.pair_table(pairs, monthly, region="WORLD", months=months)
print(f"mapping-induced share of all co-occurrence: {1 - t.n_supported.sum() / t.n.sum():.1%}")
print(t.sort_values("induced_share", ascending=False)
       .head(4)[["sdg_a", "sdg_b", "induced_share", "lift", "lift_sup"]].round(2))

```

![Figure 7.2](https://complexsystemsintelligence.github.io/gkgnet/book/figures/04_interlinks/plot_01_mapping_induced_1.png)

Figure 7.2. Share of the co-occurrence of each goal pair produced by a single World Bank topic mapped to both goals; the twelve pairs with the largest share, worldwide, twelve months. Produced by examples/04_interlinks/plot_01_mapping_induced.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/04_interlinks/plot_01_mapping_induced.ipynb)[Example `plot_01_mapping_induced.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/04_interlinks/plot_01_mapping_induced.html)

The ranking of the pairs changes accordingly (fig. [7.4]). Rankings by raw and by content-supported NPMI agree overall (Spearman correlation 0.94), but individual links move far: peace–partnerships (16–17) ranks 21st of 136 pairs by raw NPMI and 129th after the correction, its content-supported NPMI being slightly negative. Rankings are robust; individual links that matter for nexus questions are not.

![Figure 7.3](https://complexsystemsintelligence.github.io/gkgnet/book/figures/04_interlinks/plot_01_mapping_induced_2.png)

Figure 7.3. Lift of all 136 goal pairs from all co-occurrences and from content-supported ones only. Points below the diagonal lose association when mapping-induced links are removed. Produced by examples/04_interlinks/plot_01_mapping_induced.py.

![Figure 7.4](https://complexsystemsintelligence.github.io/gkgnet/book/figures/04_interlinks/plot_01_mapping_induced_3.png)

Figure 7.4. Rank of the 136 pairs by raw and by content-supported NPMI; pairs that move more than 30 places in vermilion. Produced by examples/04_interlinks/plot_01_mapping_induced.py.

### 7.3 The interlinkage map

Figure [7.5] shows the content-supported NPMI of all pairs worldwide. The strongest link is food and health (2–3, NPMI 0.80), followed by energy and climate (7–13, 0.64), industry and consumption (9–12, 0.59), consumption and partnerships (12–17, 0.51) and industry and partnerships (9–17, 0.50). A cluster of environmental goals forms around life on land (SDG 15), which is linked to food, water, climate, oceans and energy with NPMI between 0.34 and 0.39. The weakest associations are slightly negative, such as gender equality and water (5–6, −0.07) or health and industry (3–9, −0.05).

```
t = interlink.pair_table(pairs, monthly, "WORLD", months)
M = interlink.matrix(t, "npmi_sup")
print(t.nlargest(5, "npmi_sup")[["sdg_a", "sdg_b", "npmi_sup"]].round(2).to_string(index=False))

```

![Figure 7.5](https://complexsystemsintelligence.github.io/gkgnet/book/figures/04_interlinks/plot_02_npmi_map_1.png)

Figure 7.5. Normalised PMI of goal pairs from content-supported co-occurrence, worldwide, twelve complete months. Produced by examples/04_interlinks/plot_02_npmi_map.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/04_interlinks/plot_02_npmi_map.ipynb)[Example `plot_02_npmi_map.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/04_interlinks/plot_02_npmi_map.html)

The choice of the measure matters less than the correction (fig. [7.6]). Lift, NPMI and the signed G2 rank the pairs almost identically (Spearman correlations 0.91–0.98); Jaccard favours pairs of frequent goals and agrees least with the others (0.46–0.67). NPMI is the default of the package because it is bounded and comparable between regions of very different size.

![Figure 7.6](https://complexsystemsintelligence.github.io/gkgnet/book/figures/04_interlinks/plot_02_npmi_map_2.png)

Figure 7.6. Spearman correlations of the rankings of the 136 pairs by four association measures, content-supported, worldwide. Produced by examples/04_interlinks/plot_02_npmi_map.py.

### 7.4 The nexus in the world and in Hungary

Within the nexus, energy–climate is by far the strongest link worldwide (NPMI 0.64), followed by water–climate (0.31), food–climate (0.14), food–water (0.12) and water–energy (0.11), while food and energy are practically independent (0.01). The values for the EU27 and the V4 are close to the world’s. In Hungarian news the energy–climate link is stronger (0.71 against 0.61 in the EU27), and so is food–water (0.19 against 0.12), whereas the water–climate link is weaker (0.24 against 0.30). Figure [7.7] compares the full networks.

```
nexus = [(2, 6), (2, 7), (2, 13), (6, 7), (6, 13), (7, 13)]
for region in ["WORLD", "EU27", "V4", "HU"]:
    t = interlink.pair_table(pairs, monthly, region, months).set_index(["sdg_a", "sdg_b"])
    print(region.ljust(5), " ".join(f"{a}-{b}:{t.loc[(a, b), ’npmi_sup’]:.2f}" for a, b in nexus))

```

![Figure 7.7](https://complexsystemsintelligence.github.io/gkgnet/book/figures/04_interlinks/plot_03_world_and_hungary_1.png)

Figure 7.7. Goal networks of content-supported NPMI≥0.15, worldwide and for news mentioning Hungary. Node size: share of articles mentioning the goal. Produced by examples/04_interlinks/plot_03_world_and_hungary.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/04_interlinks/plot_03_world_and_hungary.ipynb)[Example `plot_03_world_and_hungary.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/04_interlinks/plot_03_world_and_hungary.html)

interlink.contrast lists the pairs whose association differs most between two regions (fig. [7.8]). Against the EU27, Hungarian news links land with health (3–15) and with food (2–15) more strongly, and industry with consumption (9–12) and energy with climate (7–13). Most of the largest negative differences involve energy – with land (7–15), work (7–8), partnerships (7–17) and consumption (7–12) – together with climate and land (13–15): in Hungarian news energy is tied more closely to climate and less to land, work, partnerships and consumption.

```
ct = interlink.contrast(pairs, monthly, "HU", "EU27", months)

```

![Figure 7.8](https://complexsystemsintelligence.github.io/gkgnet/book/figures/04_interlinks/plot_03_world_and_hungary_2.png)

Figure 7.8. Pairs with the largest positive (blue) and negative (vermilion) differences of content-supported NPMI between Hungary and the EU27. Produced by examples/04_interlinks/plot_03_world_and_hungary.py.

A network drawn at one threshold hides how quickly the picture changes around it. At NPMI ≥0.15 the four regions have 22–28 links, at 0.10 about 40 in the world, the EU27 and the V4 but 53 in Hungary; above 0.2 the regions are indistinguishable (fig. [7.9]). Comparisons of network density between regions therefore need the whole curve, not one threshold.

![Figure 7.9](https://complexsystemsintelligence.github.io/gkgnet/book/figures/04_interlinks/plot_03_world_and_hungary_3.png)

Figure 7.9. Number of goal pairs above an NPMI threshold in each region. Produced by examples/04_interlinks/plot_03_world_and_hungary.py.

### 7.5 Emerging pairs

Which pairs gained attention in a given month? interlink.emerging compares the rate rab=nsupab∕N at which a pair appears in one month with its rate rab0 in a baseline period, using the log rate ratio log⁡(rab∕rab0) as effect size and the two-proportion statistic

| zab=rab−rab0r¯ab(1−r¯ab)(1∕N+1∕N0), | (7.3) |
|---|---|

with the pooled rate r¯ab, for ranking (algorithm [7.2]).

![Algorithm\special {t4ht^+}](https://complexsystemsintelligence.github.io/gkgnet/book/main_web15x.svg)

Against November 2025 – May 2026, the pairs that grew most in July and August 2026 all involve water (fig. [7.10]): water–oceans (6–14) by 33–37 %, water–land (6–15) by 32–33 %, water–climate (6–13) by 28–30 % and water–cities (6–11) by 26–29 %. The summer rise of water news seen in chapter [6](https://complexsystemsintelligence.github.io/gkgnet/book/06-attention-over-time.html#attention-over-time) was therefore not isolated: water became more strongly connected to the environmental goals and to cities. The month-by-month view shows the rise beginning in June and fading by October (fig. [7.11]). In November 2026 the fastest-growing pairs against the same baseline involve education (SDG 4 with 8, 16 and 17).

```
fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0), sharex=True)
for ax, month in zip(axes, ["2026-07", "2026-08"]):
    e = interlink.emerging(pairs, monthly, month, baseline=baseline)
    print(month, e.head(3)[["sdg_a", "sdg_b", "log_ratio", "z"]].round(2).to_dict("records"))
    viz.plot_emerging(e, top=10, ax=ax, title=f"{month} against Nov 2025 – May 2026")
fig.tight_layout()

```

![Figure 7.10](https://complexsystemsintelligence.github.io/gkgnet/book/figures/04_interlinks/plot_04_emerging_pairs_1.png)

Figure 7.10.Pairs with the largest increase of the content-supported co-occurrence rate in July and August 2026 relative to November 2025 – May 2026, worldwide. Produced by examples/04_interlinks/plot_04_emerging_pairs.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/04_interlinks/plot_04_emerging_pairs.ipynb)[Example `plot_04_emerging_pairs.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/04_interlinks/plot_04_emerging_pairs.html)

![Figure 7.11](https://complexsystemsintelligence.github.io/gkgnet/book/figures/04_interlinks/plot_04_emerging_pairs_2.png)

Figure 7.11. Change of the co-occurrence rate of four water pairs in every month against November 2025 – May 2026. Produced by examples/04_interlinks/plot_04_emerging_pairs.py.

In a nutshell: Goal interlinkages

Sum n and nsup of each pair and the goal marginals over the chosen months; compute lift, NPMI, Jaccard and G2 from both and report the mapping-induced share. Up to 45 % of the co-occurrence of single pairs is produced by the mapping, which can move a pair by more than a hundred places in the ranking; use the content-supported measures. Compare regions by differences of NPMI and over a range of thresholds, periods by rate ratios with a two-proportion test; with millions of articles interpret effect sizes, not significance. In gkgnet: interlink.pair_table, matrix, contrast, emerging, g2; viz.plot_matrix, plot_goal_network, plot_contrast, plot_emerging.
