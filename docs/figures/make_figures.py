"""Build every static figure of the book and the documentation from the bundled data.

python docs/figures/make_figures.py  ->  docs/_static/figures/*.pdf (book) and *.png (web)
"""
from __future__ import annotations

import os
import sys
import warnings
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import networkx as nx
import numpy as np
import pandas as pd

from gkgnet import datasets as ds, interlink as IL, timeseries as TS, multilayer as ML, hypergraph as HG
from gkgnet import network as NW, geo
from gkgnet.lens import SDG_COLORS, SDG_LINE_COLORS, SDG_NAMES, sdg_lens
from gkgnet import plotting as P

warnings.filterwarnings("ignore")
OUT = Path(__file__).resolve().parents[1] / "_static" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
FONTS = os.environ.get("GKGNET_FONTS", str(Path.home() / "fonts"))
for f in Path(FONTS).glob("IBMPlexSans-*.ttf"):
    font_manager.fontManager.addfont(str(f))
PE_BLUE, INK, MUTED = "#285780", "#222222", "#6b6b6b"
plt.rcParams.update({
    "font.family": ["IBM Plex Sans", "DejaVu Sans"], "font.size": 9, "axes.titlesize": 10,
    "axes.edgecolor": "#9a9a9a", "axes.linewidth": .6, "axes.labelcolor": INK, "xtick.color": MUTED,
    "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.color": "#e6e6e6", "grid.linewidth": .6, "legend.frameon": False, "figure.dpi": 100,
    "savefig.bbox": "tight", "pdf.fonttype": 42,
})
NEX = [2, 6, 7, 13]
FULL12 = [f"2025-{m}" for m in ("11", "12")] + [f"2026-{m:02d}" for m in range(1, 11)]


def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf")
    fig.savefig(OUT / f"{name}.png", dpi=170)
    plt.close(fig)
    print("wrote", name)


m, p, d = ds.monthly(), ds.sdg_pairs(), ds.daily()

# 1 monthly share heatmap (sequential, one hue)
w = m[m.unit == "WORLD"].pivot(index="sdg", columns="month", values="n")
share = (w.drop(index=0) / w.loc[0]) * 100
fig, ax = plt.subplots(figsize=(7.6, 4.6))
im = ax.imshow(share.values, cmap="Blues", aspect="auto", vmin=0, vmax=70)
ax.set_yticks(range(17), [P.sdg_label(g, 34) for g in share.index], fontsize=7.5)
ax.set_xticks(range(share.shape[1]), [c[2:] for c in share.columns], fontsize=7.5, rotation=0)
ax.grid(False)
for i in range(share.shape[0]):
    for j in range(share.shape[1]):
        v = share.values[i, j]
        ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=6.3, color="white" if v > 42 else INK)
cb = fig.colorbar(im, ax=ax, fraction=.03, pad=.02); cb.set_label("% of SDG-coded articles", fontsize=8)
ax.set_title("Share of SDG-coded news that mentions each goal, worldwide (2026-11: 1-28 Nov)", loc="left")
save(fig, "fig_monthly_shares")

# 2 weekday profile: volume vs SDG 6 share (two panels, never two axes)
sh = TS.shares(d, "WORLD")
tot = d[(d.region == "WORLD") & (d.sdg == 0)].set_index("date").n
fig, axs = plt.subplots(1, 2, figsize=(7.6, 2.6))
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
axs[0].bar(days, 100 * (TS.weekday_profile(tot).values - 1), color=PE_BLUE, width=.65)
axs[0].set_title("Volume: % vs weekly mean", loc="left"); axs[0].axhline(0, color=INK, lw=.6)
axs[1].bar(days, 100 * (TS.weekday_profile(sh[6]).values - 1), color=SDG_LINE_COLORS[6], width=.65)
axs[1].axhline(0, color=INK, lw=.6)
axs[1].set_title("SDG 6 share: % vs weekly mean", loc="left")
save(fig, "fig_weekday")

