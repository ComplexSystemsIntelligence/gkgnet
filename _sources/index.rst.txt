gkgnet: networks of news attention from the GDELT Global Knowledge Graph
========================================================================

.. image:: _static/banner.png
   :alt: gkgnet
   :class: fc-banner

**gkgnet** turns the GDELT Global Knowledge Graph -- the world's online news, tagged every fifteen
minutes with themes, locations and tone -- into statistics and networks of public attention. It
scans the public table on Google BigQuery once, keeps a compact record of the articles that touch a
*lens* (the expert mapping of World Bank topics to the 17 Sustainable Development Goals is
bundled), and computes everything else from that record: attention time series, goal
interlinkages that separate content from artefacts of the mapping, country profiles and multilayer
networks, hypergraphs of goal combinations and topic backbones. Every BigQuery computation has a
pandas twin, verified against BigQuery on real data, and twelve months of SDG news attention ship
with the package.

.. grid:: 1 2 2 3
   :gutter: 3

   .. grid-item-card:: Lenses and extraction
      :link: api/lens
      :link-type: doc

      Theme-to-group lenses of up to 62 groups with bitmask article encoding; validated SQL
      builders for one-scan extraction into compact tables and two-stage long-format aggregation;
      a cost-guarded BigQuery session with dry runs, byte caps, ledger and cache.

   .. grid-item-card:: The pandas twin
      :link: api/local
      :link-type: doc

      The same definitions in pandas for raw GKG files, article samples and teaching, reproducing
      the BigQuery aggregates of a real sample row for row.

   .. grid-item-card:: Attention over time
      :link: api/timeseries
      :link-type: doc

      Shares instead of counts, weekday adjustment, robust anomalies against a trailing baseline,
      Granger-type lead-lag tests with false-discovery-rate control, cross-correlation.

   .. grid-item-card:: Interlinkages
      :link: api/interlink
      :link-type: doc

      Lift, PMI, NPMI, Jaccard and G\ :sup:`2` of goal pairs from raw and content-supported
      co-occurrence; regional contrasts and emerging pairs.

   .. grid-item-card:: Countries and layers
      :link: api/multilayer
      :link-type: doc

      Goal profiles, relative attention, profile similarity and k-NN graphs, goal layers of the
      country co-mention network, layer overlap and multiplex participation.

   .. grid-item-card:: Hypergraphs and topics
      :link: api/hypergraph
      :link-type: doc

      Goal sets as weighted hyperedges, frequent and closed itemsets, higher-order gain of triples;
      taxonomy-implied edges, top-k and disparity backbones, GEXF export.

   .. grid-item-card:: Gallery
      :link: auto_examples/index
      :link-type: doc

      Twenty-four runnable examples on the bundled data, from the cost of a scan to the backbone
      of the water topics; each ends with a parameter study.

   .. grid-item-card:: Interactive views
      :link: interactive/index
      :link-type: doc

      Explore the bundled data in the browser: attention over time, the interlinkage matrix, a
      world map of relative attention, goal networks and goal sets.

   .. grid-item-card:: The book
      :link: book
      :link-type: doc

      *Networks of News Attention in Python*: data source, cost model, lenses, methods, case
      studies and validation, with every example of the gallery.

Quick start
-----------

.. code-block:: python

   from gkgnet import datasets as ds, interlink, timeseries as ts, viz

   share = ts.weekday_adjust(ts.shares(ds.daily(), "WORLD"))           # 393 days, 17 goals
   viz.plot_share_lines(share, [2, 6, 7, 13], rolling=7)               # the nexus over the year

   months = sorted(ds.monthly(complete_only=True).month.unique())
   t = interlink.pair_table(ds.sdg_pairs(), ds.monthly(), "HU", months)
   t.nlargest(5, "npmi_sup")[["sdg_a", "sdg_b", "npmi_sup", "induced_share"]]

.. code-block:: python

   from gkgnet import bq, sql, sdg_lens                                # needs a Google Cloud project

   s = bq.GKGSession(project="my-project", max_gb_per_query=100)
   q = sql.lens_materialize_sql("my-project.gkg.sdg_2026", sdg_lens(), "2025-11-01", "2026-11-29")
   print(s.estimate_gb(q))                                             # free dry run, about 79 GB

.. toctree::
   :maxdepth: 1
   :hidden:

   installation
   data
   auto_examples/index
   interactive/index
   api/index
   methods
   book
   choosing
   citing
   changelog
