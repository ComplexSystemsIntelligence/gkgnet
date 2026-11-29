"""
Does attention to one goal lead another?
========================================

If water news systematically preceded climate news, the past of the water share would help to
predict the climate share beyond the climate share's own past -- a Granger-type relation.
``lead_lag`` fits these tests for every ordered pair of goals on differenced log shares, selects
the lag order by BIC and adjusts the p-values for multiple testing (Benjamini-Hochberg).
"""

# %%
# Six goals, thirty ordered pairs
# -------------------------------
import matplotlib.pyplot as plt

from gkgnet import datasets as ds
from gkgnet import timeseries as ts
from gkgnet import viz

share = ts.shares(ds.daily(), "WORLD")
# [snippet:leadlag]
ll = ts.lead_lag(share, groups=[2, 3, 6, 7, 10, 13], maxlag=7)
print(ll.head(4)[["cause", "effect", "lag", "F", "p", "q"]].round(3))
print("smallest q:", round(ll.q.min(), 3))
# [/snippet:leadlag]

viz.plot_lead_lag(ll, value="q", title="Lead-lag tests: BH-adjusted q (row leads column)")

# %%
# Cross-correlation
# -----------------
# The same question for one pair, without a model: correlation of the differenced log shares of
# water and climate (weekday-adjusted) at lags of up to two weeks. The largest correlation is at
# lag zero; the next one, at a lag of one week, is a remnant of the weekly rhythm, not a lead.
adj = ts.weekday_adjust(share)
cc = ts.cross_correlation(adj[6], adj[13], maxlag=14)
viz.plot_cross_correlation(cc, n=len(share) - 1, title="Water (SDG 6) and climate (SDG 13)")

# %%
# Parameter study: the maximal lag
# --------------------------------
# The conclusion does not depend on how far back the models look.
fig, ax = plt.subplots(figsize=(4.6, 2.8))
lags = [1, 3, 7, 14, 21]
qmin = [ts.lead_lag(share, groups=[2, 3, 6, 7, 10, 13], maxlag=L).q.min() for L in lags]
ax.plot(lags, qmin, marker="o", ms=4, color=viz.BRAND)
ax.axhline(0.05, color=viz.OKABE_ITO[1], lw=0.8, ls="--")
ax.text(lags[-1], 0.055, "q = 0.05", ha="right", fontsize=7, color=viz.OKABE_ITO[1])
ax.set_xlabel("maximal lag (days)", fontsize=8)
ax.set_ylabel("smallest q of 30 pairs", fontsize=8)
ax.set_ylim(0, max(0.3, max(qmin) * 1.1))
viz.finish(ax, grid="both")
print(dict(zip(lags, [round(float(q), 3) for q in qmin])))
plt.show()
