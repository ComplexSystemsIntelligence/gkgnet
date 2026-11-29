"""
Emerging pairs
==============

Which goal pairs gained attention in a given month? ``emerging`` compares the rate at which a pair
appears (the share of SDG-coded articles that mention both goals) with a baseline period, using a
two-proportion z statistic and the log rate ratio. Here the summer of 2026 is compared with
November 2025 -- May 2026.
"""

# %%
# July and August 2026
# --------------------
import matplotlib.pyplot as plt
import numpy as np

from gkgnet import datasets as ds
from gkgnet import interlink, viz

monthly, pairs = ds.monthly(), ds.sdg_pairs()
baseline = ["2025-11", "2025-12", "2026-01", "2026-02", "2026-03", "2026-04", "2026-05"]
# [snippet:emerging]
fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0), sharex=True)
for ax, month in zip(axes, ["2026-07", "2026-08"]):
    e = interlink.emerging(pairs, monthly, month, baseline=baseline)
    print(month, e.head(3)[["sdg_a", "sdg_b", "log_ratio", "z"]].round(2).to_dict("records"))
    viz.plot_emerging(e, top=10, ax=ax, title=f"{month} against Nov 2025 – May 2026")
fig.tight_layout()
# [/snippet:emerging]

# %%
# Parameter study: the month
# --------------------------
# The rate ratio of four water pairs in every month against the same baseline: the rise begins in
# June, peaks in July and August and fades in the autumn.
months = sorted(monthly.month.unique())
fig, ax = plt.subplots(figsize=(6.4, 2.8))
for (a, b), color in zip([(6, 14), (6, 15), (6, 13), (6, 11)], viz.OKABE_ITO):
    vals = []
    for m in months:
        e = interlink.emerging(pairs, monthly, m, baseline=baseline, min_n=0)
        r = e[(e.sdg_a == a) & (e.sdg_b == b)]
        vals.append(100 * (np.exp(r.log_ratio.iloc[0]) - 1) if len(r) else np.nan)
    ax.plot([m[2:] for m in months], vals, marker="o", ms=3.5, lw=1.4, color=color, label=f"{a}–{b}")
ax.axhline(0, color="#1F2A36", lw=0.6)
ax.set_ylabel("% change vs baseline", fontsize=8)
ax.tick_params(axis="x", labelsize=7, rotation=60)
ax.legend(frameon=False, fontsize=7.5, ncol=4)
viz.finish(ax, grid="y")
plt.show()
