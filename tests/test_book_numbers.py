"""Every number quoted in the book's case studies, recomputed from the bundled data."""
import numpy as np
import pytest

from gkgnet import datasets as ds
from gkgnet import hypergraph as HG
from gkgnet import interlink as IL
from gkgnet import multilayer as ML
from gkgnet import timeseries as TS
from gkgnet.lens import sdg_lens

FULL12 = ["2025-11", "2025-12"] + [f"2026-{m:02d}" for m in range(1, 11)]


@pytest.fixture(scope="module")
def data():
    return ds.monthly(), ds.sdg_pairs(), ds.daily()


def test_volumes(data):
    m, p, d = data
    assert m[(m.unit == "WORLD") & (m.sdg == 0)].n.sum() == 79_873_737
    t = IL.pair_table(p, m, "WORLD", FULL12)
    assert int(t.N.iloc[0]) == 74_692_657
    for reg, n in {"EU27": 20_177_942, "V4": 2_114_354, "HU": 614_182}.items():
        assert int(IL.pair_table(p, m, reg, FULL12).N.iloc[0]) == n


def test_lens_counts():
    k = np.array([bin(x).count("1") for x in sdg_lens().masks.values()])
    assert (k == 1).sum() == 811 and (k == 2).sum() == 203 and (k == 3).sum() == 64 and (k >= 4).sum() == 42


def test_weekday_and_season(data):
    m, p, d = data
    tot = d[(d.region == "WORLD") & (d.sdg == 0)].set_index("date").n
    prof = 100 * (TS.weekday_profile(tot) - 1)
    assert round(prof[2]) == 19 and round(prof[6]) == -38
    sh = TS.shares(d, "WORLD")
    assert round(100 * sh.loc["2026-07-01":"2026-08-31", 6].mean(), 1) == 21.1
    assert round(100 * sh.loc["2025-11-01":"2026-02-28", 6].mean(), 1) == 16.3


def test_interlinks(data):
    m, p, d = data
    t = IL.pair_table(p, m, "WORLD", FULL12).set_index(["sdg_a", "sdg_b"])
    assert round(1 - t.n_supported.sum() / t.n.sum(), 3) == 0.046
    assert round(t.loc[(6, 7), "induced_share"], 2) == 0.45 and round(t.loc[(6, 7), "lift"], 2) == 2.58
    assert round(t.loc[(6, 7), "lift_sup"], 2) == 1.43
    assert round(t.loc[(2, 3), "npmi_sup"], 2) == 0.80 and round(t.loc[(7, 13), "npmi_sup"], 2) == 0.64
    hu = IL.pair_table(p, m, "HU", FULL12).set_index(["sdg_a", "sdg_b"])
    eu = IL.pair_table(p, m, "EU27", FULL12).set_index(["sdg_a", "sdg_b"])
    assert round(hu.loc[(7, 13), "npmi_sup"], 2) == 0.71 and round(eu.loc[(7, 13), "npmi_sup"], 2) == 0.61


def test_lead_lag_not_significant(data):
    m, p, d = data
    ll = TS.lead_lag(TS.shares(d, "WORLD"), [2, 3, 6, 7, 10, 13], maxlag=7)
    assert ll.q.min() >= 0.14


def test_countries_and_hypergraph(data):
    m, p, d = data
    R = ML.relative_attention(ML.profiles(m, months=FULL12, min_articles=50000))
    assert round(R.loc["HU", 7], 2) == 1.46 and round(R.loc["HU", 5], 2) == 0.65
    H = HG.from_sets(ds.sdg_sets())
    assert round(HG.higher_order_gain(H, (6, 7, 13)), 2) == 0.49
    N = m[(m.unit == "WORLD") & (m.sdg == 0)].n.sum()
    assert round(HG.coverage(ds.sdg_sets(), N), 3) == 0.965


# --- numbers of the redesigned book (version 1.1) -----------------------------------------------
def test_lens_breadth_and_share(data):
    m, p, d = data
    lens = sdg_lens()
    n_topics = {g: len(lens.group_codes([g])) for g in range(1, 18)}
    assert n_topics[8] == 185 and n_topics[5] == 39
    w = m[(m.unit == "WORLD") & m.month.isin(FULL12)].groupby("sdg").n.sum()
    share = w.drop(index=0) / w[0]
    r = np.corrcoef(np.log([n_topics[g] for g in share.index]), share.values)[0, 1]
    assert round(r, 2) == 0.46


def test_anomalies_and_lead_lag_details(data):
    m, p, d = data
    sh = TS.weekday_adjust(TS.shares(d, "WORLD"))
    a = TS.anomalies(sh[13])
    assert int(a.flag.sum()) == 12
    top = a[a.flag].sort_values("z", ascending=False)
    assert str(top.index[0].date()) == "2026-11-22" and round(top.z.iloc[0], 1) == 5.0
    assert int(TS.anomalies(sh[13], threshold=2.5).flag.sum()) == 38
    a2 = TS.anomalies(sh[2])
    top2 = a2[a2.flag].sort_values("z", ascending=False)
    assert str(top2.index[0].date()) == "2026-01-03" and round(top2.z.iloc[0], 1) == 7.8
    ll = TS.lead_lag(TS.shares(d, "WORLD"), [2, 3, 6, 7, 10, 13], maxlag=7)
    assert (ll.cause.iloc[0], ll.effect.iloc[0], ll.lag.iloc[0]) == (2, 6, 3) and round(ll.p.iloc[0], 3) == 0.009
    cc = TS.cross_correlation(sh[6], sh[13], 14)
    assert round(cc[0], 2) == 0.29 and round(cc[7], 2) == 0.14


