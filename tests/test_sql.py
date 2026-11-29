import pytest
import sqlglot
from sqlglot import exp

from gkgnet import sql as S
from gkgnet.taxonomy import SDG6_CODES

T = "my-proj.gdelt.gkg_slim"


def _parse(q):
    return sqlglot.parse_one(q, read="bigquery")


def _columns(q):
    return {c.name for c in _parse(q).find_all(exp.Column)}


def test_all_builders_parse():
    qs = [
        S.slim_select("2019-01-01", "2020-01-01"),
        S.slim_select(days=S.sample_days("2019-01-01", "2020-01-01"), keep_url=True, extra_prefixes=("ENV_",)),
        S.materialize_sql(T, S.slim_select("2019-06-15", "2019-06-16")),
        S.country_topic_sql(T, SDG6_CODES, "all"),
        S.country_topic_sql(T, None, "city", pos=2.5, neg=-2.5, start="2019-01-01", end="2019-02-01"),
        S.country_group_sql(T, {6: SDG6_CODES[:5], 13: [1777, 525]}, "country"),
        S.country_network_sql(T, SDG6_CODES, "all"),
        S.country_network_sql(T, SDG6_CODES, (1, 4), layer_by_topic=True),
        S.topic_network_sql(T, SDG6_CODES),
        S.topic_network_sql(T, SDG6_CODES, "all", layer_by_country=True),
        S.daily_series_sql(T, SDG6_CODES, "all"),
        S.daily_series_sql(T, SDG6_CODES, "all", by_country=False),
        S.variants_summary_sql(T, SDG6_CODES),
    ]
    for q in qs:
        assert _parse(q) is not None


def test_slim_reads_only_measured_columns():
    """Cost guarantee: the slim extraction touches exactly the columns of the measured slim set."""
    q = S.slim_select("2019-01-01", "2020-01-01")
    raw_cols = {"GKGRECORDID", "SourceCommonName", "V2Tone", "Themes", "Locations", "_PARTITIONTIME"}
    assert raw_cols <= _columns(q)
    assert not ({"V2Themes", "V2Locations", "DocumentIdentifier", "GCAM"} & _columns(q))


def test_slim_regex_and_like_escaping():
    q = S.slim_select("2019-01-01", "2019-01-02")
    assert r"REGEXP_EXTRACT(t, r'^WB_(\d+)_')" in q
    assert r"Themes LIKE '%WB\\_%'" in q
    assert "SPLIT(l, '#')[SAFE_OFFSET(2)] AS cc" in q


def test_partition_filters():
    assert S.partition_filter("2019-01-01", "2019-01-02") == (
        "_PARTITIONTIME >= TIMESTAMP('2019-01-01') AND _PARTITIONTIME < TIMESTAMP('2019-01-02')")
    pf = S.partition_filter(days=["2019-03-15", "2019-01-15", "2019-01-15"])
    assert pf == "_PARTITIONTIME IN (TIMESTAMP('2019-01-15'),TIMESTAMP('2019-03-15'))"
    with pytest.raises(ValueError):
        S.partition_filter("2019-01-02", "2019-01-01")


def test_sample_days_monthly():
    d = S.sample_days("2019-01-01", "2020-01-01", every=30, offset=14)
    assert len(d) == 12 and str(d[0]) == "2019-01-15"


def test_materialize_defaults_to_clustering():
    q = S.materialize_sql(T, "SELECT 1 AS d")
    assert "CLUSTER BY d" in q and "PARTITION BY" not in q


@pytest.mark.parametrize("bad", ["proj.ds.t`; DROP TABLE x; --", "proj.ds", "a.b.c d"])
def test_table_injection_rejected(bad):
    with pytest.raises(ValueError):
        S.country_topic_sql(bad, [137], "all")


def test_topics_and_dates_validated():
    with pytest.raises(ValueError):
        S.country_topic_sql(T, ["137 OR 1=1"], "all")
    with pytest.raises(ValueError):
        S.slim_select("2019-01-01'); DROP", "2019-02-01")
    with pytest.raises(ValueError):
        S.country_topic_sql(T, [137], "all", pos=-5, neg=5)
    with pytest.raises(ValueError):
        S.country_topic_sql(T, [137], "nonexistent_preset")


def test_location_preset_in_sql():
    q = S.country_topic_sql(T, [137], "mendeley_scripts")
    assert "x.t IN (4)" in q
    q_all = S.country_topic_sql(T, [137], "all")
    assert "x.t IN" not in q_all