# 3 daily shares of the nexus goals, weekday-adjusted, 7-day mean
adj = TS.weekday_adjust(sh)
fig, ax = plt.subplots(figsize=(7.6, 3.4))
P.share_lines(adj, NEX, ax=ax, rolling=7)
ax.axvspan(pd.Timestamp("2025-11-10"), pd.Timestamp("2025-11-21"), color="#999", alpha=.12, lw=0)
ax.axvspan(pd.Timestamp("2026-11-09"), pd.Timestamp("2026-11-20"), color="#999", alpha=.12, lw=0)
ax.text(pd.Timestamp("2025-11-11"), ax.get_ylim()[1] * .98, "COP30", fontsize=7, color=MUTED, va="top")
ax.text(pd.Timestamp("2026-10-25"), ax.get_ylim()[1] * .98, "COP31", fontsize=7, color=MUTED, va="top")
ax.set_title("Water, food, energy and climate in the news: weekday-adjusted 7-day mean, worldwide", loc="left")
ax.legend(loc="upper center", bbox_to_anchor=(.5, -.12), fontsize=7.5, ncol=4)
save(fig, "fig_nexus_daily")

# 4 anomalies of SDG 13
a = TS.anomalies(adj[13])
fig, ax = plt.subplots(figsize=(7.6, 2.8))
ax.plot(a.index, 100 * a["value"], color=SDG_LINE_COLORS[13], lw=1.1)
ax.plot(a.index, 100 * a["median"], color=MUTED, lw=.8, ls="--", label="28-day trailing median")
f = a[a.flag]
ax.scatter(f.index, 100 * f["value"], s=22, color="#C5192D", zorder=3, label="|robust z| ≥ 3.5")
ax.set_ylabel("SDG 13 share (%)"); ax.legend(fontsize=7.5, loc="upper left")
ax.set_title("Climate action (SDG 13): robust anomalies against a trailing baseline", loc="left")
save(fig, "fig_anomaly_sdg13")

# 5 mapping-induced co-occurrence
tw = IL.pair_table(p, m, "WORLD", FULL12)
top = tw.sort_values("induced_share", ascending=False).head(12)
fig, ax = plt.subplots(figsize=(7.6, 3.2))
lab = [f"{a}–{b}" for a, b in zip(top.sdg_a, top.sdg_b)]
ax.barh(lab, 100 * top.induced_share, color=PE_BLUE, height=.62)
ax.invert_yaxis(); ax.set_xlabel("% of co-occurrence produced by one shared World Bank topic")
for y, v in enumerate(100 * top.induced_share):
    ax.text(v + .6, y, f"{v:.0f}%", va="center", fontsize=7.5, color=INK)
ax.set_title("Mapping-induced share of SDG pair co-occurrence (12 months, worldwide)", loc="left")
save(fig, "fig_induced")

# 6 raw vs supported lift
fig, ax = plt.subplots(figsize=(4.4, 4.2))
ax.scatter(tw.lift, tw.lift_sup, s=14, color=PE_BLUE, alpha=.8, edgecolor="white", lw=.4)
lim = [0.5, max(tw.lift.max(), tw.lift_sup.max()) * 1.05]
ax.plot(lim, lim, color=MUTED, lw=.7, ls="--"); ax.set_xscale("log"); ax.set_yscale("log")
from matplotlib.ticker import FuncFormatter, FixedLocator
for (a_, b_), off in zip([(13, 14), (6, 7), (1, 10)], [(6, 4), (-30, -12), (6, -10)]):
    r = tw[(tw.sdg_a == a_) & (tw.sdg_b == b_)].iloc[0]
    ax.annotate(f"{a_}–{b_}", (r.lift, r.lift_sup), xytext=off, textcoords="offset points", fontsize=7.5)
for axis in (ax.xaxis, ax.yaxis):
    axis.set_major_locator(FixedLocator([.6, 1, 1.5, 2, 3]))
    axis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    axis.set_minor_formatter(FuncFormatter(lambda v, _: ""))
