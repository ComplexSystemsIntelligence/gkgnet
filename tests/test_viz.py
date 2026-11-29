"""Smoke tests of the figure functions and of the version 1.0 plotting aliases."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import networkx as nx  # noqa: E402
import pytest  # noqa: E402

from gkgnet import (  # noqa: E402
    costs,
    plotting,  # noqa: E402
    sdg_lens,
    viz,
)
from gkgnet import datasets as ds  # noqa: E402
from gkgnet import hypergraph as hg  # noqa: E402
from gkgnet import interlink as il  # noqa: E402
from gkgnet import multilayer as ml  # noqa: E402
from gkgnet import network as nw  # noqa: E402
from gkgnet import timeseries as ts  # noqa: E402


@pytest.fixture(scope="module")
def tables():
    months = sorted(ds.monthly(complete_only=True).month.unique())
    return ds.monthly(), ds.sdg_pairs(), ds.daily(), months


def _ok(obj):
    assert obj is not None
    plt.close("all")


def test_attention_views(tables):
    m, p, d, months = tables
    _ok(viz.plot_share_heatmap(m, "HU", months=months))
    _ok(viz.plot_weekday_profile(d, "WORLD", 6))
    share = ts.weekday_adjust(ts.shares(d, "WORLD"))
    _ok(viz.plot_share_lines(share, [2, 6], events=[("2026-07-01", "2026-07-10", "x")]))
    _ok(viz.plot_anomalies(ts.anomalies(share[13])))
    _ok(viz.plot_lead_lag(ts.lead_lag(ts.shares(d, "WORLD"), [6, 13], maxlag=2)))
    _ok(viz.plot_cross_correlation(ts.cross_correlation(share[6], share[13], 5), n=300))


def test_interlink_views(tables):
    m, p, d, months = tables
    t = il.pair_table(p, m, "WORLD", months)
    _ok(viz.plot_induced_share(t))
    _ok(viz.plot_lift_comparison(t))
    _ok(viz.plot_matrix(il.matrix(t), annotate=True, label="NPMI"))
    _ok(viz.plot_goal_network(il.matrix(t), 0.2))
    _ok(viz.plot_emerging(il.emerging(p, m, "2026-08")))
    _ok(viz.plot_contrast(il.contrast(p, m, "HU", "EU27", months)))


def test_country_hypergraph_topic_pipeline_views(tables):
    m, p, d, months = tables
    P = ml.profiles(m, months=months, min_articles=50000)
    _ok(viz.plot_relative_attention(ml.relative_attention(P), ["HU", "EU27"]))
    _ok(viz.plot_similar_units(ml.similarity(P), "HU"))
    L = ml.layers(ds.country_edges(), groups=(0, 6, 7))
    _ok(viz.plot_layer_overlap(ml.layer_overlap(L, top=50)))
    _ok(viz.plot_participation(ml.participation(L)))
    H = hg.from_sets(ds.sdg_sets())
    _ok(viz.plot_set_sizes(H))
    _ok(viz.plot_itemsets(hg.supports(H, max_size=2, min_support=0.2)))
    _ok(viz.plot_higher_order_gain(H, [(6, 7, 13), (2, 6, 7)]))
    lens = sdg_lens()
    e = nw.topic_edge_table(ds.topic_edges(), ds.topic_nodes(), codes=lens.group_codes([6]))
    _ok(viz.plot_confidence(e))
    G = nx.from_pandas_edgelist(nw.top_k_backbone(nw.add_normalisations(e, n=1.0), k=1), "Source", "Target",
                                edge_attr="COSINE")
    _ok(viz.plot_topic_backbone(G, ds.topic_nodes().set_index("code").n.to_dict(), {}))
    _ok(viz.plot_lens_breadth(lens))
    _ok(viz.plot_column_costs())
    _ok(viz.plot_cost_scenarios(costs.scenario_table()))
    s = ds.sample_reference()
    _ok(viz.plot_equivalence(s.n, s.n))


def test_plotting_aliases(tables):
    m, p, d, months = tables
    share = ts.shares(d, "WORLD")
    _ok(plotting.share_lines(share, [6, 13]))
    t = il.pair_table(p, m, "WORLD", months)
    _ok(plotting.matrix_heatmap(il.matrix(t), vmax=0.8))
    _ok(plotting.goal_network(il.matrix(t), 0.3, seed=1))
    R = ml.relative_attention(ml.profiles(m, months=months, min_articles=50000))
    _ok(plotting.rai_bars(R, ["HU", "V4"], title="x"))
    assert plotting.sdg_label(6, 10).endswith("…")
