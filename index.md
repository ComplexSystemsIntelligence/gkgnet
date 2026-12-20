> Networks of news attention from the GDELT Global Knowledge Graph on Google BigQuery: cost-guarded extraction, lenses such as the 17 SDGs, interlinkages, time series, multilayer and hypergraph analysis

Source: https://complexsystemsintelligence.github.io/gkgnet/

# gkgnet: networks of news attention from the GDELT Global Knowledge Graph

![gkgnet](https://complexsystemsintelligence.github.io/gkgnet/_images/banner.png)

**gkgnet** turns the GDELT Global Knowledge Graph – the world’s online news, tagged every fifteen minutes with themes, locations and tone – into statistics and networks of public attention. It scans the public table on Google BigQuery once, keeps a compact record of the articles that touch a *lens* (the expert mapping of World Bank topics to the 17 Sustainable Development Goals is bundled), and computes everything else from that record: attention time series, goal interlinkages that separate content from artefacts of the mapping, country profiles and multilayer networks, hypergraphs of goal combinations and topic backbones. Every BigQuery computation has a pandas twin, verified against BigQuery on real data, and twelve months of SDG news attention ship with the package.

Lenses and extraction

Theme-to-group lenses of up to 62 groups with bitmask article encoding; validated SQL builders for one-scan extraction into compact tables and two-stage long-format aggregation; a cost-guarded BigQuery session with dry runs, byte caps, ledger and cache.

[Lenses](https://complexsystemsintelligence.github.io/gkgnet/api/lens.html)

The pandas twin

The same definitions in pandas for raw GKG files, article samples and teaching, reproducing the BigQuery aggregates of a real sample row for row.

[pandas twin](https://complexsystemsintelligence.github.io/gkgnet/api/local.html)

Attention over time

Shares instead of counts, weekday adjustment, robust anomalies against a trailing baseline, Granger-type lead-lag tests with false-discovery-rate control, cross-correlation.

[Attention over time](https://complexsystemsintelligence.github.io/gkgnet/api/timeseries.html)

Interlinkages

Lift, PMI, NPMI, Jaccard and G2 of goal pairs from raw and content-supported co-occurrence; regional contrasts and emerging pairs.

[Interlinkages](https://complexsystemsintelligence.github.io/gkgnet/api/interlink.html)

Countries and layers

Goal profiles, relative attention, profile similarity and k-NN graphs, goal layers of the country co-mention network, layer overlap and multiplex participation.

[Countries and layers](https://complexsystemsintelligence.github.io/gkgnet/api/multilayer.html)

Hypergraphs and topics

Goal sets as weighted hyperedges, frequent and closed itemsets, higher-order gain of triples; taxonomy-implied edges, top-k and disparity backbones, GEXF export.

[Hypergraphs](https://complexsystemsintelligence.github.io/gkgnet/api/hypergraph.html)

Gallery

Twenty-four runnable examples on the bundled data, from the cost of a scan to the backbone of the water topics; each ends with a parameter study.

[Example gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/index.html)

Interactive views

Explore the bundled data in the browser: attention over time, the interlinkage matrix, a world map of relative attention, goal networks and goal sets.

[Interactive views](https://complexsystemsintelligence.github.io/gkgnet/interactive/index.html)

The book

*Networks of News Attention in Python*: data source, cost model, lenses, methods, case studies and validation, with every example of the gallery.

[The book](https://complexsystemsintelligence.github.io/gkgnet/book.html)

## Quick start

```python
from gkgnet import datasets as ds, interlink, timeseries as ts, viz

share = ts.weekday_adjust(ts.shares(ds.daily(), "WORLD"))           # 393 days, 17 goals
viz.plot_share_lines(share, [2, 6, 7, 13], rolling=7)               # the nexus over the year

months = sorted(ds.monthly(complete_only=True).month.unique())
t = interlink.pair_table(ds.sdg_pairs(), ds.monthly(), "HU", months)
t.nlargest(5, "npmi_sup")[["sdg_a", "sdg_b", "npmi_sup", "induced_share"]]

```

```python
from gkgnet import bq, sql, sdg_lens                                # needs a Google Cloud project

s = bq.GKGSession(project="my-project", max_gb_per_query=100)
q = sql.lens_materialize_sql("my-project.gkg.sdg_2026", sdg_lens(), "2025-11-01", "2026-11-29")
print(s.estimate_gb(q))                                             # free dry run, about 79 GB

```