ax.set_xlabel("lift, all co-occurrences"); ax.set_ylabel("lift, content-supported only")
ax.set_title("Removing mapping-induced links", loc="left")
save(fig, "fig_lift_scatter")

# 7 NPMI matrix (diverging)
M = IL.matrix(tw, "npmi_sup")
fig, ax = plt.subplots(figsize=(6.0, 5.2))
P.matrix_heatmap(M, ax=ax, vmax=.8, title="Normalised PMI of SDG pairs (content-supported, 12 months)")
ax.grid(False)
save(fig, "fig_npmi_matrix")

# 8 nexus networks world vs Hungary (all 17 goals, edges with NPMI >= 0.15)
fig, axs = plt.subplots(1, 2, figsize=(7.8, 4.0))
for ax, reg in zip(axs, ["WORLD", "HU"]):
    t = IL.pair_table(p, m, reg, FULL12)
    Mr = IL.matrix(t, "npmi_sup")
    marg = m[(m.unit == reg) & (m.month.isin(FULL12))].groupby("sdg").n.sum()
    size = (marg.drop(index=0) / marg[0]).reindex(range(1, 18)).values
    P.goal_network(Mr, .15, ax=ax, node_size=list(80 + 900 * size), title=f"{'World' if reg == 'WORLD' else 'Hungary'}: NPMI ≥ 0.15")
save(fig, "fig_networks_world_hu")

# 9 emerging pairs in July-August 2026
base = [x for x in FULL12 if x < "2026-06"]
rows = []
for mo in ["2026-07", "2026-08"]:
    e = IL.emerging(p, m, mo, baseline=base)
    e["month"] = mo; rows.append(e.head(10))
e = pd.concat(rows)
fig, axs = plt.subplots(1, 2, figsize=(7.6, 3.0), sharex=True)
for ax, (mo, g) in zip(axs, e.groupby("month")):
    g = g.sort_values("log_ratio")
    ax.barh([f"{a}–{b}" for a, b in zip(g.sdg_a, g.sdg_b)], 100 * (np.exp(g.log_ratio) - 1), color=SDG_LINE_COLORS[6], height=.6)
    ax.set_title(f"{mo}: rise vs Nov 2025 – May 2026", loc="left"); ax.set_xlabel("% change of co-occurrence rate")
save(fig, "fig_emerging_summer")

# 10 relative attention HU, V4, EU27
Pm = ML.profiles(m, months=FULL12, min_articles=50000)
R = ML.relative_attention(Pm)
fig, ax = plt.subplots(figsize=(6.4, 5.4))
units = ["HU", "V4", "EU27"]
cols = {"HU": PE_BLUE, "V4": "#9C6B1F", "EU27": "#8f8f8f"}
goals = list(range(1, 18)); h = .26
for i, u in enumerate(units):
    ax.barh(np.arange(17) + i * h, np.log2(R.loc[u, goals]), height=h, color=cols[u], label=u)
ax.axvline(0, color=INK, lw=.7); ax.set_yticks(np.arange(17) + h, [P.sdg_label(g, 30) for g in goals], fontsize=7.5)
ax.invert_yaxis(); ax.set_xlabel("log2 relative attention (share in unit / share worldwide)"); ax.legend(fontsize=8, loc="lower right")
ax.set_title("Which goals are over-represented in news about Hungary, the V4 and the EU?", loc="left")
save(fig, "fig_rai")

# 11 layer overlap + participation
L = ML.layers(ds.country_edges(), groups=(0, 2, 6, 7, 13))
O = ML.layer_overlap(L, top=200)
fig, ax = plt.subplots(figsize=(3.8, 3.3))
im = ax.imshow(O.values, cmap="Blues", vmin=.5, vmax=1); ax.grid(False)
lab = ["all", "SDG 2", "SDG 6", "SDG 7", "SDG 13"]
ax.set_xticks(range(5), lab, fontsize=7.5); ax.set_yticks(range(5), lab, fontsize=7.5)
for i in range(5):
    for j in range(5):
        ax.text(j, i, f"{O.values[i, j]:.2f}", ha="center", va="center", fontsize=7, color="white" if O.values[i, j] > .82 else INK)
