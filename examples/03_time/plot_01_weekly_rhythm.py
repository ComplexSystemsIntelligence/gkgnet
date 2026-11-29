"""
The weekly rhythm of the news
=============================

Daily counts of SDG-coded articles follow the production cycle of the news industry more than
attention to the goals. Shares remove most of it, but not all: the *composition* of weekend news
differs too. This example measures both profiles and removes the weekday effect multiplicatively.
"""

# %%
# Volume and share
# ----------------
import matplotlib.pyplot as plt

from gkgnet import datasets as ds
from gkgnet import timeseries as ts
from gkgnet import viz

# [snippet:profile]
daily = ds.daily()
total = daily[(daily.region == "WORLD") & (daily.sdg == 0)].set_index("date").n
share = ts.shares(daily, "WORLD")                 # date x goal, share of SDG-coded articles
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
print("volume:", dict(zip(days, (100 * (ts.weekday_profile(total) - 1)).round(1))))
print("SDG 6: ", dict(zip(days, (100 * (ts.weekday_profile(share[6]) - 1)).round(1))))
# [/snippet:profile]

viz.plot_weekday_profile(daily, region="WORLD", goal=6)

# %%
# Removing the profile
# --------------------
# ``weekday_adjust`` divides every series by its mean weekday profile (mean one), so the level of
# the series is kept and only the calendar effect is removed.
# [snippet:adjust]
adjusted = ts.weekday_adjust(share)
print(dict(zip(days, ts.weekday_profile(adjusted[6]).round(3))))     # flat after adjustment
# [/snippet:adjust]

# %%
# Parameter study: the goal
# -------------------------
# Weekday profiles of the shares of all 17 goals. Water gains most at weekends, while reduced
# inequalities, decent work and gender equality lose most: each goal needs its own adjustment.
prof = share.apply(ts.weekday_profile)
fig, ax = plt.subplots(figsize=(7.6, 3.0))
im = ax.imshow(100 * (prof.T.values - 1), cmap=viz.DIVERGING, vmin=-12, vmax=12, aspect="auto")
ax.set_yticks(range(17), [viz.sdg_label(g, 26) for g in prof.columns], fontsize=7)
ax.set_xticks(range(7), days, fontsize=8)
cb = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.02)
cb.set_label("% vs weekly mean", fontsize=8)
viz.finish(ax, "Weekday profile of each goal's share", grid=None)
plt.show()
