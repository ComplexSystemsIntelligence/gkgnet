# Preface

> In 2021 we published a data article and a small set of BigQuery scripts that turned the GDELT Global Knowledge Graph into statistics and networks about the seventeen Sustainable Development Goals [ 1, 2 ]. The idea was simple.

Source: https://complexsystemsintelligence.github.io/gkgnet/book/preface.html

## Preface



In 2021 we published a data article and a small set of BigQuery scripts that turned the GDELT Global Knowledge Graph into statistics and networks about the seventeen Sustainable Development Goals [[1], [2]]. The idea was simple. The world’s online news is tagged every fifteen minutes with themes from the World Bank topical taxonomy; experts can map these themes to the goals; and the resulting counts show which sustainability problems receive attention, where, and together with which other problems.

Five years later the same idea is easier to use and harder to use well. Easier, because the Global Knowledge Graph is still updated within the hour and BigQuery scans a year of it in seconds. Harder, because the scripts were tied to one year, one goal and one set of choices, and because several of those choices turned out to matter more than we had realised: which location types count as a mention of a country, how co-occurrence created by the mapping itself inflates goal–goal links, and how much of a topic network merely restates the taxonomy. This book documents gkgnet, the Python package that replaces the scripts, and it is also an account of what we learned while rebuilding them.

What the package does.gkgnet scans the public table once, keeps for every article only what an analysis needs – the date, the tone, the codes of a lens such as the SDG mapping, and the countries mentioned – and computes all further statistics from that compact record in the user’s own BigQuery project. The same computations exist in pandas, and the two implementations are checked against each other on real data. On top of these tables the package offers interlinkage measures that separate content from artefacts of the mapping, attention time series, country profiles and multilayer networks, a hypergraph view of goal combinations and topic backbones.

The data in this book. Every figure and number comes from the data bundled with the package: 79.9 million SDG-coded articles published between 1 November 2025 and 28 November 2026, extracted on 29 November 2026 within the free tier of a BigQuery sandbox. The case studies follow the water–energy–food–climate nexus (SDG 6, 7, 2 and 13), look out to health (SDG 3) and inequality (SDG 10), and compare Hungary with the Visegrád Group, the European Union and the world.

How to read it. Chapters 1 to 5 explain the data source, the cost model, lenses, geography and the extraction pipeline; read them before running your own queries. Chapters 6 to 10 each introduce one family of methods and apply it to the bundled data. Chapter [11](https://complexsystemsintelligence.github.io/gkgnet/book/11-validity-reproduction-and-limits.html#validity-reproduction-and-limits) collects the validation work, including the reproduction of the 2021 tables and the places where it fails. Every chapter opens with a short roadmap, concepts are drawn as diagrams, algorithms are stated in numbered boxes and every method section closes with a summary. All code shown in the book is taken from the example scripts of the package, and every figure of a computed result is produced by one of them (chapter [B](https://complexsystemsintelligence.github.io/gkgnet/book/b-the-example-gallery.html#the-example-gallery)); the scripts run unchanged as Jupyter notebooks from the online gallery. Chapter [A](https://complexsystemsintelligence.github.io/gkgnet/book/a-api-reference.html#api-reference) lists the public functions, chapter [C](https://complexsystemsintelligence.github.io/gkgnet/book/c-method-index-and-migration.html#method-index-and-migration) the origin of every method and the correspondence with the 2021 scripts.

Acknowledgements. This work was supported by the National Research, Development and Innovation Office of Hungary (NKFIH) through the OTKA 143482 project. We thank the GDELT Project for keeping the Global Knowledge Graph open, and the World Bank for its topical taxonomy.

Veszprém, November 2026 The authors
