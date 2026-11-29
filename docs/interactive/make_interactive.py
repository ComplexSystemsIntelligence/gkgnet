"""Build the interactive gallery pages (plotly) from the bundled data.

python docs/gallery/make_interactive.py -> docs/_static/interactive/*.html
"""
from __future__ import annotations

import warnings
from pathlib import Path

import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from gkgnet import datasets as ds
from gkgnet import geo
from gkgnet import hypergraph as HG
from gkgnet import interlink as IL
from gkgnet import multilayer as ML
from gkgnet import timeseries as TS
from gkgnet.lens import SDG_COLORS, SDG_LINE_COLORS, SDG_NAMES

warnings.filterwarnings("ignore")
OUT = Path(__file__).resolve().parents[1] / "_static" / "interactive"
OUT.mkdir(parents=True, exist_ok=True)
PE = "#285780"
FONT = dict(family="IBM Plex Sans, Helvetica, Arial, sans-serif", size=13, color="#222")
REG = {"WORLD": "World", "EU27": "EU27", "V4": "Visegrád Group", "HU": "Hungary"}
FULL12 = ["2025-11", "2025-12"] + [f"2026-{m:02d}" for m in range(1, 11)]
CONFIG = {"displaylogo": False, "responsive": True}


def layout(fig, title, height=560):
    fig.update_layout(title=dict(text=title, x=0.01, font=dict(size=16, color=PE)), font=FONT, height=height,
                      plot_bgcolor="white", paper_bgcolor="white", margin=dict(l=60, r=30, t=70, b=50),
                      hoverlabel=dict(font=FONT, bgcolor="white"))
    fig.update_xaxes(showgrid=True, gridcolor="#eee", zeroline=False, linecolor="#999")
    fig.update_yaxes(showgrid=True, gridcolor="#eee", zeroline=False, linecolor="#999")
    return fig


def write(fig, name):
    cfg = dict(CONFIG, topojsonURL="topojson/")   # self-hosted map geometry (sane-topojson, MIT)
    fig.write_html(OUT / f"{name}.html", include_plotlyjs="directory", full_html=True, config=cfg)
    print("wrote", name)


m, p, d = ds.monthly(), ds.sdg_pairs(), ds.daily()

# 1 attention explorer: 17 goals x 4 regions, weekday-adjusted 7-day mean
fig = go.Figure()
vis = []
for ri, reg in enumerate(REG):
    sh = TS.weekday_adjust(TS.shares(d, reg)).rolling(7, center=True).mean() * 100
    for g in range(1, 18):
        fig.add_trace(go.Scatter(x=sh.index, y=sh[g].round(2), name=f"{g} {SDG_NAMES[g]}", mode="lines",
                                 line=dict(color=SDG_LINE_COLORS[g], width=2), visible=(ri == 0) and g in (2, 6, 7, 13) or ((ri == 0) and "legendonly"),
                                 hovertemplate="%{x|%d %b %Y}<br>SDG " + str(g) + ": %{y:.1f}%<extra></extra>"))
buttons = []
for ri, reg in enumerate(REG):
    v = []
    for rj in range(len(REG)):
        for g in range(1, 18):
            v.append((True if g in (2, 6, 7, 13) else "legendonly") if rj == ri else False)
    buttons.append(dict(label=REG[reg], method="update", args=[{"visible": v}]))
fig.update_layout(updatemenus=[dict(buttons=buttons, x=1.0, xanchor="right", y=1.12, direction="down")])
fig.update_yaxes(title="% of SDG-coded articles")
layout(fig, "Attention to the 17 goals (weekday-adjusted, 7-day mean) — click legend entries to add goals", 600)
write(fig, "attention_explorer")

# 2 interlinkage heatmap with region and raw/supported switch
fig = go.Figure()
combos = [(r, v) for r in REG for v in ("npmi_sup", "npmi")]
for i, (reg, val) in enumerate(combos):
    t = IL.pair_table(p, m, reg, FULL12)
    M = IL.matrix(t, val)
    n = IL.matrix(t, "n_supported" if val == "npmi_sup" else "n")
    txt = [[f"SDG {a} – SDG {b}<br>NPMI {M.loc[a, b]:.3f}<br>articles {int(n.loc[a, b]):,}" if a != b else SDG_NAMES[a]
            for b in M.columns] for a in M.index]
    fig.add_trace(go.Heatmap(z=M.values.round(3), x=[str(c) for c in M.columns], y=[str(c) for c in M.index],
                             zmin=-0.8, zmax=0.8, colorscale="RdBu_r", text=txt, hoverinfo="text",
                             colorbar=dict(title="NPMI"), visible=(i == 0)))
buttons = [dict(label=f"{REG[r]} · {'content-supported' if v == 'npmi_sup' else 'all co-occurrence'}", method="update",
                args=[{"visible": [j == i for j in range(len(combos))]}]) for i, (r, v) in enumerate(combos)]
