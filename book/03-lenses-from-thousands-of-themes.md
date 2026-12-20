# 3 Lenses: from thousands of themes to a few goals

> A lens maps the themes of the Global Knowledge Graph to a small set of analytical groups.

Source: https://complexsystemsintelligence.github.io/gkgnet/book/03-lenses-from-thousands-of-themes.html

## Chapter 3
Lenses: from thousands of themes to a few goals

A lens maps the themes of the Global Knowledge Graph to a small set of analytical groups. This chapter describes the bundled SDG lens and its structure, defines the lens abstraction of the package, explains why one topic belonging to several goals creates links that no article intended, and shows how gkgnet encodes each article as a bitmask so that these links can be separated from content at no extra cost.

### 3.1 The World Bank taxonomy and the SDG mapping

GDELT tags articles with several thousand themes, among them the topics of the World Bank topical taxonomy. In 2021 experts assigned 1120 of these topics to the goals they concern [[1], [16]]; after duplicated rows are removed the mapping has 1601 topic–goal pairs. 811 topics belong to a single goal, 203 to two, 64 to three and 42 to four to six goals. The goals differ in breadth (fig. [3.1]): decent work and economic growth (SDG 8) collects 185 topics, gender equality (SDG 5) only 39, and for several goals most topics are shared with other goals.

```
lens = sdg_lens()
print(len(lens.codes), "topics,", len(lens.mapping), "topic-goal pairs")
goals_per_topic = collections.Counter(bin(m).count("1") for m in lens.masks.values())
print(sorted(goals_per_topic.items()))       # (number of goals, number of topics)
print(lens.code_labels[3199].strip(), "->", lens.bits(lens.masks[3199]))

```

