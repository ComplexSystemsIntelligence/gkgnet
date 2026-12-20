:description: How to analyse news attention from the GDELT Global Knowledge Graph in Python? gkgnet builds attention time series, SDG interlinkages and multilayer networks from GKG on Google BigQuery with cost guards, with answers to frequent questions.

GDELT Global Knowledge Graph networks in Python: choosing a package
===================================================================

GDELT publishes the world's online news tagged with themes, locations and tone. Client libraries retrieve articles or events through GDELT's APIs; gkgnet works on the Global Knowledge Graph table on Google BigQuery and turns it into statistics and networks of attention.
This comparison reflects what each project documents publicly as of December 2026; corrections are welcome as an issue on `GitHub <https://github.com/ComplexSystemsIntelligence/gkgnet/issues>`__.

In short
--------

* For **searching recent articles through the GDELT APIs**, use an API client.
* For **attention time series, goal interlinkages, country profiles, multilayer networks and hypergraphs built from the Global Knowledge Graph**, with cost-guarded BigQuery extraction, pandas twins of every query and twelve months of SDG news attention bundled, use ``gkgnet``.

Comparison
----------

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - Package
     - Data source
   * - **gkgnet**
     - GDELT Global Knowledge Graph on Google BigQuery (with pandas twins and bundled data)

Every method of ``gkgnet`` is explained, with runnable examples, in the open-access `companion book <book/index.html>`__.

Frequently asked questions
--------------------------

.. rst-class:: csi-faq

How much does it cost to query GDELT on BigQuery?
    BigQuery charges by the bytes scanned; ``gkgnet`` estimates the cost before a query, scans the table once per lens and computes everything else from a compact local record.

What is a lens?
    A mapping from GDELT themes to the concepts of interest; the bundled lens maps World Bank topics to the 17 Sustainable Development Goals (Honti, Czvetkó, Sebestyén and Abonyi, 2021).

How do I cite gkgnet?
    Cite the software through its Zenodo DOI together with the original publications of the methods you use; :doc:`citing` gives the entries.
