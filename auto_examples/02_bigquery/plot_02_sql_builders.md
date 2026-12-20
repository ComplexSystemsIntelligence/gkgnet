> The BigQuery side of the package is a set of SQL builders. lens_materialize_sql writes one query that scans the public table once and stores a compact table (date, tone, lens codes, countries and the two bitmasks) in your…

Source: https://complexsystemsintelligence.github.io/gkgnet/auto_examples/02_bigquery/plot_02_sql_builders.html

# SQL builders: one scan, compact tables, long aggregates

The BigQuery side of the package is a set of SQL builders. `lens_materialize_sql` writes one query that scans the public table once and stores a compact table (date, tone, lens codes, countries and the two bitmasks) in your project; `lens_aggregate_sql` computes every statistic from that table in a two-stage design. Building SQL needs no Google account – running it does (see [`gkgnet.bq.GKGSession`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.bq.GKGSession.html#gkgnet.bq.GKGSession)).

## The extraction query

```Python
import re

import matplotlib.pyplot as plt

from gkgnet import datasets as ds
from gkgnet import local, [sdg_lens](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sdg_lens.html#gkgnet.sdg_lens), sql, viz

lens = [sdg_lens](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sdg_lens.html#gkgnet.sdg_lens)()
q = [sql.lens_materialize_sql](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.lens_materialize_sql.html#gkgnet.sql.lens_materialize_sql)("my-project.gkg.sdg_week", lens, "2026-11-01", "2026-11-08")
print([re.sub](https://docs.python.org/3/library/re.html#re.sub)(r"\[(\d+,){20,}\d+\]", "[...]", q))   # the two long inline arrays elided
print(len(q), "characters; the goal masks of all 1120 topics are an inline array")

```

```
CREATE OR REPLACE TABLE `my-project.gkg.sdg_week`
CLUSTER BY d AS
WITH z AS (SELECT [...] AS lk),
r AS (
  SELECT DATE(_PARTITIONTIME) AS d,
    SAFE_CAST(SPLIT(V2Tone, ',')[SAFE_OFFSET(0)] AS FLOAT64) AS tone,
    ARRAY(SELECT DISTINCT c FROM UNNEST(SPLIT(Themes, ';')) t,
          UNNEST([SAFE_CAST(REGEXP_EXTRACT(t, r'^WB_(\d+)_') AS INT64)]) c
          WHERE c IN UNNEST([...])) AS k,
    ARRAY(SELECT DISTINCT SPLIT(l, '#')[SAFE_OFFSET(2)] FROM UNNEST(SPLIT(Locations, ';')) l
          WHERE l != '' AND SPLIT(l, '#')[SAFE_OFFSET(2)] != '') AS cs
  FROM `gdelt-bq.gdeltv2.gkg_partitioned`
  WHERE _PARTITIONTIME >= TIMESTAMP('2026-11-01') AND _PARTITIONTIME < TIMESTAMP('2026-11-08')
    AND Themes LIKE '%WB\\_%'
),
m AS (
  SELECT d, tone, k, cs, ARRAY(SELECT z.lk[OFFSET(kk)] FROM UNNEST(k) kk) AS ms
  FROM r CROSS JOIN z WHERE ARRAY_LENGTH(k) > 0
),
q AS (
  SELECT d, tone, k, cs, ms,
    (SELECT BIT_OR(x) FROM UNNEST(ms) x) AS sm,
    (SELECT IFNULL(BIT_OR(x & y), 0) FROM UNNEST(ms) x WITH OFFSET i, UNNEST(ms) y WITH OFFSET j WHERE i < j) AS tw
  FROM m
)
SELECT d, tone, k, cs, sm,
  ARRAY(SELECT DISTINCT x & (sm & ~tw) FROM UNNEST(ms) x WHERE BIT_COUNT(x & (sm & ~tw)) >= 2) AS uu
FROM q
15513 characters; the goal masks of all 1120 topics are an inline array

```

## The aggregation query

Seven kinds of output share one long format `kind,p,a,b,c,n,m,x`; thresholds keep the rarest combinations out (they are recorded in the manifest of the bundled data).

```Python
agg = [sql.lens_aggregate_sql](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.lens_aggregate_sql.html#gkgnet.sql.lens_aggregate_sql)("my-project.gkg.sdg_week", lens, kinds=["cm", "dd", "hs", "pc"],
                             thresholds={"hs_world": 1000, "hs_region": 100})
print([sql.KINDS](https://complexsystemsintelligence.github.io/gkgnet/api/sql.html#gkgnet.sql.KINDS))
print(agg.count("GROUP BY"), "GROUP BY clauses,", len(agg), "characters")

```

```
{'cm': "month x unit (country or region) x group; b=0 is 'any group'", 'dd': "day x region x group; b=0 is 'any group'", 'hs': 'group sets (hyperedges, b = bitmask) per region over the window', 'pc': 'month x region x group pair: n = co-occurrence, m = content-supported co-occurrence', 'tn': 'lens-code nodes over the window', 'te': 'lens-code edges among codes of the focus groups', 'ce': 'country co-mention edges; b = group (0: any)'}
7 GROUP BY clauses, 2533 characters

```

## Parameter study: the goal-set threshold

The goal sets (`hs`) are the only output whose size grows combinatorially. The pandas twin runs the same definitions on the article sample of one day: how many distinct sets survive a minimum count, and what share of the articles they still represent?

```Python
art = [ds.articles](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.articles.html#gkgnet.datasets.articles)()
rows, cover = , 
ths = [1, 2, 5, 10, 20, 50, 100, 200]
for t in ths:
    out = [local.aggregate](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.local.aggregate.html#gkgnet.local.aggregate)(art, lens, kinds=["hs"], thresholds={"hs_world": t, "hs_region": t})
    w = out[(out.kind == "hs") & (out.a == "WORLD")]
    rows.append(len(w))
    cover.append(100 * w.n.sum() / len(art))
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(7.6, 2.8))
axes[0].plot(ths, rows, marker="o", ms=4, color=[viz.BRAND](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.BRAND))
axes[0].set_title("Distinct goal sets kept", loc="left", fontsize=10)
axes[1].plot(ths, cover, marker="o", ms=4, color=[viz.OKABE_ITO](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.OKABE_ITO)[1])
axes[1].set_title("Articles represented (%)", loc="left", fontsize=10)
for ax in axes:
    ax.set_xscale("log")
    ax.set_xlabel("minimum articles per set (one-day sample)", fontsize=8)
    [viz.finish](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.finish.html#gkgnet.viz.finish)(ax, grid="both")
fig.tight_layout()
print(dict(zip(ths, rows)))
[plt.show](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.show.html#matplotlib.pyplot.show)()

```

![Distinct goal sets kept, Articles represented (%)](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_02_sql_builders_001.png)

```
{1: 2863, 2: 1462, 5: 600, 10: 313, 20: 161, 50: 61, 100: 33, 200: 17}

```

**Total running time of the script:** (0 minutes 2.806 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
