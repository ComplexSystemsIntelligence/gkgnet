import pytest

from gkgnet import sql
from gkgnet.lens import custom_lens, sdg_lens


def test_extract_structure():
    q = sql.lens_extract_sql(sdg_lens(), "2026-11-01", "2026-11-08")
    assert "_PARTITIONTIME >= TIMESTAMP('2026-11-01')" in q and "BIT_OR(x & y)" in q
    assert q.count("SELECT") >= 6 and "z.lk[OFFSET(kk)]" in q
    q2 = sql.lens_extract_sql(sdg_lens(), days=["2026-11-03"], loc_types="country")
    assert "_PARTITIONTIME IN (TIMESTAMP('2026-11-03'))" in q2 and "IN ('1')" in q2


def test_aggregate_kinds_and_names():
    q = sql.lens_aggregate_sql("p.d.t", sdg_lens(), kinds=list(sql.KINDS))
    for k in sql.KINDS:
        assert f"'{k}' AS kind" in q
    assert "SUM(n)" not in q            # no aggregation of an aggregate alias (BigQuery error)
    q1 = sql.lens_aggregate_sql("p.d.t", sdg_lens(), kinds=["dd"])
    assert "z AS" not in q1 and "s1 AS" not in q1


def test_aggregate_validation():
    with pytest.raises(ValueError):
        sql.lens_aggregate_sql("p.d.t", sdg_lens(), kinds=["xx"])
    with pytest.raises(ValueError):
        sql.lens_aggregate_sql("p.d.t", sdg_lens(), regions={"bad name": ["HU"]})
    with pytest.raises(ValueError):
        sql.lens_aggregate_sql("p.d.t", sdg_lens(), regions={"X": ["HUN"]})
    with pytest.raises(ValueError):
        sql.lens_aggregate_sql("not a table", sdg_lens())


def test_string_theme_lens():
    lens = custom_lens("env", {"solar": ["ENV_SOLAR"], "wind": ["ENV_WINDPOWER"], "both": ["ENV_SOLAR", "ENV_WINDPOWER"]},
                       prefix="ENV_", numeric=False)
    q = sql.lens_extract_sql(lens, "2026-11-01", "2026-11-02")
    assert "CASE kk WHEN 'ENV_SOLAR' THEN 5" in q and "z AS" not in q
    qa = sql.lens_aggregate_sql("p.d.t", lens, kinds=["te"], focus_groups=[1, 2])
    assert "CASE x WHEN" in qa
