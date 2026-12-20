> If water news systematically preceded climate news, the past of the water share would help to predict the climate share beyond the climate share’s own past – a Granger-type relation.

Source: https://complexsystemsintelligence.github.io/gkgnet/auto_examples/03_time/plot_04_lead_lag.html

# Does attention to one goal lead another?

If water news systematically preceded climate news, the past of the water share would help to predict the climate share beyond the climate share’s own past – a Granger-type relation. `lead_lag` fits these tests for every ordered pair of goals on differenced log shares, selects the lag order by BIC and adjusts the p-values for multiple testing (Benjamini-Hochberg).

## Six goals, thirty ordered pairs

```Python
import matplotlib.pyplot as plt

from gkgnet import datasets as ds
from gkgnet import timeseries as ts
from gkgnet import viz

share = [ts.shares](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.shares.html#gkgnet.timeseries.shares)([ds.daily](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.daily.html#gkgnet.datasets.daily)(), "WORLD")
ll = [ts.lead_lag](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.lead_lag.html#gkgnet.timeseries.lead_lag)(share, groups=[2, 3, 6, 7, 10, 13], maxlag=7)
print(ll.head(4)[["cause", "effect", "lag", "F", "p", "q"]].round(3))
print("smallest q:", round(ll.q.min(), 3))
[viz.plot_lead_lag](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_lead_lag.html#gkgnet.viz.plot_lead_lag)(ll, value="q", title="Lead-lag tests: BH-adjusted q (row leads column)")

```

![Lead-lag tests: BH-adjusted q (row leads column)](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_04_lead_lag_001.png)

```
   cause  effect  lag      F      p      q
0      2       6    3  3.902  0.009  0.144
1     13       6    3  3.737  0.011  0.144
2      6       7    3  3.565  0.014  0.144
3      7       6    3  3.293  0.021  0.155
smallest q: 0.144

<Axes: title={'left': 'Lead-lag tests: BH-adjusted q (row leads column)'}, xlabel='effect (SDG)', ylabel='cause (SDG)'>

```

## Cross-correlation

The same question for one pair, without a model: correlation of the differenced log shares of water and climate (weekday-adjusted) at lags of up to two weeks. The largest correlation is at lag zero; the next one, at a lag of one week, is a remnant of the weekly rhythm, not a lead.

```Python
adj = [ts.weekday_adjust](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.weekday_adjust.html#gkgnet.timeseries.weekday_adjust)(share)
cc = [ts.cross_correlation](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.cross_correlation.html#gkgnet.timeseries.cross_correlation)(adj[6], adj[13], maxlag=14)
[viz.plot_cross_correlation](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_cross_correlation.html#gkgnet.viz.plot_cross_correlation)(cc, n=len(share) - 1, title="Water (SDG 6) and climate (SDG 13)")

```

![Water (SDG 6) and climate (SDG 13)](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_04_lead_lag_002.png)

```
<Axes: title={'left': 'Water (SDG 6) and climate (SDG 13)'}, xlabel='lag k (days); k > 0: first series leads', ylabel='correlation'>

```

## Parameter study: the maximal lag

The conclusion does not depend on how far back the models look.

```Python
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(4.6, 2.8))
lags = [1, 3, 7, 14, 21]
qmin = [[ts.lead_lag](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.lead_lag.html#gkgnet.timeseries.lead_lag)(share, groups=[2, 3, 6, 7, 10, 13], maxlag=L).q.min() for L in lags]
ax.plot(lags, qmin, marker="o", ms=4, color=[viz.BRAND](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.BRAND))
ax.axhline(0.05, color=[viz.OKABE_ITO](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.OKABE_ITO)[1], lw=0.8, ls="--")
ax.text(lags[-1], 0.055, "q = 0.05", ha="right", fontsize=7, color=[viz.OKABE_ITO](https://complexsystemsintelligence.github.io/gkgnet/api/viz.html#gkgnet.viz.OKABE_ITO)[1])
ax.set_xlabel("maximal lag (days)", fontsize=8)
ax.set_ylabel("smallest q of 30 pairs", fontsize=8)
ax.set_ylim(0, max(0.3, max(qmin) * 1.1))
[viz.finish](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.finish.html#gkgnet.viz.finish)(ax, grid="both")
print(dict(zip(lags, [round(float(q), 3) for q in qmin])))
[plt.show](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.show.html#matplotlib.pyplot.show)()

```

![plot 04 lead lag](https://complexsystemsintelligence.github.io/gkgnet/_images/sphx_glr_plot_04_lead_lag_003.png)

```
{1: 0.652, 3: 0.144, 7: 0.144, 14: 0.144, 21: 0.144}

```

**Total running time of the script:** (0 minutes 1.138 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
