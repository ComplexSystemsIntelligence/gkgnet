import numpy as np
import pandas as pd

from gkgnet import datasets as ds
from gkgnet import hypergraph as HG
from gkgnet import interlink as IL
from gkgnet import multilayer as ML
from gkgnet import timeseries as TS


def test_pair_table_independence():
    months = ["2026-01"]
    N, na, nb = 100000, 20000, 10000
    monthly = pd.DataFrame({"month": "2026-01", "unit": "WORLD", "sdg": [0, 1, 2], "n": [N, na, nb]})
    pairs = pd.DataFrame({"month": months, "region": "WORLD", "sdg_a": [1], "sdg_b": [2], "n": [na * nb // N],
                          "n_supported": [na * nb // N], "tone": [0.0]})
    t = IL.pair_table(pairs, monthly, "WORLD")
    assert abs(t["lift"].iloc[0] - 1) < 1e-9 and abs(t["npmi"].iloc[0]) < 1e-9 and abs(t["g2"].iloc[0]) < 1e-6


def test_real_pairs_consistency():
    m, p = ds.monthly(), ds.sdg_pairs()
    t = IL.pair_table(p, m, "WORLD")
    assert len(t) == 136 and (t["n_supported"] <= t["n"]).all()
    assert t["npmi"].between(-1, 1).all()
    M = IL.matrix(t, "npmi_sup")
    assert np.allclose(M.fillna(0).values, M.fillna(0).values.T)


def test_weekday_adjust_and_anomaly():
    idx = pd.date_range("2026-01-05", periods=140, freq="D")
    base = 0.2 * np.where(idx.dayofweek >= 5, 1.3, 1.0)
    x = pd.Series(base, index=idx)
    adj = TS.weekday_adjust(x)
    assert adj.std() < 1e-9
    noisy = pd.Series(1 + 0.01 * np.random.default_rng(0).standard_normal(140), index=idx)
    noisy.iloc[100] = 1.3
    a = TS.anomalies(noisy)
    assert a["flag"].iloc[100] and a["flag"].sum() <= 3


def test_granger_detects_lead():
    rng = np.random.default_rng(1)
    n = 400
    x = rng.standard_normal(n)
    y = np.zeros(n)
    for t in range(2, n):
        y[t] = 0.3 * y[t - 1] + 0.8 * x[t - 2] + 0.3 * rng.standard_normal()
    r = TS.granger(pd.Series(x), pd.Series(y), maxlag=5)
    assert r["p"] < 1e-6 and r["lag"] >= 2
    r2 = TS.granger(pd.Series(y), pd.Series(x), maxlag=5)
    assert r2["p"] > 0.01


def test_bh():
    q = TS.bh([0.01, 0.04, 0.03, 0.5])
    assert np.all(q >= np.array([0.01, 0.04, 0.03, 0.5]) - 1e-12) and q[0] == 0.04


def test_multilayer():
    m = ds.monthly()
    P = ML.profiles(m, min_articles=100000)
    assert {"WORLD", "HU", "EU27"} <= set(P.index)
    R = ML.relative_attention(P)
    assert np.allclose(R.loc["WORLD"], 1)
    L = ML.layers(ds.country_edges(), groups=(2, 6))
    part = ML.participation(L)
    assert part.dropna().between(0, 1 + 1e-12).all()
    O = ML.layer_overlap(L, top=50)
    assert O.loc[2, 2] == 1 and 0 <= O.loc[2, 6] <= 1


def test_hypergraph_closed():
    H = pd.DataFrame({"sdgs": [(1, 2), (1, 2, 3), (3,)], "size": [2, 3, 1], "n": [5, 5, 10], "tone": 0.0})
    sup = HG.supports(H, max_size=3, min_support=0.0)
    s = dict(zip(sup["itemset"], sup["support"]))
    assert s[(1,)] == s[(1, 2)] == 0.5 and s[(3,)] == 0.75
    cl = set(HG.closed(sup)["itemset"])
    assert (1, 2) in cl and (1,) not in cl and (3,) in cl and (1, 2, 3) in cl


def test_datasets_shapes():
    assert ds.daily()["date"].nunique() == 393
    assert set(ds.daily()["region"]) == set(ds.REGIONS)
    assert ds.topic_nodes()["code"].nunique() == 852
    assert ds.sdg_sets()["size"].max() <= 17
