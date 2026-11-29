# Lenses: from thousands of themes to a few goals

> *A lens maps GKG themes to a small set of analytical groups. This chapter describes the SDG lens, explains why one topic belonging to several goals creates spurious links, and shows how `gkgnet` encodes each article as a bitmask so that these links can be separated from content.*

## The World Bank taxonomy and the SDG mapping

GDELT tags articles with several thousand themes, among them the topics of the World Bank taxonomy. In 2021 experts assigned 1120 of these topics to the goals they concern (Honti et al. 2021a, 2021b). After removing duplicated rows the mapping has 1601 topic--goal pairs. 811 topics belong to a single goal, 203 to two, 64 to three and 42 to four to six goals. The goals differ in breadth: SDG 8 collects 185 topics and SDG 5 only 39. Shares of articles must therefore be compared across time and places for the same goal, not across goals: the fact that two thirds of SDG-coded news touches SDG 16 reflects how broadly governance, justice and conflict topics are tagged as much as editorial attention.

## The lens abstraction

A lens consists of a theme prefix (`WB_` for World Bank topics), a set of codes and the group or groups of each code. The SDG lens is bundled; others are built from a dictionary:

    from gkgnet import custom_lens
    energy = custom_lens("energy", {
        "renewables": [525, 528, 529, 527],   # Renewable Energy, Solar,
                                              # Wind, Hydropower
        "grids":      [510, 517, 522, 524],   # transmission, markets,
                                              # (off-)grid electrification
        "efficiency": [533, 537, 538]})

Lenses can also use GDELT's own themes (for example `ENV_SOLAR`); the SQL then matches whole theme labels instead of numeric ids. Up to 62 groups fit into the encoding described next.

## Mapping-induced co-occurrence

Suppose an article is tagged with `WB_3199` (*Hydrological Event*), which the mapping assigns to SDG 6 and SDG 7, and with `WB_573` (*Climate Risk Management*), assigned to SDG 13. Counting goal pairs naively, the article links 6–7, 6–13 and 7–13. The last two reflect content: a hydrological event discussed together with climate risk. The link 6–7 does not; it exists because one topic was given two goals. We call such co-occurrence *mapping-induced*.

Formally, for an article with lens codes $K$ and code--goal sets $G(c)$, let $s_g = |\{c\in K: g\in
G(c)\}|$ be the number of codes that explain goal $g$. Goals $g$ and $h$ co-occur in the article if $s_g,s_h\ge 1$. The co-occurrence is mapping-induced when $s_g=s_h=1$ and the single code explaining $g$ also explains $h$. All other co-occurrences are *content-supported*. Each pair statistic in `gkgnet` is available in both versions: $n$ counts every co-occurrence, $n_{\mathrm{sup}}$ only the content-supported ones.

<figure id="fig:bitmask">
<img src="../_static/figures/tikz_bitmask.png" />
<figcaption><strong>Figure 3.1.</strong> Bitmask encoding of an article. The goals of each code are OR-ed into <code>sm</code>; the goals explained by a single code form <code>uu</code> masks. A pair inside one <code>uu</code> mask is mapping-induced.</figcaption>
</figure>

## Bitmask encoding

Each code $c$ has a goal mask $m_c=\sum_{g\in G(c)}2^{g-1}$. For an article, `gkgnet` stores

$$
\begin{aligned}
\mathtt{sm} &= \textstyle\bigvee_{c\in K} m_c &&\text{(goals touched)},\\
\mathtt{tw} &= \textstyle\bigvee_{c<c'} (m_c \wedge m_{c'}) &&\text{(goals explained at least twice)},\\
\mathtt{uu} &= \{\, m_c \wedge (\mathtt{sm}\wedge\neg\mathtt{tw}) : \text{popcount}\ge 2 \,\}.
\end{aligned}
$$

The masks in `uu` are disjoint, and a pair $(g,h)$ is mapping-induced exactly when both bits lie in one of them. The encoding has three practical advantages. It needs one 64-bit integer per article plus a usually empty array, so the compact table stays small. All later statistics become bit operations, independent of the number of codes. And because articles can be grouped by their mask before any expansion, aggregation cost no longer grows with the number of goals (Chapter 5).

> **Method summary: lens encoding of an article**
>
> 1.  Extract the distinct lens codes $K$ of the article from `Themes`.
>
> 2.  Look up the goal mask $m_c$ of every code (a dense array indexed by code).
>
> 3.  Compute `sm` (OR of masks) and `tw` (OR of pairwise ANDs).
>
> 4.  Single-explained goals are `sm` AND NOT `tw`; keep each $m_c$ restricted to them if it has at least two bits: these are the `uu` masks.
>
> 5.  A goal pair is content-supported unless both of its bits fall into one `uu` mask.

In the bundled data 31.2 million of the 79.9 million articles (39%) carry at least one `uu` mask, yet only 4.6% of all pair co-occurrences are mapping-induced, because most articles mention several topics. The effect is concentrated on a few pairs, which is why it matters (Chapter 7).

Honti, Gergely, Tímea Czvetkó, Viktor Sebestyén, and János Abonyi. 2021a. "Data Describing the Relationship Between World News and Sustainable Development Goals." *Data in Brief* 36: 106978. <https://doi.org/10.1016/j.dib.2021.106978>.

---------. 2021b. "Data Describing the Relationship Between World News and Sustainable Development Goals (Dataset, Version 1)." Mendeley Data. <https://doi.org/10.17632/xjzztkh7gt.1>.
