# Interlinkages between the goals

> *Which goals does the news discuss together? This chapter defines association measures for goal pairs, shows how much of the raw co-occurrence the mapping itself produces, maps the content-supported interlinkages of the world and of Hungary, and finds the pairs whose co-occurrence changed during the summer of 2026.*

## Measuring association

For a region and period let $N$ be the number of SDG-coded articles, $n_a$ and $n_b$ the numbers mentioning goals $a$ and $b$, and $n_{ab}$ the number mentioning both. Under independence one expects $E_{ab}=n_a n_b/N$ joint mentions. The lift, or association strength (van Eck and Waltman 2009), $L_{ab}=n_{ab}/E_{ab}$, is one under independence. Its logarithm is the pointwise mutual information, and the normalised version

$$
\mathrm{NPMI}_{ab}=\frac{\log L_{ab}}{-\log(n_{ab}/N)}\in[-1,1]
$$

removes the dependence on frequency (Bouma 2009). The log-likelihood ratio $G^2$ of the $2\times2$ table measures significance (Dunning 1993). With tens of millions of articles almost every deviation is significant, so effect sizes (NPMI, lift) carry the interpretation. `interlink.pair_table` computes all of these, each also from $n_{\mathrm{sup}}$, the content-supported co-occurrence of Chapter 3.

## How much of the co-occurrence does the mapping create?

Across all pairs, 4.6% of the co-occurrences in the twelve complete months are mapping-induced. The share is very uneven (Figure 7.1): 45% for water and energy (SDG 6–7), 42% for poverty and inequality (1–10), 41% for climate and oceans (13–14), 39% for energy and oceans (7–14). The raw lift of the water--energy pair, 2.58, falls to 1.43 when only content-supported articles are counted (Figure 7.2). The ranking of pairs changes accordingly: peace--partnerships (16–17) ranks 21st of 136 pairs by raw NPMI and 129th after the correction. Rankings are robust overall (Spearman 0.94), but individual links that matter for nexus questions are not.

<figure id="fig:induced">
<img src="../_static/figures/fig_induced.png" />
<figcaption><strong>Figure 7.1.</strong> Share of the co-occurrence of each goal pair produced by a single World Bank topic mapped to both goals; the twelve pairs with the largest share.</figcaption>
</figure>

<figure id="fig:liftscatter">
<img src="../_static/figures/fig_lift_scatter.png" />
<figcaption><strong>Figure 7.2.</strong> Lift of all 136 goal pairs from all co-occurrences and from content-supported ones only. Points below the diagonal lose association when mapping-induced links are removed.</figcaption>
</figure>

## The interlinkage map

Figure 7.3 shows the content-supported NPMI of all pairs worldwide. The strongest link is food and health (2–3, NPMI 0.80), followed by energy and climate (7–13, 0.64), industry and consumption (9–12, 0.60), consumption and partnerships (12–17, 0.51) and industry and partnerships (9–17, 0.50). A cluster of environmental goals is visible around life on land (SDG 15), which is linked to food, water, energy, climate and oceans with NPMI between 0.34 and 0.39. The weakest associations are slightly negative, for example gender equality and water (5–6) or health and industry (3–9).

<figure id="fig:npmi">
<img src="../_static/figures/fig_npmi_matrix.png" />
<figcaption><strong>Figure 7.3.</strong> Normalised PMI of goal pairs from content-supported co-occurrence, worldwide, twelve complete months.</figcaption>
</figure>

## The nexus in the world and in Hungary

Within the nexus, energy--climate is by far the strongest link worldwide (NPMI 0.64), followed by water--climate (0.31), food--climate (0.15), food--water (0.12) and water--energy (0.11), while food and energy are practically independent (0.01). The values for the EU27 and the V4 are close to the world's. In Hungarian news the energy--climate link is stronger (0.71 against 0.61 in the EU27) and so is food--water (0.19 against 0.12), whereas the water--climate link is weaker (0.24 against 0.30). Figure 7.4 compares the full networks. Pairs with the largest positive difference between Hungary and the EU27 include health--land (3–15) and food--land (2–15); the largest negative differences all involve energy (7–15, 7–8, 7–17).

<figure id="fig:networks">
<img src="../_static/figures/fig_networks_world_hu.png" />
<figcaption><strong>Figure 7.4.</strong> Goal networks of content-supported NPMI <span class="math inline"> ≥ 0.15</span>, worldwide and for news mentioning Hungary. Node size: share of articles mentioning the goal.</figcaption>
</figure>

## Emerging pairs

`interlink.emerging` compares the rate at which a pair appears in one month with a baseline period, using a two-proportion test and the log rate ratio. Against November 2025 -- May 2026, the pairs that grew most in July and August 2026 all involve water: water--oceans (6–14) by 33–38%, water--land (6–15) by 32–33%, water--climate (6–13) by 28–30% and water--cities (6–11) by 26–29% (Figure 7.5). The summer rise of water news seen in Chapter 6 was therefore not isolated: water became more strongly connected to the environmental goals and to cities. In November 2026 the fastest-growing pairs involved education (SDG 4 with 8, 16 and 17).

<figure id="fig:emerging">
<img src="../_static/figures/fig_emerging_summer.png" />
<figcaption><strong>Figure 7.5.</strong> Pairs with the largest increase of the content-supported co-occurrence rate in July and August 2026 relative to November 2025 – May 2026, worldwide.</figcaption>
</figure>

> **Method summary: goal interlinkages**
>
> 1.  Sum $n$ and $n_{\mathrm{sup}}$ of each pair and the goal marginals over the chosen months.
>
> 2.  Compute lift, NPMI and $G^2$ from $n_{\mathrm{sup}}$; report the mapping-induced share.
>
> 3.  Compare regions by differences of NPMI; compare periods by rate ratios.
>
> 4.  Interpret effect sizes; with millions of articles significance is nearly automatic.

Bouma, Gerlof. 2009. "Normalized (Pointwise) Mutual Information in Collocation Extraction." In *Proceedings of the Biennial GSCL Conference*, 31–40.

Dunning, Ted. 1993. "Accurate Methods for the Statistics of Surprise and Coincidence." *Computational Linguistics* 19 (1): 61–74.

van Eck, Nees Jan, and Ludo Waltman. 2009. "How to Normalize Cooccurrence Data? An Analysis of Some Well-Known Similarity Measures." *Journal of the American Society for Information Science and Technology* 60 (8): 1635–51. <https://doi.org/10.1002/asi.21075>.
