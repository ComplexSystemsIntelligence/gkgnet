"""
The SDG lens
============

A *lens* maps GKG themes to a few analytical groups. The bundled SDG lens is the expert mapping of
1120 World Bank topics to the 17 goals (Honti et al., 2021). One topic may belong to several
goals, and goals differ widely in the number of their topics -- two facts that shape every later
statistic. The example also builds a small custom lens.
"""

# %%
# The mapping
# -----------
import collections

import matplotlib.pyplot as plt
import numpy as np

from gkgnet import custom_lens, sdg_lens, viz
from gkgnet import datasets as ds

# [snippet:lens]
lens = sdg_lens()
print(len(lens.codes), "topics,", len(lens.mapping), "topic-goal pairs")
goals_per_topic = collections.Counter(bin(m).count("1") for m in lens.masks.values())
print(sorted(goals_per_topic.items()))       # (number of goals, number of topics)
print(lens.code_labels[3199].strip(), "->", lens.bits(lens.masks[3199]))
# [/snippet:lens]

# %%
# Topics per goal
# ---------------
# Coloured: topics that belong to this goal only; grey: topics shared with other goals.
viz.plot_lens_breadth(lens, title="World Bank topics per goal in the SDG lens")

# %%
# A custom lens
# -------------
# Any mapping of up to 62 groups is a lens. Here three groups of energy topics; the same object
# drives the SQL builders, the pandas twin and every analysis.
# [snippet:custom]
energy = custom_lens("energy", {
    "renewables": [525, 528, 529, 527],
    "grids": [510, 517, 522, 524],
    "efficiency": [533, 537, 538],
})
print(energy.groups, [energy.label(g) for g in energy.groups])
print(energy.article([528, 524, 1104]))       # (codes kept, groups touched, induced sets)
# [/snippet:custom]

# %%
# Parameter study: breadth and attention
# --------------------------------------
# Is a goal frequent in the news because it is broad in the mapping? Each point is a goal: the
# number of its topics against its share of SDG-coded articles over the twelve complete months.
m = ds.monthly(complete_only=True)
w = m[m.unit == "WORLD"].groupby("sdg").n.sum()
share = 100 * w.drop(index=0) / w[0]
n_topics = np.array([len(lens.group_codes([g])) for g in share.index])
fig, ax = plt.subplots(figsize=(4.8, 3.6))
ax.scatter(n_topics, share.values, s=60, color=[viz.SDG_COLORS[g] for g in share.index], edgecolor="white")
for g, x, y in zip(share.index, n_topics, share.values):
    ax.annotate(str(g), (x, y), xytext=(4, 3), textcoords="offset points", fontsize=7.5)
r = np.corrcoef(np.log(n_topics), share.values)[0, 1]
ax.set_xscale("log")
ax.set_xlabel("topics of the goal in the lens (log scale)", fontsize=8)
ax.set_ylabel("% of SDG-coded articles", fontsize=8)
ax.set_title(f"Breadth and share of the goals (r = {r:.2f} on log breadth)", loc="left", fontsize=10)
viz.finish(ax, grid="both")
plt.show()
