import networkx as nx
import numpy as np
import pandas as pd

from gkgnet import network as N
from gkgnet import reference as R


def test_normalisations_formulas():
    e = pd.DataFrame({"Source": [1], "Target": [2], "Weight": [10], "SOURCE_TOTAL": [20], "TARGET_TOTAL": [40], "N_DOCS": [100]})
    out = N.add_normalisations(e).iloc[0]
    assert np.isclose(out.JACCARD, 10 / 50) and np.isclose(out.COSINE, 10 / np.sqrt(800))
    assert np.isclose(out.LIFT, 10 * 100 / 800) and np.isclose(out.PMI, np.log(1.25)) and np.isclose(out.CONF_MAX, 0.5)


def test_taxonomy_implied_edges_detected(slim):
    tn = R.topic_network(slim, [137, 139, 140, 1199, 2003])
    f = N.flag_implied(tn).set_index(["Source", "Target"])
    # 2003 always implies 139, 1199 and 137 in the synthetic hierarchy
    assert f.loc[(139, 2003), "IMPLIED"] and f.loc[(1199, 2003), "IMPLIED"] and f.loc[(137, 2003), "IMPLIED"]
    assert f.loc[(139, 2003), "IMPLIES"] == "2003->139"
    # 137-140 is a genuine (partial) co-occurrence, not an implication
    assert not f.loc[(137, 140), "IMPLIED"]


def test_disparity_filter_star():
    G = nx.Graph()
    G.add_edge("h", "a", weight=100)
    for x in "bcdefghij":
        if x != "h":
            G.add_edge("h", x, weight=1)
    H = N.disparity_filter(G, alpha=0.05)
    assert H.has_edge("h", "a")
    assert H.number_of_nodes() == G.number_of_nodes()


def test_graph_and_gexf(tmp_path, slim):
    cn = R.country_network(slim, None, "all")
    G = N.to_graph(cn)
    assert G.number_of_edges() == len(cn) and all("weight" in d for *_, d in G.edges(data=True))
    N.export_gexf(G, tmp_path / "g.gexf")
    assert nx.read_gexf(tmp_path / "g.gexf").number_of_edges() == len(cn)
