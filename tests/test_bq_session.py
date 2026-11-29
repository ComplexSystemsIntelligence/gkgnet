import csv

import pandas as pd
import pytest

from gkgnet.bq import BudgetExceeded, GKGSession


class _Job:
    def __init__(self, nbytes, df=None):
        self.total_bytes_processed = nbytes
        self.total_bytes_billed = nbytes
        self._df = df if df is not None else pd.DataFrame({"x": [1, 2]})

    def to_dataframe(self):
        return self._df

    def result(self):
        return self


class FakeClient:
    """Records job configs; dry runs return a fixed byte estimate."""
    def __init__(self, nbytes):
        self.nbytes, self.calls = nbytes, []

    def query(self, sql, job_config=None):
        self.calls.append((sql, job_config))
        return _Job(self.nbytes)


def _cfg(call):
    c = call[1]
    return c if isinstance(c, dict) else {k: getattr(c, k) for k in ("dry_run", "maximum_bytes_billed") if getattr(c, k, None) is not None}


def test_dry_run_then_capped_run(tmp_path):
    fc = FakeClient(2 * 10**9)
    s = GKGSession("proj", client=fc, cache_dir=tmp_path / "c", ledger_path=tmp_path / "l.csv", max_gb_per_query=5)
    df = s.query("SELECT 1")
    assert len(df) == 2
    assert _cfg(fc.calls[0]).get("dry_run") is True
    assert _cfg(fc.calls[1])["maximum_bytes_billed"] >= 2 * 10**9
    assert abs(s.spent_gb - 2.0) < 1e-9
    # second call served from the local cache, no new BigQuery job
    s.query("SELECT   1")
    assert len(fc.calls) == 2
    rows = list(csv.DictReader(open(tmp_path / "l.csv")))
    assert [r["cache_hit"] for r in rows] == ["0", "1"]


def test_budget_refused():
    s = GKGSession("proj", client=FakeClient(60 * 10**9), max_gb_per_query=50)
    with pytest.raises(BudgetExceeded):
        s.query("SELECT big")


def test_session_budget_accumulates():
    s = GKGSession("proj", client=FakeClient(30 * 10**9), max_gb_per_query=50, max_gb_per_session=50)
    s.query("SELECT a", use_cache=False)
    with pytest.raises(BudgetExceeded):
        s.query("SELECT b", use_cache=False)


def test_materialize_slim_uses_estimate():
    fc = FakeClient(4 * 10**9)
    s = GKGSession("proj", client=fc, max_gb_per_query=10)
    out = s.materialize_slim("proj.ds.slim", days=["2019-01-15", "2019-02-15"])
    assert abs(out["estimated_gb"] - 4.0) < 1e-9
    ddl = fc.calls[-1][0]
    assert ddl.startswith("CREATE OR REPLACE TABLE `proj.ds.slim`") and "PARTITION BY" not in ddl
    with pytest.raises(BudgetExceeded):
        GKGSession("proj", client=FakeClient(40 * 10**9), max_gb_per_query=10).materialize_slim("proj.ds.s", "2019-01-01", "2020-01-01")
