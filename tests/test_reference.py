import math

import pandas as pd

from gkgnet import reference as R


def test_parsers():
    assert R.parse_wb("WB_137_WATER;ENV_X;WB_137_WATER;WB_2003_SAN;") == [137, 2003]
    assert R.parse_wb(None) == []
    assert R.parse_loc("4#Budapest, Hungary#HU#HU05#47.5#19.08#-850553;1#Hungary#HU#HU#47#20#HU;4#X##A#0#0#0") == [(1, "HU"), (4, "HU")]
    assert R.parse_tone("-2.5,1,2") == -2.5 and math.isnan(R.parse_tone("x"))


def test_hand_computed_example():
    raw = pd.DataFrame({
        "GKGRECORDID": ["a", "b", "c", "d"],
        "DATE": ["20190615000000"] * 4,
        "SourceCommonName": ["s"] * 4,
        "Themes": ["WB_137_WATER;WB_139_SAN;", "WB_137_WATER;", "WB_696_PSM;", "ENV_ONLY;"],
        "Locations": ["1#Hungary#HU#HU#0#0#HU;4#Paris, France#FR#FR11#0#0#1", "3#Boston#US#USMA#0#0#1",
                      "4#Budapest#HU#HU05#0#0#1", "1#Hungary#HU#HU#0#0#HU"],
        "V2Tone": ["12,0", "-3,0", "1,0", "0,0"],
    })
    slim = R.slim_from_raw(raw)
    assert list(slim["id"]) == ["a", "b", "c"]          # d has no WB theme
    ct = R.country_topic(slim, [137, 139], "all").set_index(["COUNTRY", "TOPIC"])
    assert ct.loc[("HU", 137), "NEWS_COUNT"] == 1
    assert ct.loc[("HU", 137), "TOTAL_NEWS_COUNT"] == 2  # a and c are WB-tagged in HU
    assert ct.loc[("HU", 137), "POSITIVE_NEWS_COUNT"] == 1
    assert ct.loc[("US", 137), "NEWS_COUNT"] == 1
    # Mendeley-script preset (type 4 only) loses the US entirely
    ct4 = R.country_topic(slim, [137, 139], "mendeley_scripts")
    assert "US" not in set(ct4["COUNTRY"])
    cn = R.country_network(slim, [137], "all")
    assert cn.to_dict("records") == [{"Source": "FR", "Target": "HU", "Weight": 1, "AVG_TONE": 12.0,
                                      "Weight_POS": 1, "Weight_NEG": 0}]
    tn = R.topic_network(slim, [137, 139])
    assert tn.loc[0, ["Source", "Target", "Weight", "SOURCE_TOTAL", "TARGET_TOTAL", "N_DOCS"]].tolist() == [137, 139, 1, 2, 1, 2]


def test_synthetic_invariants(slim):
    ct = R.country_topic(slim, None, "all")
    # an article contributes at most once per (country, topic)
    assert (ct["NEWS_COUNT"] <= ct["TOTAL_NEWS_COUNT"]).all()
    assert ct["NEWS_PERCENT"].between(0, 1).all()
