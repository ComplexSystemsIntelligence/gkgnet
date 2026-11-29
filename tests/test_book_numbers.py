"""Every number quoted in the book's case studies, recomputed from the bundled data."""
import numpy as np
import pytest

from gkgnet import datasets as ds, hypergraph as HG, interlink as IL, multilayer as ML, timeseries as TS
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