fig.update_layout(updatemenus=[dict(buttons=buttons, x=1.0, xanchor="right", y=1.12)])
fig.update_yaxes(autorange="reversed", title="SDG", scaleanchor="x")
fig.update_xaxes(title="SDG")
layout(fig, "Normalised PMI of goal pairs, twelve complete months", 680)
write(fig, "interlinkage_matrix")

# 3 relative attention map for any goal
cc = geo.countries().set_index("fips")
P = ML.profiles(m, months=FULL12, min_articles=20000)
R = ML.relative_attention(P)
R = R[R.index.isin(cc.index) & (R.index != 'AY')]   # Antarctica left out of the map
iso = cc.loc[R.index, "iso3"]
fig = go.Figure()
for g in range(1, 18):
    z = np.log2(R[g])
    fig.add_trace(go.Choropleth(locations=iso.values, z=z.round(3), zmin=-1.5, zmax=1.5, colorscale="RdBu_r",
                                text=[f"{cc.loc[f, 'name']}<br>RAI {R.loc[f, g]:.2f}" for f in R.index], hoverinfo="text",
                                colorbar=dict(title="log2 RAI"), visible=(g == 7), marker_line_color="white", marker_line_width=.4))
buttons = [dict(label=f"SDG {g} {SDG_NAMES[g]}", method="update", args=[{"visible": [h == g for h in range(1, 18)]}]) for g in range(1, 18)]
fig.update_layout(updatemenus=[dict(buttons=buttons, x=0.0, xanchor="left", y=1.02, active=6)],
                  geo=dict(showframe=False, showcoastlines=False, bgcolor="white", fitbounds=False,
                           projection=dict(type="natural earth", rotation=dict(lon=10)),
                           lonaxis=dict(range=[-170, 190]), lataxis=dict(range=[-56, 84])))
layout(fig, "Relative attention to a goal by country (red: over-, blue: under-represented)", 600)
write(fig, "relative_attention_map")

# 4 goal networks, threshold slider, world vs Hungary
fig = make_subplots(rows=1, cols=2, subplot_titles=("World", "Hungary"))
ang = {g: np.pi / 2 - 2 * np.pi * (g - 1) / 17 for g in range(1, 18)}
xy = {g: (np.cos(a), np.sin(a)) for g, a in ang.items()}
ths = [0.1, 0.15, 0.2, 0.3]
traces_per = []
for ti, th in enumerate(ths):
    cnt = 0
    for col, reg in enumerate(["WORLD", "HU"], start=1):
        t = IL.pair_table(p, m, reg, FULL12)
        for _, r in t[t.npmi_sup >= th].iterrows():
            a, b = int(r.sdg_a), int(r.sdg_b)
            fig.add_trace(go.Scatter(x=[xy[a][0], xy[b][0]], y=[xy[a][1], xy[b][1]], mode="lines",
                                     line=dict(width=1 + 8 * r.npmi_sup, color="rgba(90,90,90,.45)"), hoverinfo="text",
                                     text=f"SDG {a} – {b}: NPMI {r.npmi_sup:.2f}", showlegend=False, visible=(ti == 1)),
                          row=1, col=col)
            cnt += 1
    traces_per.append(cnt)
for col in (1, 2):
    fig.add_trace(go.Scatter(x=[xy[g][0] for g in range(1, 18)], y=[xy[g][1] for g in range(1, 18)], mode="markers+text",
                             marker=dict(size=26, color=[SDG_COLORS[g] for g in range(1, 18)], line=dict(color="white", width=1)),
                             text=[str(g) for g in range(1, 18)], textfont=dict(color="white", size=11),
                             hovertext=[SDG_NAMES[g] for g in range(1, 18)], hoverinfo="text", showlegend=False), row=1, col=col)
steps = []
for ti, th in enumerate(ths):
    v = []
    for tj, c in enumerate(traces_per):
        v += [tj == ti] * c
    v += [True, True]
    steps.append(dict(label=f"{th:.2f}", method="update", args=[{"visible": v}]))
fig.update_layout(sliders=[dict(active=1, steps=steps, currentvalue=dict(prefix="NPMI ≥ "), x=.1, len=.8)])
fig.update_xaxes(visible=False)
fig.update_yaxes(visible=False, scaleanchor="x")
layout(fig, "Goal networks of content-supported NPMI", 600)
write(fig, "goal_networks")

# 5 goal sets (hyperedges)
H = HG.from_sets(ds.sdg_sets()).head(30)
fig = go.Figure(go.Bar(y=[" · ".join(map(str, s)) for s in H.sdgs][::-1], x=H.n[::-1], orientation="h", marker_color=PE,
                       hovertemplate="goals %{y}<br>%{x:,} articles<extra></extra>"))
fig.update_xaxes(title="articles, 1 Nov 2025 – 28 Nov 2026")
layout(fig, "The 30 most frequent goal combinations (hyperedges), worldwide", 760)
write(fig, "goal_sets")
