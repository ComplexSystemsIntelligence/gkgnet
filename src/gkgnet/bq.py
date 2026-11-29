"""Cost-guarded BigQuery session.

Every query is (1) dry-run first, (2) refused if the estimate exceeds the session/query cap,
(3) executed with ``maximum_bytes_billed`` as a hard server-side limit, (4) logged in a CSV
ledger (time, SQL hash, estimated and billed bytes, cache hit) and (5) optionally cached locally
as Parquet keyed by the SQL hash, so re-running a notebook costs nothing.

``google-cloud-bigquery`` is imported lazily; a ``client`` object with the same interface can be
injected for testing.
"""
from __future__ import annotations

import csv
import datetime as _dt
import hashlib
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import pandas as pd

from . import sql as S

__all__ = ["GKGSession", "BudgetExceeded"]

GB = 1e9


class BudgetExceeded(RuntimeError):
    """Raised when a dry-run estimate exceeds the configured byte cap."""


@dataclass
class GKGSession:
    """Cost-guarded BigQuery session.

    Every query is dry-run first; queries above ``max_gb_per_query`` or beyond the session budget
    ``max_gb_per_session`` raise :class:`BudgetExceeded` before any byte is billed, the cap is also
    passed to BigQuery as ``maximum_bytes_billed``, every job can be written to a CSV ledger, and
    results can be cached as Parquet files.

    Parameters
    ----------
    project : str
        Google Cloud project that runs (and is billed for) the queries.
    location : str
        BigQuery location of the jobs.
    max_gb_per_query, max_gb_per_session : float
        Byte caps in GB (10^9 bytes).
    cache_dir, ledger_path : path-like, optional
        Directory of the Parquet result cache and path of the CSV job ledger (both off if None).
    sandbox : bool
        The project is a BigQuery sandbox (no billing; 60-day table expiry).
    client : google.cloud.bigquery.Client, optional
        Pre-built client (tests use a fake one).
    """
    project: str
    location: str = "US"
    max_gb_per_query: float = 50.0
    max_gb_per_session: float = 200.0
    cache_dir: str | os.PathLike | None = None
    ledger_path: str | os.PathLike | None = None
    sandbox: bool = False
    client: Any = None
    _spent_gb: float = field(default=0.0, init=False)

    # ------------------------------------------------------------------ client
    def _client(self):
        if self.client is None:
            from google.cloud import bigquery  # lazy import
            self.client = bigquery.Client(project=self.project, location=self.location)
        return self.client

    def _job_config(self, **kw):
        try:
            from google.cloud import bigquery
            return bigquery.QueryJobConfig(**kw)
        except ImportError:  # test doubles
            return dict(**kw)

    # ------------------------------------------------------------------ core
    @staticmethod
    def sql_hash(sql: str) -> str:
        """Stable short hash of a SQL text (cache key and ledger id)."""
        return hashlib.sha256(" ".join(sql.split()).encode()).hexdigest()[:16]

    def dry_run(self, sql: str) -> int:
        """Bytes the query would process (free)."""
        job = self._client().query(sql, job_config=self._job_config(dry_run=True, use_query_cache=False))
        return int(job.total_bytes_processed or 0)

    def estimate_gb(self, sql: str) -> float:
        """Bytes the query would process, in GB (free dry run)."""
        return self.dry_run(sql) / GB

    def query(self, sql: str, *, max_gb: float | None = None, use_cache: bool = True,
              label: str = "") -> pd.DataFrame:
        """Run a query within the byte caps and return a DataFrame (cached by SQL hash)."""
        h = self.sql_hash(sql)
        cpath = Path(self.cache_dir) / f"{h}.parquet" if self.cache_dir else None
        if use_cache and cpath is not None and cpath.exists():
            self._log(h, label, 0, 0, cache=True)
            return pd.read_parquet(cpath)
        est = self.dry_run(sql)
        cap = min(max_gb if max_gb is not None else self.max_gb_per_query,
                  self.max_gb_per_session - self._spent_gb)
        if est / GB > cap:
            raise BudgetExceeded(f"estimated {est / GB:.2f} GB > cap {cap:.2f} GB (query {h})")
        cfg = self._job_config(maximum_bytes_billed=int(max(est, 10 * 2**20) * 1.05) + 1)
        job = self._client().query(sql, job_config=cfg)
        df = job.to_dataframe()
        billed = int(getattr(job, "total_bytes_billed", None) or est)
        self._spent_gb += billed / GB
        self._log(h, label, est, billed, cache=False)
        if cpath is not None:
            cpath.parent.mkdir(parents=True, exist_ok=True)
            df.to_parquet(cpath)
        return df

    def execute(self, sql: str, *, max_gb: float | None = None, label: str = "") -> None:
        """Run DDL (e.g. CTAS). Scripts cannot be dry-run reliably, so pass the SELECT part to
        :meth:`estimate_gb` beforehand; here only the server-side cap applies."""
        cap = max_gb if max_gb is not None else self.max_gb_per_query
        job = self._client().query(sql, job_config=self._job_config(maximum_bytes_billed=int(cap * GB)))
        job.result()
        billed = int(getattr(job, "total_bytes_billed", None) or 0)
        self._spent_gb += billed / GB
        self._log(self.sql_hash(sql), label, -1, billed, cache=False)

    # ------------------------------------------------------------------ workflow helpers
    def materialize_slim(self, dest: str, start=None, end=None, days=None, *, max_gb: float | None = None,
                         **slim_kw) -> dict:
        """Estimate, then create the slim article table. Returns the estimate and the table id."""
        sel = S.slim_select(start, end, days, **slim_kw)
        est_gb = self.estimate_gb(sel)
        cap = max_gb if max_gb is not None else self.max_gb_per_query
        if est_gb > cap:
            raise BudgetExceeded(f"slim extraction needs {est_gb:.1f} GB > cap {cap:.1f} GB")
        # clustering, not date partitioning: sandbox partitions expire 60 days after partition date
        ddl = S.materialize_sql(dest, sel, partition_by_date=False)
        self.execute(ddl, max_gb=est_gb * 1.1 + 0.01, label=f"materialize {dest}")
        return {"table": dest, "estimated_gb": est_gb}

    @property
    def spent_gb(self) -> float:
        """GB billed (estimated) by this session so far."""
        return self._spent_gb

    def _log(self, h: str, label: str, est: int, billed: int, cache: bool) -> None:
        if not self.ledger_path:
            return
        p = Path(self.ledger_path)
        new = not p.exists()
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("a", newline="") as fh:
            w = csv.writer(fh)
            if new:
                w.writerow(["utc", "project", "sql_hash", "label", "est_bytes", "billed_bytes", "cache_hit"])
            w.writerow([_dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"), self.project,
                        h, label, est, billed, int(cache)])
