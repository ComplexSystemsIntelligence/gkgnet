Installation
============

``gkgnet`` requires Python 3.10 or newer and depends on pandas, NumPy, SciPy, NetworkX and
matplotlib. The bundled data (about 3.5 MB) ship with the package, so the gallery and the book
run without a Google account.

.. code-block:: bash

   pip install gkgnet

Optional extras
---------------

.. code-block:: bash

   pip install "gkgnet[bigquery]"      # google-cloud-bigquery, db-dtypes, pyarrow: the BigQuery pipeline
   pip install "gkgnet[interactive]"   # plotly, for the interactive views
   pip install "gkgnet[all]"           # both of the above
   pip install "gkgnet[dev]"           # everything, plus pytest, sqlglot, duckdb, ruff, build and twine

Google BigQuery
---------------

1. Create a Google Cloud project. A **BigQuery sandbox** needs no billing account: it offers 10 GB
   of storage and 1 TiB of queries per month, and its tables expire 60 days after creation (for a
   date-partitioned table the clock starts at the partition date, which is why ``gkgnet`` clusters
   compact tables instead of partitioning them).
2. Authenticate: ``gcloud auth application-default login``, or in Google Colab
   ``google.colab.auth.authenticate_user()``.
3. Create a dataset for the compact tables, e.g. ``my-project.gkg``.

The public table ``gdelt-bq.gdeltv2.gkg_partitioned`` is readable by every authenticated user. A
twelve-month extraction with the SDG lens reads about 80 GB, well inside the free tier; check the
current price list of BigQuery before running queries on a billed account.

From source
-----------

.. code-block:: bash

   git clone https://github.com/ComplexSystemsIntelligence/gkgnet.git
   cd gkgnet
   pip install -e ".[dev]"
   pytest

Building the documentation and the book
---------------------------------------

.. code-block:: bash

   python docs/build_api_pages.py
   python docs/interactive/make_interactive.py     # plotly views of the bundled data
   sphinx-build -b html docs docs/_build/html      # executes every gallery example
   book/build.sh                                   # needs TeX Live with latexmk, biber and
                                                   # the raleway, plex and libertinus packages
