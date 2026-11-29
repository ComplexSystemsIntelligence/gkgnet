Method lineage
==============

Where the methods of ``gkgnet`` come from. *Group* marks methods and data developed by the authors
at the University of Pannonia, *new* marks methods introduced in this package and its book; the
other rows implement methods of the literature.

Data and extraction
-------------------

.. list-table::
   :header-rows: 1
   :widths: 32 30 38

   * - Method
     - API
     - Origin
   * - World Bank -> SDG mapping of 1120 topics (group)
     - :func:`~gkgnet.lens.sdg_lens`, :func:`~gkgnet.lens.wb_sdg_mapping`
     - Honti, Czvetkó, Sebestyén, Abonyi, *Data in Brief* 36 (2021) 106978
   * - SDG news statistics and networks from the GKG (group)
     - :mod:`gkgnet.reference`, :func:`~gkgnet.sql.country_topic_sql`
     - Honti et al. (2021); Czvetkó, Honti, Sebestyén, Abonyi, *Heliyon* 7 (2021)
   * - Lenses with bitmask encoding and mapping-induced co-occurrence (new)
     - :class:`~gkgnet.lens.Lens`, :func:`~gkgnet.lens.custom_lens`
     - this package
   * - One-scan extraction, clustered compact tables, two-stage aggregation (new)
     - :func:`~gkgnet.sql.lens_materialize_sql`, :func:`~gkgnet.sql.lens_aggregate_sql`
     - this package
   * - Cost-guarded sessions: dry run, byte caps, ledger, cache (new)
     - :class:`~gkgnet.bq.GKGSession`, :mod:`gkgnet.costs`
     - this package; BigQuery on-demand pricing
   * - pandas twin of the pipeline (new)
     - :mod:`gkgnet.local`
     - this package, verified on a real article sample
   * - The Global Knowledge Graph 2.1
     - :data:`~gkgnet.sql.GKG_TABLE`
     - Leetaru and Schrodt (2013); GDELT GKG 2.1 codebook (2015)

Analysis
--------

.. list-table::
   :header-rows: 1
   :widths: 32 30 38

   * - Method
     - API
     - Origin
   * - Lift (association strength), PMI, Jaccard
     - :func:`~gkgnet.interlink.pair_table`
     - van Eck and Waltman, *JASIST* 60 (2009); Church and Hanks (1990)
   * - Normalised PMI
     - ``npmi``, ``npmi_sup``
     - Bouma, *Proc. GSCL* (2009)
   * - Log-likelihood ratio G\ :sup:`2`
     - :func:`~gkgnet.interlink.g2`
     - Dunning, *Computational Linguistics* 19 (1993)
   * - Content-supported association, mapping-induced share (new)
     - ``n_supported``, ``induced_share``, ``*_sup``
     - this package
   * - Emerging pairs: two-proportion test, log rate ratio
     - :func:`~gkgnet.interlink.emerging`
     - standard two-sample proportion test
   * - Weekday adjustment (multiplicative seasonal index)
     - :func:`~gkgnet.timeseries.weekday_adjust`
     - classical seasonal decomposition
   * - Robust anomalies with median and MAD
     - :func:`~gkgnet.timeseries.anomalies`
     - Rousseeuw and Croux, *JASA* 88 (1993); Hampel identifier
   * - Granger-type lead-lag tests, BIC lag selection
     - :func:`~gkgnet.timeseries.granger`, :func:`~gkgnet.timeseries.lead_lag`
     - Granger, *Econometrica* 37 (1969)
   * - Benjamini-Hochberg false discovery rate
     - :func:`~gkgnet.timeseries.bh`
     - Benjamini and Hochberg, *JRSS B* 57 (1995)
   * - Relative attention (Balassa-type index)
     - :func:`~gkgnet.multilayer.relative_attention`
     - Balassa, *Manchester School* 33 (1965)
   * - Multilayer networks of the goals (group)
     - :func:`~gkgnet.multilayer.layers`
     - Sebestyén, Bulla, Rédey, Abonyi, *J. Environ. Manage.* 238 (2019)
   * - Multiplex participation coefficient
     - :func:`~gkgnet.multilayer.participation`
     - Battiston, Nicosia, Latora, *Phys. Rev. E* 89 (2014)
   * - Hypergraphs of higher-order interactions
     - :mod:`gkgnet.hypergraph`
     - Battiston et al., *Phys. Rep.* 874 (2020)
   * - Closed itemsets
     - :func:`~gkgnet.hypergraph.closed`
     - Pasquier, Bastide, Taouil, Lakhal, *ICDT* (1999)
   * - Higher-order gain (Kirkwood superposition)
     - :func:`~gkgnet.hypergraph.higher_order_gain`
     - Kirkwood, *J. Chem. Phys.* 3 (1935)
   * - Taxonomy-implied edges by maximal confidence (new)
     - :func:`~gkgnet.network.flag_implied`
     - this package
   * - Disparity filter backbone
     - :func:`~gkgnet.network.disparity_filter`
     - Serrano, Boguñá, Vespignani, *PNAS* 106 (2009)
   * - Top-k backbone by cosine-normalised weight
     - :func:`~gkgnet.network.top_k_backbone`
     - Salton cosine; k-nearest-neighbour sparsification

Related work of the group on SDG interactions: indicator networks (Sebestyén, Bulla, Rédey, Abonyi
2019), causality analysis of indicator time series (Dörgő, Sebestyén, Abonyi 2018) and text mining of
voluntary national reviews (Sebestyén, Domokos, Abonyi 2020); the full references are in the book.
