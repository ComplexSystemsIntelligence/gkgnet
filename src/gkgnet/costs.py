"""Empirical cost model for ``gdelt-bq.gdeltv2.gkg_partitioned`` (on-demand pricing).

Numbers are BigQuery dry-run estimates measured on 2026-11-29 in the console (GB = 10^9 bytes as
reported by the console). Columnar billing: cost depends on the columns read and the partitions
pruned, not on WHERE filters or on how many times a column is referenced in one query (verified:
self-join / four-way UNION ALL of the same column is billed once).

Pricing at the time of writing: first 1 TiB per month free, then USD 6.25 per TiB (on-demand);
always check the current price list.
"""
from __future__ import annotations

from collections.abc import Iterable

from . import _checks as C

__all__ = ["estimate_gb", "usd", "scenario_table", "COLUMN_GB_2019", "SLIM_GB", "SLIM_COLUMNS", "MENDELEY_COLUMNS",
           "USD_PER_TIB", "FREE_TIB_PER_MONTH", "ANALYSIS_GB_PER_12_DAYS", "SLIM_TABLE_GB_PER_12_DAYS"]

#: Full-year 2019 bytes per column (GB).
COLUMN_GB_2019 = {
    "GKGRECORDID": 3.12, "DATE": 1.19, "SourceCommonName": 2.23, "DocumentIdentifier": 14.76,
    "Themes": 72.37, "V2Themes": 153.4, "Locations": 19.62, "V2Locations": 57.46, "V2Tone": 14.28,
    "V2Persons": 7.11, "V2Organizations": 10.59, "GCAM": 1230.0, "AllNames": 32.12, "Quotations": 2.01,
}
#: Slim set (GKGRECORDID, Themes, Locations, V2Tone) for other periods (GB).
SLIM_GB = {"2019": 109.4, "2025": 80.33, "2015-2026_all": 1240.0}

SLIM_COLUMNS = ("GKGRECORDID", "Themes", "Locations", "V2Tone")
MENDELEY_COLUMNS = ("GKGRECORDID", "SourceCommonName", "DocumentIdentifier", "V2Themes", "V2Locations", "V2Tone")
USD_PER_TIB = 6.25
FREE_TIB_PER_MONTH = 1.0


def estimate_gb(columns: Iterable[str], start, end) -> float:
    """Rough estimate by pro-rating 2019 per-column volumes; use ``GKGSession.dry_run`` for exact."""
    s, e = C.as_date(start), C.as_date(end)
    days = (e - s).days
    if days <= 0:
        raise ValueError("end must be after start")
    cols = list(columns)
    unknown = [c for c in cols if c not in COLUMN_GB_2019]
    if unknown:
        raise KeyError(f"no measurement for {unknown}")
    return sum(COLUMN_GB_2019[c] for c in cols) * days / 365.0


def usd(gb: float, free_tib_left: float = 0.0) -> float:
    """On-demand price in USD of scanning ``gb`` gigabytes, after ``free_tib_left`` TiB of free tier."""
    tib = gb * 1e9 / 2**40
    return max(0.0, tib - free_tib_left) * USD_PER_TIB


#: Measured on the 12-day slim table (2019 sample): bytes read by one analysis query.
ANALYSIS_GB_PER_12_DAYS = 0.33
#: Measured slim table size for 12 days (527,460,160 bytes, 3,451,241 rows).
SLIM_TABLE_GB_PER_12_DAYS = 0.527


def scenario_table(n_groups: int = 17, analyses_per_group: int = 3) -> list[dict]:
    """Bytes processed for one full year (2019 volumes) under three designs."""
    mend = sum(COLUMN_GB_2019[c] for c in MENDELEY_COLUMNS)
    slim = sum(COLUMN_GB_2019[c] for c in SLIM_COLUMNS) + COLUMN_GB_2019["SourceCommonName"]
    per_analysis = ANALYSIS_GB_PER_12_DAYS * 365 / 12
    runs = n_groups * analyses_per_group
    return [
        {"design": f"original scripts: {analyses_per_group} analysis scripts x 1 topic set",
         "scan_gb": analyses_per_group * mend},
        {"design": f"original scripts: {analyses_per_group} scripts x {n_groups} topic sets",
         "scan_gb": runs * mend},
        {"design": f"slim table once + {runs} analyses on it",
         "scan_gb": slim + runs * per_analysis},
        {"design": "slim table once + all groups in one grouped query per analysis type",
         "scan_gb": slim + analyses_per_group * per_analysis},
    ]
