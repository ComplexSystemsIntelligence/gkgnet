# Quickstart

## 1. Explore the bundled data

```python
from gkgnet import datasets as ds, timeseries as TS, interlink, multilayer

daily, monthly, pairs = ds.daily(), ds.monthly(), ds.sdg_pairs()
share = TS.weekday_adjust(TS.shares(daily, "WORLD"))      # 17 goals, weekday-adjusted
nexus = interlink.pair_table(pairs, monthly, "WORLD")       # lift, NPMI, G2, mapping-aware
rai = multilayer.relative_attention(multilayer.profiles(monthly))
rai.loc[["HU", "V4", "EU27"], [2, 6, 7, 13]]
```

## 2. Run the pipeline on BigQuery

```python
from gkgnet import bq, sql, sdg_lens

lens = sdg_lens()
s = bq.GKGSession(project="my-project", max_gb_per_query=100, max_gb_per_session=150)
table = "my-project.gkg.sdg_articles"
s.execute(sql.lens_materialize_sql(table, lens, "2025-11-01", "2026-11-29"))   # ~79 GB, one scan
long1 = s.query(sql.lens_aggregate_sql(table, lens, kinds=["cm", "dd", "hs"]))
long2 = s.query(sql.lens_aggregate_sql(table, lens, kinds=["pc", "tn", "te", "ce"]))
```

Every query is dry-run first, capped (`maximum_bytes_billed`), logged to a ledger and cached as
Parquet.

## 3. Without BigQuery: raw GKG files

```python
import pandas as pd
from gkgnet import local, reference, sdg_lens

raw = reference.read_gkg_csv("20261125150000.gkg.csv")    # from data.gdeltproject.org
arts = local.articles_from_gkg(raw, sdg_lens())
long = local.aggregate(arts, sdg_lens(), thresholds=dict(hs_world=1, hs_region=1, te=1, ce_all=1, ce_group=1))
```

## 4. Your own lens

```python
from gkgnet import custom_lens
energy = custom_lens("energy", {"renewables": [525, 528, 529, 527],
                                "grids": [510, 517, 522, 524],
                                "efficiency": [533, 537, 538]})
```
