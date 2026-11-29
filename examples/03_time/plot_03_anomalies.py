"""
Robust anomalies against a trailing baseline
============================================

A news event or a level shift should be judged against the recent past, not against the whole
year. ``anomalies`` compares each day with the median of the preceding 28 days and scales the
deviation by the median absolute deviation (MAD x 1.4826, which equals the standard deviation for
normal data); days with ``|z| >= 3.5`` are flagged.
"""

# %%
# Climate action
# --------------
import matplotlib.pyplot as plt
import numpy as np

from gkgnet import datasets as ds
from gkgnet import timeseries as ts
from gkgnet import viz

share = ts.weekday_adjust(ts.shares(ds.daily(), "WORLD"))
# [snippet:anomalies]
a = ts.anomalies(share[13], window=28, threshold=3.5)
flagged = a[a.flag]
print(len(flagged), "flagged days")
print(flagged.sort_values("z", ascending=False).head(5)[["value", "median", "z"]].round(4))
# [/snippet:anomalies]

viz.plot_anomalies(a, label="SDG 13 share (%)", color=viz.SDG_LINE_COLORS[13],
                   title="Climate action (SDG 13): robust anomalies against a 28-day baseline")

# %%
# Parameter study: threshold and window
# -------------------------------------
# Number of flagged days of the SDG 13 share for combinations of the threshold and of the length
# of the trailing window. Short windows have a small MAD and flag more days; long windows absorb
# the seasonal variation into their MAD and flag only the most extreme days.
thresholds = [2.5, 3.0, 3.5, 4.0, 5.0]
windows = [14, 28, 56, 91]
N = np.array([[ts.anomalies(share[13], window=w, threshold=t).flag.sum() for w in windows] for t in thresholds])
fig, ax = plt.subplots(figsize=(4.4, 3.0))
im = ax.imshow(N, cmap=viz.BRAND_SEQ, aspect="auto")
ax.set_xticks(range(len(windows)), windows, fontsize=8)
ax.set_yticks(range(len(thresholds)), thresholds, fontsize=8)
ax.set_xlabel("trailing window (days)", fontsize=8)
ax.set_ylabel("threshold |z|", fontsize=8)
for i in range(len(thresholds)):
    for j in range(len(windows)):
        ax.text(j, i, N[i, j], ha="center", va="center", fontsize=8, color="white" if N[i, j] > N.max() * 0.55 else "#1F2A36")
viz.finish(ax, "Flagged days of the SDG 13 share", grid=None)
plt.show()