def test_interlink_details(data):
    from scipy.stats import spearmanr

    m, p, d = data
    t = IL.pair_table(p, m, "WORLD", FULL12)
    ti = t.set_index(["sdg_a", "sdg_b"])
    assert round(ti.loc[(9, 12), "npmi_sup"], 2) == 0.59 and round(ti.loc[(2, 13), "npmi_sup"], 2) == 0.14
    assert round(ti.loc[(6, 13), "npmi_sup"], 2) == 0.31 and round(ti.loc[(12, 17), "npmi_sup"], 2) == 0.51
    r_raw, r_sup = t.npmi.rank(ascending=False), t.npmi_sup.rank(ascending=False)
    k = t.index[(t.sdg_a == 16) & (t.sdg_b == 17)][0]
    assert (r_raw[k], r_sup[k]) == (21, 129)
    assert round(spearmanr(t.npmi, t.npmi_sup)[0], 2) == 0.94
    hu = IL.pair_table(p, m, "HU", FULL12).set_index(["sdg_a", "sdg_b"])
    assert round(hu.loc[(2, 6), "npmi_sup"], 2) == 0.19 and round(hu.loc[(6, 13), "npmi_sup"], 2) == 0.24
    ct = IL.contrast(p, m, "HU", "EU27", FULL12)
    assert tuple(ct.iloc[0][["sdg_a", "sdg_b"]]) == (3, 15) and tuple(ct.iloc[-1][["sdg_a", "sdg_b"]]) == (7, 15)
    counts = [int((IL.pair_table(p, m, r, FULL12).npmi_sup >= 0.1).sum()) for r in ("WORLD", "EU27", "V4", "HU")]
    assert counts == [40, 42, 40, 53]
    base = [x for x in FULL12 if x < "2026-06"]
    e = IL.emerging(p, m, "2026-08", baseline=base).set_index(["sdg_a", "sdg_b"])
    assert round(100 * (np.exp(e.loc[(6, 14), "log_ratio"]) - 1)) == 37


def test_country_and_layer_details(data):
    m, p, d = data
    R = ML.relative_attention(ML.profiles(m, months=FULL12, min_articles=50000))
    assert round(R.loc["V4", 7], 2) == 1.24 and round(R.loc["V4", 5], 2) == 0.55
    assert round(R.loc["EU27"].min(), 2) == 0.95 and round(R.loc["EU27"].max(), 2) == 1.11
    P = ML.profiles(m, months=FULL12, min_articles=50000).drop(index=["WORLD", "EU27", "V4"])
    assert len(P) == 151
    S = ML.similarity(P)
    assert list(S.loc["HU"].drop("HU").nlargest(5).index) == ["RS", "UP", "BO", "AJ", "AM"]
    L = ML.layers(ds.country_edges(), groups=(0, 2, 6, 7, 13))
    O = ML.layer_overlap(L, top=200)
    assert round(O.loc[7, 13], 2) == 0.90 and round(O.loc[2, 6], 2) == 0.69
    part = ML.participation({g: L[g] for g in (2, 6, 7, 13)})
    assert round(part["HU"], 3) == 0.967


def test_hypergraph_and_topic_details():
    from gkgnet import network as NW

    H = HG.from_sets(ds.sdg_sets())
    sd = HG.size_distribution(H)
    assert round(sd[1], 3) == 0.137 and len(H) == 3661
    sup = HG.supports(H, max_size=4, min_support=0.05)
    assert len(sup) == 483 and len(HG.closed(sup)) == 481
    gains = {t: round(HG.higher_order_gain(H, t), 2) for t in [(6, 13, 14), (2, 6, 13), (2, 6, 7)]}
    assert gains == {(6, 13, 14): 0.55, (2, 6, 13): 0.79, (2, 6, 7): 0.99}
    lens = sdg_lens()
    e = NW.flag_implied(NW.topic_edge_table(ds.topic_edges(), ds.topic_nodes(), codes=lens.group_codes([6])),
                        threshold=0.9)
    assert len(e) == 244 and int(e.IMPLIED.sum()) == 60
    assert round(100 * e.loc[e.IMPLIED, "Weight"].sum() / e.Weight.sum(), 1) == 64.5
    kept = NW.add_normalisations(e[~e.IMPLIED], n=1.0)
    bb = NW.top_k_backbone(kept, k=2, score="COSINE")
    nodes = set(bb.Source) | set(bb.Target)
    assert (len(nodes), len(bb)) == (31, 81)


def test_reproduction_2019():
    from gkgnet import validate

    rep = ds.reproduction_2019().set_index("fips")
    r = validate.compare_totals(rep.sample_total.dropna(), rep.published_total.dropna(), scale=365 / 12)
    assert r["n_common"] == 254 and round(r["spearman"], 3) == 0.996 and round(r["aggregate_ratio"], 3) == 0.969
    w = validate.compare_totals(rep.sample_water.dropna(), rep.published_water.dropna(), scale=365 / 12)
    assert round(w["spearman"], 3) == 0.989
    assert int(rep.loc["HU", "sample_total"] * 365 / 12) == 724_829 and int(rep.loc["HU", "published_total"]) == 733_408
