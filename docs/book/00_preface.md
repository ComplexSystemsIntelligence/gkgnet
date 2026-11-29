# Preface

In 2021 we published a data article and a small set of BigQuery scripts that turned the GDELT Global Knowledge Graph into statistics and networks about the 17 Sustainable Development Goals (Honti et al. 2021; Czvetkó et al. 2021). The idea was simple: the world's online news is tagged every fifteen minutes with themes from the World Bank topical taxonomy, experts can map these themes to the goals, and the resulting counts show which sustainability problems receive attention, where, and together with which other problems.

Five years later the same idea is easier to use and harder to use well. Easier, because the GKG is still updated within the hour and BigQuery can scan a year of it in seconds. Harder, because the scripts were tied to one year, one goal and one set of choices, and because several of those choices turned out to matter more than we had realised: which location types count as a mention of a country, how co-occurrence created by the mapping itself inflates goal-goal links, and how much of a topic network merely reproduces the taxonomy. This book documents `gkgnet`, the Python package that replaces the scripts, and it is also an account of what we learned while rebuilding them.

##### What the package does.

`gkgnet` scans the public GKG table once, keeps for every article only what an analysis needs (date, tone, the codes of a *lens* such as the SDG mapping, and the countries mentioned), and computes all further statistics from that compact table in the user's own BigQuery project. The same computations exist as a pandas implementation, and the two are checked against each other on real data. On top of these tables the package offers interlinkage measures, time-series tools, multilayer country comparison and a hypergraph view of goal combinations.

##### The data in this book.

Every figure and number comes from the data bundled with the package: 79.9 million SDG-coded articles published between 1 November 2025 and 28 November 2026, extracted on 29 November 2026 at no cost within the BigQuery free tier. The case studies follow the water--energy--food--climate nexus (SDG 6, 7, 2 and 13), look out to health (SDG 3) and inequality (SDG 10), and compare Hungary with the Visegrád Group, the European Union and the world.

##### How to read it.

Chapters 1–5 explain the data source, the cost model, lenses, geography and the extraction pipeline; read them before running your own queries. Chapters 6–10 each introduce one family of methods and apply it to the bundled data. Chapter 11 collects the validation work, including the reproduction of the 2021 results and the places where it fails. Each chapter opens with a short note on what it covers and why; the methods are summarised in shaded boxes. Code examples use the package as installed from PyPI (`pip install gkgnet`).

##### Acknowledgements.

This work was supported by the National Research, Development and Innovation Office of Hungary (NKFIH) under the OTKA grant 143482. We thank the GDELT Project for keeping the Global Knowledge Graph open, and the World Bank for its topical taxonomy.

*Veszprém, November 2026* *The authors*

Czvetkó, Tímea, Gergely Honti, Viktor Sebestyén, and János Abonyi. 2021. "The Intertwining of World News and Sustainable Development Goals: An Effective Monitoring Tool." *Heliyon* 7 (2): e06174. <https://doi.org/10.1016/j.heliyon.2021.e06174>.

Honti, Gergely, Tímea Czvetkó, Viktor Sebestyén, and János Abonyi. 2021. "Data Describing the Relationship Between World News and Sustainable Development Goals." *Data in Brief* 36: 106978. <https://doi.org/10.1016/j.dib.2021.106978>.
