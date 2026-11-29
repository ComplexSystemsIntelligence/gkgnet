import io

import pandas as pd

from gkgnet import costs, geo, taxonomy, validate

PILOT_SDG6 = ("3026,142,156,159,1798,1998,1215,139,143,144,1790,1995,1729,149,2199,2000,2003,1718,151,989,990,152,"
              "1829,590,1831,849,526,3199,527,1988,2005,2006,2007,2008,2009,2421,2860,2968,2971,2972,2978,2981,2982,"
              "2984,2985,2992,3014,3390,423,424,425,991,158,150,1462,1002,1000,1021,1063,1064,1199,1220,137,138,140,"
              "141,155,157,1731,1732,1778,1805,1874,427,2001,2002,2004")


def test_sdg6_constant_matches_pilot_extraction():
    assert sorted(int(x) for x in PILOT_SDG6.split(",")) == list(taxonomy.SDG6_CODES)
    assert len(taxonomy.SDG6_CODES) == 77


def test_load_wb_sdg_dedup_and_groups():
    tsv = ("WB_NUM\tSDG\tWB_SHORT\tWB_NAME\tWB_LVL\n2199\t6\tWB_2199_\tSanitation Engineering\t2\n"
           "2199\t6\tWB_2199_\tSanitation Engineering\t2\n137\t6\tWB_137_\tWater\t0\n137\t13\tWB_137_\tWater\t0\n")
    m = taxonomy.load_wb_sdg(io.BytesIO(tsv.encode()))
    assert len(m) == 3
    assert taxonomy.sdg_groups(m, [6, 13]) == {6: [137, 2199], 13: [137]}


def test_geo_presets_and_conflicts():
    assert geo.resolve("mendeley_scripts") == (4,)
    assert geo.resolve([4, 3, 3]) == (3, 4)
    conf = geo.fips_iso_conflicts(pd.DataFrame({"FIPS": ["HU", "XX", "FR"], "ISO_A3": ["HUN", "HUN", "FRA"]}))
    assert conf == {"HUN": ["HU", "XX"]}


def test_cost_model_reproduces_pilot_numbers():
    mend = sum(costs.COLUMN_GB_2019[c] for c in costs.MENDELEY_COLUMNS)
    slim = sum(costs.COLUMN_GB_2019[c] for c in costs.SLIM_COLUMNS)
    assert round(mend, 2) == 245.25 and round(slim, 2) == 109.39
    one_day = costs.estimate_gb(costs.SLIM_COLUMNS, "2019-06-15", "2019-06-16")
    assert 0.2 < one_day < 0.4  # measured 0.222 GB for 2019-06-15
    assert costs.usd(1000, free_tib_left=1.0) == 0.0 and round(costs.usd(2**40 / 1e9 * 2), 2) == 12.5


def test_compare_totals():
    est = pd.Series({"US": 100.0, "CH": 50.0, "HU": 2.0})
    pub = pd.Series({"US": 3000.0, "CH": 1500.0, "HU": 61.0, "ZZ": 1.0})
    r = validate.compare_totals(est, pub, scale=30, min_published=10)
    assert r["n_common"] == 3 and r["only_published"] == ["ZZ"]
    assert abs(r["aggregate_ratio"] - (4561 / 4560)) < 1e-9 and r["spearman"] > 0.99
