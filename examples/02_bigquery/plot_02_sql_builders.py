"""
SQL builders: one scan, compact tables, long aggregates
=======================================================

The BigQuery side of the package is a set of SQL builders. ``lens_materialize_sql`` writes one
query that scans the public table once and stores a compact table (date, tone, lens codes,
countries and the two bitmasks) in your project; ``lens_aggregate_sql`` computes every statistic
from that table in a two-stage design. Building SQL needs no Google account -- running it does
(see :class:`gkgnet.bq.GKGSession`).
"""

# %%
# The extraction query
# --------------------
import re

import matplotlib.pyplot as plt

from gkgnet import datasets as ds
from gkgnet import local, sdg_lens, sql, viz

lens = sdg_lens()
# [snippet:extract]
q = sql.lens_materialize_sql("my-project.gkg.sdg_week", lens, "2026-11-01", "2026-11-08")
print(re.sub(r"\[(\d+,){20,}\d+\]", "[...]", q))   # the two long inline arrays elided
# [/snippet:extract]
print(len(q), "characters; the goal masks of all 1120 topics are an inline array")

# %%
# The aggregation query
# ---------------------
# Seven kinds of output share one long format ``kind, p, a, b, c, n, m, x``; thresholds keep the
# rarest combinations out (they are recorded in the manifest of the bundled data).
# [snippet:aggregate]
agg = sql.lens_aggregate_sql("my-project.gkg.sdg_week", lens, kinds=["cm", "dd", "hs", "pc"],
                             thresholds={"hs_world": 1000, "hs_region": 100})
print(sql.KINDS)
print(agg.count("GROUP BY"), "GROUP BY clauses,", len(agg), "characters")
# [/snippet:aggregate]

# %%
# Parameter study: the goal-set threshold
# ---------------------------------------
# The goal sets (``hs``) are the only output whose size grows combinatorially. The pandas twin
# runs the same definitions on the article sample of one day: how many distinct sets survive a
# minimum count, and what share of the articles they still represent?
art = ds.articles()
rows, cover = [], []
ths = [1, 2, 5, 10, 20, 50, 100, 200]
for t in ths:
    out = local.aggregate(art, lens, kinds=["hs"], thresholds={"hs_world": t, "hs_region": t})
    w = out[(out.kind == "hs") & (out.a == "WORLD")]
    rows.append(len(w))
    cover.append(100 * w.n.sum() / len(art))
fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.8))
axes[0].plot(ths, rows, marker="o", ms=4, color=viz.BRAND)
axes[0].set_title("Distinct goal sets kept", loc="left", fontsize=10)
axes[1].plot(ths, cover, marker="o", ms=4, color=viz.OKABE_ITO[1])
axes[1].set_title("Articles represented (%)", loc="left", fontsize=10)
for ax in axes:
    ax.set_xscale("log")
    ax.set_xlabel("minimum articles per set (one-day sample)", fontsize=8)
    viz.finish(ax, grid="both")
fig.tight_layout()
print(dict(zip(ths, rows)))
plt.show()
