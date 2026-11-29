# Installation

```bash
pip install gkgnet                 # core: pandas, numpy, scipy, networkx
pip install "gkgnet[bigquery]"     # BigQuery client, pyarrow
pip install "gkgnet[plot]"         # matplotlib and plotly helpers
```

Python 3.10 or newer. The bundled data (about 3.5 MB) ship with the package; no account is needed
to reproduce the book.

## Google BigQuery

1. Create a Google Cloud project; a **BigQuery sandbox** needs no billing account (10 GB storage,
   tables expire after 60 days, 1 TiB of queries per month).
2. Authenticate: `gcloud auth application-default login` (or run in Google Colab and call
   `google.colab.auth.authenticate_user()`).
3. Create a dataset for compact tables, e.g. `my-project.gkg`.

The public table `gdelt-bq.gdeltv2.gkg_partitioned` is readable by every authenticated user.