ax.set_title("Overlap of the 200 strongest\ncountry links per layer (Jaccard)", loc="left")
save(fig, "fig_layer_overlap")

# 12 hypergraph: size distribution and higher-order gain
sets = ds.sdg_sets(); H = HG.from_sets(sets)
sd = HG.size_distribution(H)
fig, axs = plt.subplots(1, 2, figsize=(7.6, 2.8))
axs[0].bar(sd.index, 100 * sd.values, color=PE_BLUE, width=.7)
axs[0].set_xlabel("number of goals in an article"); axs[0].set_ylabel("% of articles")
axs[0].set_title("Size of goal sets (hyperedges)", loc="left")
triples = [(2, 6, 13), (6, 7, 13), (2, 6, 7), (2, 7, 13), (2, 3, 6), (6, 13, 14), (7, 9, 13), (9, 11, 12)]
gain = [HG.higher_order_gain(H, t) for t in triples]
axs[1].barh(["–".join(map(str, t)) for t in triples], gain, color=SDG_LINE_COLORS[13], height=.6)
axs[1].axvline(1, color=INK, lw=.7); axs[1].invert_yaxis()
axs[1].set_xlabel("observed / pairwise-predicted support"); axs[1].set_title("Higher-order gain of goal triples", loc="left")
save(fig, "fig_hypergraph")

# 13 SDG 6 topic backbone (taxonomy-implied edges removed, disparity filter)
lens = sdg_lens()
te, tn = ds.topic_edges(), ds.topic_nodes().set_index("code")
w6 = set(lens.group_codes([6]))
e6 = te[te.source.isin(w6) & te.target.isin(w6)].copy()
e6["Source"], e6["Target"], e6["Weight"] = e6.source, e6.target, e6.n
e6["SOURCE_TOTAL"], e6["TARGET_TOTAL"] = e6.source.map(tn.n), e6.target.map(tn.n)
e6 = NW.flag_implied(e6, threshold=.9)
keep = e6[~e6.IMPLIED].copy()
keep["cos"] = keep.Weight / np.sqrt(keep.SOURCE_TOTAL * keep.TARGET_TOTAL)
sel = set()
for col in ("Source", "Target"):
    for _, g in keep.groupby(col):
        sel.update(g.nlargest(2, "cos").index)
kb = keep.loc[sorted(sel)]
B = nx.from_pandas_edgelist(kb, "Source", "Target", edge_attr=["Weight", "cos"])
fig, ax = plt.subplots(figsize=(7.4, 5.8))
pos = nx.kamada_kawai_layout(B, weight=None)
mx = max(tn.n.get(n, 0) for n in B.nodes())
nsz = [25 + 520 * tn.n.get(n, 0) / mx for n in B.nodes()]
cw = np.array([d["cos"] for *_, d in B.edges(data=True)])
nx.draw_networkx_edges(B, pos, ax=ax, alpha=.45, width=.5 + 3 * cw / cw.max(), edge_color="#7a7a7a")
nx.draw_networkx_nodes(B, pos, ax=ax, node_size=nsz, node_color=SDG_LINE_COLORS[6], linewidths=.6, edgecolors="white")
big = sorted(B.nodes(), key=lambda n: -tn.n.get(n, 0))[:16]
for n in big:
    x, y = pos[n]
    ax.annotate(tn.name.get(n, str(n))[:30], (x, y), xytext=(0, 7), textcoords="offset points", ha="center",
                fontsize=6.5, color=INK, bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=.75))
ax.set_axis_off()
ax.set_title(f"SDG 6 topics: two strongest content links per topic ({B.number_of_nodes()} topics, "
             f"{B.number_of_edges()} links; {int(e6.IMPLIED.sum())} implied of {len(e6)} edges removed)", loc="left")
save(fig, "fig_sdg6_backbone")
print("implied share sdg6 edges by weight", round(e6.loc[e6.IMPLIED, "Weight"].sum() / e6.Weight.sum(), 3))
