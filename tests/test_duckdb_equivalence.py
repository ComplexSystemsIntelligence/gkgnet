"""BigQuery SQL (from gkgnet.sql) transpiled to DuckDB with sqlglot and executed on synthetic data
must give exactly the same results as the pandas reference implementation."""
import duckdb
import numpy as np
import pandas as pd
import pytest
import sqlglot

from gkgnet import reference as R
from gkgnet import sql as S

T = "p.ds.gkg_slim"
TOPICS = [137, 139, 140, 1199, 2003]


def _to_duck(q):
    d = sqlglot.transpile(q, read="bigquery", write="duckdb")[0]
    # DuckDB LIKE has no default escape character (BigQuery uses backslash), make it explicit
    d = d.replace("LIKE '%WB\\_%'", "LIKE '%WB\\_%' ESCAPE '\\'")
    return d.replace('"p"."ds"."gkg_slim"', "gkg_slim").replace("p.ds.gkg_slim", "gkg_slim") \
            .replace('"p"."ds"."gkg_raw"', "gkg_raw").replace("p.ds.gkg_raw", "gkg_raw")


@pytest.fixture(scope="module")
def con(slim, raw_gkg):
    c = duckdb.connect()
    c.execute("SET TimeZone='UTC'")
    c.execute("CREATE TABLE gkg_slim (id VARCHAR, d DATE, tone DOUBLE, wb INTEGER[], loc STRUCT(t INTEGER, cc VARCHAR)[])")
    c.executemany("INSERT INTO gkg_slim VALUES (?,?,?,?,?)",
                  [(r.id, r.d, r.tone, list(r.wb), [{"t": t, "cc": cc} for t, cc in r.loc]) for r in slim.itertuples()])
    raw = raw_gkg.copy()
    raw["_PARTITIONTIME"] = pd.Timestamp("2019-06-15", tz="UTC")   # TIMESTAMPTZ, as BigQuery TIMESTAMP
    c.register("raw_df", raw)
    c.execute("CREATE TABLE gkg_raw AS SELECT * FROM raw_df")
    return c


def _sorted(df, keys):
    return df.sort_values(keys).reset_index(drop=True)


@pytest.mark.parametrize("loc", ["all", "mendeley_scripts", "city", (1, 5)])
def test_country_topic_equivalent(con, slim, loc):
    got = con.execute(_to_duck(S.country_topic_sql(T, TOPICS, loc))).df()
    exp = R.country_topic(slim, TOPICS, loc)
    keys = ["COUNTRY", "TOPIC"]
    g, e = _sorted(got, keys), _sorted(exp, keys)
    assert len(g) == len(e) > 0
    for col in ["NEWS_COUNT", "TOTAL_NEWS_COUNT", "POSITIVE_NEWS_COUNT", "NEGATIVE_NEWS_COUNT"]:
        assert (g[col].astype(int).values == e[col].astype(int).values).all(), col
    assert np.allclose(g["AVG_TONE"], e["AVG_TONE"]) and np.allclose(g["NEWS_PERCENT"], e["NEWS_PERCENT"])


def test_country_network_equivalent(con, slim):
    got = _sorted(con.execute(_to_duck(S.country_network_sql(T, TOPICS, "all"))).df(), ["Source", "Target"])
    exp = _sorted(R.country_network(slim, TOPICS, "all"), ["Source", "Target"])
    assert len(got) == len(exp) > 0
    assert (got[["Source", "Target"]].values == exp[["Source", "Target"]].values).all()
    assert (got["Weight"].astype(int).values == exp["Weight"].astype(int).values).all()
    assert np.allclose(got["AVG_TONE"], exp["AVG_TONE"])


def test_topic_network_equivalent(con, slim):
    got = _sorted(con.execute(_to_duck(S.topic_network_sql(T, TOPICS))).df(), ["Source", "Target"])
    exp = _sorted(R.topic_network(slim, TOPICS), ["Source", "Target"])
    assert len(got) == len(exp) > 0
    for col in ["Source", "Target", "Weight", "SOURCE_TOTAL", "TARGET_TOTAL", "N_DOCS"]:
        assert (got[col].astype(int).values == exp[col].astype(int).values).all(), col


def test_slim_extraction_equivalent(con, slim):
    q = S.slim_select("2019-06-15", "2019-06-16", table="p.ds.gkg_raw")
    got = con.execute(_to_duck(q)).df().sort_values("id").reset_index(drop=True)
    exp = slim.sort_values("id").reset_index(drop=True)
    assert list(got["id"]) == list(exp["id"])
    assert [sorted(int(v) for v in x) for x in got["wb"]] == [list(x) for x in exp["wb"]]
    assert [sorted((int(s["t"]), s["cc"]) for s in x) for x in got["loc"]] == [list(x) for x in exp["loc"]]
    assert np.allclose(got["tone"], exp["tone"])
