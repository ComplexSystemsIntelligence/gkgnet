"""Rebuild the bundled sample data for the last twelve complete months (plus the running month).

    python scripts/refresh_sample.py --project my-project --dataset gkg [--end 2026-12-01]

Requires `pip install "gkgnet[bigquery]"` and application-default credentials. Scans ~80 GB.
"""
from __future__ import annotations

import argparse
import datetime as dt
import gzip
import hashlib
import json
from importlib import resources
from pathlib import Path

from gkgnet import bq, sql
from gkgnet.lens import sdg_lens


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True)
    ap.add_argument("--dataset", default="gkg")
    ap.add_argument("--end", default=dt.date.today().isoformat(), help="exclusive end date (YYYY-MM-DD)")
    ap.add_argument("--months", type=int, default=12)
    a = ap.parse_args()
    end = dt.date.fromisoformat(a.end)
    first = end.replace(day=1)
    y, m = first.year, first.month - a.months
    while m <= 0:
        y, m = y - 1, m + 12
    start = dt.date(y, m, 1)
    lens = sdg_lens()
    table = f"{a.project}.{a.dataset}.sdg_articles_{start:%y%m}_{end:%y%m}"
    s = bq.GKGSession(project=a.project, max_gb_per_query=120, max_gb_per_session=200)
    s.execute(sql.lens_materialize_sql(table, lens, start, end))
    out = Path(str(resources.files("gkgnet") / "data"))
    e1 = s.query(sql.lens_aggregate_sql(table, lens, kinds=["cm", "dd", "hs"]))
    e2 = s.query(sql.lens_aggregate_sql(table, lens, kinds=["pc", "tn", "te", "ce"]))
    tag = f"{start:%y%m}_{end:%y%m}"
    for name, df in [(f"sdg_{tag}_e1.csv.gz", e1), (f"sdg_{tag}_e2.csv.gz", e2)]:
        with gzip.open(out / name, "wt", encoding="utf-8") as fh:
            df.to_csv(fh, index=False)
        print("wrote", name, len(df), hashlib.sha256((out / name).read_bytes()).hexdigest()[:12])
    print("Update E1/E2 in gkgnet/datasets.py and MANIFEST.json, then run the tests.")
    print(json.dumps({"window": [str(start), str(end)], "table": table}, indent=1))


if __name__ == "__main__":
    main()
