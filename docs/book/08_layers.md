# Countries and layers

> *Countries differ in which goals their news emphasises and in whom they are discussed with. This chapter measures over-representation of goals in news about Hungary, the V4 and the EU, finds the countries with the most similar profiles, and treats the goal-specific co-mention networks as layers of a multiplex network.*

## Relative attention

The goal profile of a unit is the vector of shares $s_{u,g}=n_{u,g}/n_u$. To compare units of very different size we use a Balassa-type index (Balassa 1965), the relative attention $\mathrm{RAI}_{u,g}=s_{u,g}/s_{\mathrm{world},g}$: values above one mean that goal $g$ is over-represented in news about unit $u$.

In news mentioning Hungary, energy is the most over-represented goal (RAI 1.46), followed by partnerships (1.27) and climate action (1.18), while gender equality (0.65), health (0.69), food (0.74) and water (0.83) are under-represented (Figure 8.1). The V4 shares the energy and climate emphasis in weaker form (1.24 and 1.17), and the EU27 profile stays within $\pm 11\%$ of the world's for every goal. Measured by the centred cosine similarity of goal profiles, the countries whose news looks most like Hungary's are Russia (0.92), Ukraine (0.90), Belarus (0.88), Azerbaijan (0.86) and Armenia (0.85), with Estonia, Latvia and Poland next. The similarity concerns the composition of coverage, which in this period is shaped strongly by energy supply and regional security, not the countries' development outcomes.

<figure id="fig:rai">
<img src="../_static/figures/fig_rai.png" />
<figcaption><strong>Figure 8.1.</strong> Relative attention (log<span class="math inline"><sub>2</sub></span> scale) of each goal in news mentioning Hungary, the V4 and the EU27, relative to all SDG-coded news, twelve complete months.</figcaption>
</figure>

## Goal layers of the country network

Two countries are linked in a layer when articles on that goal mention both. The bundled `ce` table provides one layer for all SDG-coded news and one each for SDG 2, 6, 7 and 13, with 5 000–7 000 links among about 220 countries per layer. Following our earlier multilayer analysis of SDG indicators (Sebestyén et al. 2019b, 2019a) and the multiplex measures of Battiston, Nicosia, and Latora (2014), `multilayer` offers two summaries. The overlap of the 200 strongest links of two layers (Jaccard index) shows how far goals share their geography of news (Figure 8.2). Energy and climate are nearly the same network (0.90); food and water differ most (0.69). The multiplex participation coefficient

$$
P_i=\frac{M}{M-1}\left(1-\sum_{\alpha=1}^{M}\left(s_i^{\alpha}/o_i\right)^2\right),
$$

with $s_i^{\alpha}$ the strength of country $i$ in layer $\alpha$ and $o_i$ its total strength, is close to one when a country's links are spread evenly over the layers. Hungary's value across the four goal layers is 0.97; values close to one are typical, so differences between countries are small and the coefficient is more informative for lenses with more heterogeneous layers.

<figure id="fig:overlap">
<img src="../_static/figures/fig_layer_overlap.png" />
<figcaption><strong>Figure 8.2.</strong> Overlap of the strongest country links between goal layers.</figcaption>
</figure>

> **Method summary: country comparison**
>
> 1.  Build goal profiles of units with enough articles (here at least 50 000).
>
> 2.  Divide by the world profile to obtain relative attention; plot on a log scale.
>
> 3.  Compare profiles with centred cosine similarity; build $k$-nearest-neighbour graphs if needed.
>
> 4.  Treat goal-specific co-mention networks as layers; report overlap and participation.

Balassa, Bela. 1965. "Trade Liberalisation and 'Revealed' Comparative Advantage." *The Manchester School* 33 (2): 99–123. <https://doi.org/10.1111/j.1467-9957.1965.tb00050.x>.

Battiston, Federico, Vincenzo Nicosia, and Vito Latora. 2014. "Structural Measures for Multiplex Networks." *Physical Review E* 89 (3): 032804. <https://doi.org/10.1103/PhysRevE.89.032804>.

Sebestyén, Viktor, Miklós Bulla, Ákos Rédey, and János Abonyi. 2019a. "Data-Driven Multilayer Complex Networks of Sustainable Development Goals." *Data in Brief* 25: 104049. <https://doi.org/10.1016/j.dib.2019.104049>.

---------. 2019b. "Network Model-Based Analysis of the Goals, Targets and Indicators of Sustainable Development for Strategic Environmental Assessment." *Journal of Environmental Management* 238: 126–35. <https://doi.org/10.1016/j.jenvman.2019.02.096>.
