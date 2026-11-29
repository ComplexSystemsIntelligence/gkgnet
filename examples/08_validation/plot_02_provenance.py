"""
Provenance of the bundled data
==============================

Every bundled table comes with a manifest: the source table and window, the lens and the checksum
of its mapping, the thresholds of the aggregation, the bytes scanned, SHA-256 checksums of the
files and the results of the validation runs. The executed SQL is shipped with the package.
"""

# %%
# The manifest and the checksums
# ------------------------------
import hashlib
from importlib import resources

import matplotlib.pyplot as plt
import numpy as np

from gkgnet import datasets as ds
from gkgnet import viz

# [snippet:manifest]
man = ds.manifest()
print(man["source"]["table"], man["source"]["window"], man["cost"]["extraction_gb_processed"], "GB scanned")
for name, meta in man["files"].items():
    data = (resources.files("gkgnet") / "data" / name).read_bytes()
    print(name, "checksum ok" if hashlib.sha256(data).hexdigest() == meta["sha256"] else "MODIFIED")
print(sorted(p.name for p in (resources.files("gkgnet") / "data" / "sql").iterdir()))
# [/snippet:manifest]

# %%
# Completeness of the window
# --------------------------
# Daily SDG-coded articles worldwide: no gaps, and the weekly rhythm throughout.
d = ds.daily()
w = d[(d.region == "WORLD") & (d.sdg == 0)].set_index("date").n
fig, ax = plt.subplots(figsize=(7.6, 2.4))
ax.plot(w.index, w.values / 1e3, color="#B9C7D6", lw=0.7, label="daily")
ax.plot(w.index, w.rolling(7, center=True).mean() / 1e3, color=viz.BRAND, lw=1.6, label="7-day mean")
ax.legend(frameon=False, fontsize=7.5, ncol=2, loc="lower left")
ax.set_ylabel("thousand articles per day", fontsize=8)
viz.finish(ax, grid="y")
print(len(w), "days, from", w.index.min().date(), "to", w.index.max().date(), "; smallest day:", int(w.min()))

# %%
# Parameter study: the threshold of the goal sets
# -----------------------------------------------
# The goal-set table keeps sets with at least 1000 articles worldwide. Raising the threshold
# further shows how quickly the coverage of the articles would fall.
H = ds.sdg_sets()
H = H[H.region == "WORLD"]
total = man["compact_table"]["articles"]
ths = np.array([1e3, 3e3, 1e4, 3e4, 1e5, 3e5, 1e6])
cov = [100 * H.n[H.n >= t].sum() / total for t in ths]
nset = [(H.n >= t).sum() for t in ths]
fig, ax = plt.subplots(figsize=(5.0, 2.8))
ax.plot(ths, cov, marker="o", ms=4, color=viz.BRAND)
for t, c, k in zip(ths, cov, nset):
    ax.annotate(f"{k} sets", (t, c), xytext=(3, 4), textcoords="offset points", fontsize=6.5)
ax.set_xscale("log")
ax.set_xlabel("minimum articles per goal set (12 months, worldwide)", fontsize=8)
ax.set_ylabel("% of articles covered", fontsize=8)
viz.finish(ax, grid="both")
plt.show()