![Figure 3.1](https://complexsystemsintelligence.github.io/gkgnet/book/figures/01_basics/plot_02_sdg_lens_1.png)

Figure 3.1. Number of World Bank topics of each goal in the SDG lens; coloured: topics of this goal only, grey: topics shared with other goals. Produced by examples/01_basics/plot_02_sdg_lens.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/01_basics/plot_02_sdg_lens.ipynb)[Example `plot_02_sdg_lens.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/01_basics/plot_02_sdg_lens.html)

Breadth and attention are related but far from proportional (fig. [3.2]). The correlation between the logarithm of the number of topics and the share of SDG-coded articles is 0.46: zero hunger (SDG 2) is narrow and frequent, quality education (SDG 4) broad and rare. Shares must therefore be compared across time and places for the same goal, not across goals. That two thirds of SDG-coded news touches SDG 16 reflects how broadly governance, justice and conflict topics are tagged as much as editorial attention.

![Figure 3.2](https://complexsystemsintelligence.github.io/gkgnet/book/figures/01_basics/plot_02_sdg_lens_2.png)

Figure 3.2. Number of topics of each goal against its share of SDG-coded articles over twelve months, worldwide. Produced by examples/01_basics/plot_02_sdg_lens.py.

### 3.2 The lens abstraction

A lens consists of a theme prefix (WB_ for World Bank topics), a set of codes and the group or groups of each code (fig. [3.3]). The SDG lens is bundled; others are built from a dictionary of group names and codes. Lenses can also use GDELT’s own themes, such as ENV_SOLAR; the SQL then matches whole theme labels instead of numeric identifiers. Up to 62 groups fit into the encoding described below, and the same lens object drives the SQL builders, the pandas twin and every analysis.

![Figure 3.3](https://complexsystemsintelligence.github.io/gkgnet/book/main_web4x.svg)

Figure 3.3. A lens selects the themes with its prefix, keeps the codes it maps, and assigns each code to one or more groups. Hydrological Event belongs to both clean water (SDG 6) and energy (SDG 7).

```
energy = custom_lens("energy", {
    "renewables": [525, 528, 529, 527],
    "grids": [510, 517, 522, 524],
    "efficiency": [533, 537, 538],
})
print(energy.groups, [energy.label(g) for g in energy.groups])
print(energy.article([528, 524, 1104]))       # (codes kept, groups touched, induced sets)

```

### 3.3 Mapping-induced co-occurrence

Suppose an article is tagged with WB_3199 (Hydrological Event), which the mapping assigns to SDG 6 and SDG 7, and with WB_573 (Climate Risk Management), assigned to SDG 13. Counting goal pairs naively, the article links 6–7, 6–13 and 7–13. The last two reflect content: a hydrological event discussed together with climate risk. The link 6–7 does not; it exists because one topic was given two goals. We call such co-occurrence mapping-induced.

Definition 3.1 (Mapping-induced and content-supported co-occurrence). Let K be the lens codes of an article and 𝒢(c) the goals of code c. The support of goal g in the article is sg=|{c∈K:g∈𝒢(c)}|, the number of its codes that explain g. Goals g and h co-occur if sg,sh≥1. The co-occurrence is mapping-induced if sg=sh=1 and the single code that explains g also explains h; otherwise it is content-supported.

Every pair statistic of gkgnet is available in both versions: ngh counts all co-occurrences, nsupgh only the content-supported ones. The definition is deliberately conservative. A pair explained by one shared code and by other codes is content-supported, because some part of the article’s content links the two goals independently of the mapping.

### 3.4 Bitmask encoding

Each code c has a goal mask mc=∑g∈𝒢(c)2g−1. For an article, gkgnet stores

sm=∨c∈Kmc,(3.1)tw=∨c<c′(mc∧mc′),(3.2)uu={uc:c∈K,popcount(uc)≥2},uc=mc∧sm∧¬tw,(3.3)

where ∨, ∧ and ¬ act bitwise: sm marks the goals the article touches, tw the goals explained by two or more of its codes, and uu collects the induced sets. The masks in uu are disjoint – a goal explained by a single code belongs to that code’s mask only – and a pair (g,h) is mapping-induced exactly when both bits lie in one of them (fig. [3.4]). Algorithm [3.1] computes the encoding in one pass over the codes; the extraction query of chapter [5](https://complexsystemsintelligence.github.io/gkgnet/book/05-the-pipeline-one-scan-compact.html#the-pipeline-one-scan-compact-tables-verified-aggregates) computes it in SQL, and the package checks that both give identical masks for every article of a real sample.

![Figure 3.4](https://complexsystemsintelligence.github.io/gkgnet/book/main_web5x.svg)

Figure 3.4. Bitmask encoding of an article. The goals of each code are OR-ed intosm; the goals explained by a single code form the masks ofuu. A pair inside one uumask is mapping-induced.

![Algorithm\special {t4ht^+}](https://complexsystemsintelligence.github.io/gkgnet/book/main_web6x.svg)

```
k, sm, uu = lens.article([3199, 573])
print(k, lens.bits(sm), [lens.bits(u) for u in uu])
for a, b in [(6, 7), (6, 13), (7, 13)]:
    print(a, b, "supported" if lens.pair_supported(a, b, uu) else "mapping-induced")

```

The encoding has three practical advantages. It needs one 64-bit integer per article plus a usually empty array, so the compact table stays small. All later statistics become bit operations, independent of the number of codes. And because articles can be grouped by their mask before any expansion, the cost of aggregation no longer grows with the number of goals (section [5.3](https://complexsystemsintelligence.github.io/gkgnet/book/05-the-pipeline-one-scan-compact.html#twostage-aggregation)).

### 3.5 How common are induced links?

In the bundled data 31.2 million of the 79.9 million articles (39 %) carry at least one induced mask, yet only 4.6 % of all pair co-occurrences are mapping-induced, because most articles mention several topics and most goals are then explained more than once. The article sample of one day shows the mechanism (fig. [3.5]): about a third of the articles carry an induced mask whatever their number of codes, but as the number of codes grows the share of induced pairs falls from all pairs of single-code articles to almost none. The effect is concentrated on a few pairs, which is why it matters (section [7.2](https://complexsystemsintelligence.github.io/gkgnet/book/07-interlinkages-between-the-goals.html#how-much-of-the-cooccurrence-does-the-mapping-create)).

```
art = ds.articles()
n_codes = art.k.map(len)
has_uu = art.uu.map(len) > 0
print(len(art), "articles; with an induced set:", f"{has_uu.mean():.1%}")

```

![Figure 3.5](https://complexsystemsintelligence.github.io/gkgnet/book/figures/01_basics/plot_03_bitmask_1.png)

Figure 3.5. Share of articles with an induced set (left) and share of goal pairs that are mapping-induced (right) by the number of lens codes of the article; 23 309 SDG-coded articles of 25 November 2026. Produced by examples/01_basics/plot_03_bitmask.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/01_basics/plot_03_bitmask.ipynb)[Example `plot_03_bitmask.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/01_basics/plot_03_bitmask.html)

In a nutshell: Lens encoding

A lens maps codes of one theme family to at most 62 groups; one code may belong to several groups. An article is encoded by its lens codes K, the mask sm of the goals it touches and the disjoint masks uu of goals explained by one single shared code. A goal pair is content-supported unless both of its bits fall into one uu mask; every pair statistic exists for all co-occurrences (n) and for the content-supported ones (nsup). The encoding is computed in one pass over the codes, in Python and in SQL, and turns every later statistic into bit operations. In gkgnet: Lens, sdg_lens, custom_lens, Lens.article, Lens.pair_supported.
