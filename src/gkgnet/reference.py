"""Pure-pandas reference implementation with the same semantics as :mod:`gkgnet.sql`.

Uses: (i) unit tests and SQL-equivalence tests, (ii) small offline analyses of raw GKG 2.1 files
(``http://data.gdeltproject.org/gdeltv2/YYYYMMDDHHMMSS.gkg.csv.zip``), (iii) cross-backend
validation: the same 15-minute slice analysed from the raw file and from BigQuery must agree.
"""
from __future__ import annotations

import re
from collections.abc import Iterable, Sequence
from itertools import combinations

import pandas as pd

from . import geo

__all__ = ["read_gkg_csv", "parse_wb", "parse_loc", "parse_tone", "slim_from_raw", "country_topic", "country_network",
           "topic_network"]

GKG21_COLUMNS = [
    "GKGRECORDID", "DATE", "SourceCollectionIdentifier", "SourceCommonName", "DocumentIdentifier",
    "Counts", "V2Counts", "Themes", "V2Themes", "Locations", "V2Locations", "Persons", "V2Persons",
    "Organizations", "V2Organizations", "V2Tone", "Dates", "GCAM", "SharingImage", "RelatedImages",
    "SocialImageEmbeds", "SocialVideoEmbeds", "Quotations", "AllNames", "Amounts", "TranslationInfo", "Extras",
]
_WB = re.compile(r"^WB_(\d+)_")


def read_gkg_csv(path, usecols: Sequence[str] = ("GKGRECORDID", "DATE", "SourceCommonName", "Themes",
                                                  "Locations", "V2Tone")) -> pd.DataFrame:
    """Read a raw GKG 2.1 file (tab separated, no header; .zip accepted)."""
    idx = [GKG21_COLUMNS.index(c) for c in usecols]
    return pd.read_csv(path, sep="\t", header=None, names=GKG21_COLUMNS, usecols=idx, dtype=str,
                       quoting=3, encoding="utf-8", encoding_errors="replace", on_bad_lines="skip")


def parse_wb(themes) -> list[int]:
    """World Bank topic ids of a GKG ``Themes`` field."""
    if not isinstance(themes, str) or not themes:
        return []
    out = set()
    for t in themes.split(";"):
        m = _WB.match(t)
        if m:
            out.add(int(m.group(1)))
    return sorted(out)


def parse_loc(locations) -> list[tuple[int, str]]:
    """``(type, country)`` pairs of a GKG ``Locations`` field."""
    if not isinstance(locations, str) or not locations:
        return []
    out = set()
    for block in locations.split(";"):
        if not block:
            continue
        f = block.split("#")
        if len(f) < 3 or not f[2]:
            continue
        try:
            t = int(f[0])
        except ValueError:
            continue
        out.add((t, f[2]))
    return sorted(out)


def parse_tone(v2tone) -> float:
    """Average tone (first value) of a GKG ``V2Tone`` field."""
    try:
        return float(str(v2tone).split(",")[0])
    except (TypeError, ValueError):
        return float("nan")


def slim_from_raw(raw: pd.DataFrame, *, require_wb: bool = True) -> pd.DataFrame:
    """Raw GKG rows -> slim records (id, d, src, tone, wb, loc), identical to ``sql.slim_select``."""
    df = pd.DataFrame({
        "id": raw["GKGRECORDID"],
        "d": pd.to_datetime(raw["DATE"].astype(str).str[:8], format="%Y%m%d", errors="coerce").dt.date
        if "DATE" in raw else None,
        "src": raw.get("SourceCommonName"),
        "tone": raw["V2Tone"].map(parse_tone),
        "wb": raw["Themes"].map(parse_wb),
        "loc": raw["Locations"].map(parse_loc),
    })
    if require_wb:
        df = df[df["wb"].map(len) > 0]
    return df.reset_index(drop=True)


def _prep(slim: pd.DataFrame, topics: Iterable[int] | None, loc_types) -> pd.DataFrame:
    lt = set(geo.resolve(loc_types))
    tset = set(int(t) for t in topics) if topics is not None else None
    df = slim[["id", "tone", "wb", "loc"]].copy()
    df["tp"] = df["wb"].map(lambda ws: sorted(w for w in ws if tset is None or w in tset))
    df["cs"] = df["loc"].map(lambda ls: sorted({cc for t, cc in ls if t in lt}))
    return df


def country_topic(slim, topics, loc_types="all", *, pos=10, neg=-10) -> pd.DataFrame:
    """Country x topic table of the 2021 package (counts, mean tone, positive and negative counts)."""
    df = _prep(slim, topics, loc_types)
    tot = df[["id", "cs"]].explode("cs").dropna(subset=["cs"]).groupby("cs").size().rename("TOTAL_NEWS_COUNT")
    x = df.explode("cs").dropna(subset=["cs"]).explode("tp").dropna(subset=["tp"])
    g = x.groupby(["cs", "tp"])
    out = pd.DataFrame({
        "NEWS_COUNT": g.size(),
        "AVG_TONE": g["tone"].mean(),
        "POSITIVE_NEWS_COUNT": g["tone"].apply(lambda s: int((s > pos).sum())),
        "NEGATIVE_NEWS_COUNT": g["tone"].apply(lambda s: int((s < neg).sum())),
    }).reset_index().rename(columns={"cs": "COUNTRY", "tp": "TOPIC"})
    out = out.merge(tot, left_on="COUNTRY", right_index=True)
    out["NEWS_PERCENT"] = out["NEWS_COUNT"] / out["TOTAL_NEWS_COUNT"]
    out["TOPIC"] = out["TOPIC"].astype(int)
    return out


def country_network(slim, topics, loc_types="all", *, pos=10, neg=-10) -> pd.DataFrame:
    """Country co-mention edges of the 2021 package (weight, mean tone, positive and negative weights)."""
    df = _prep(slim, topics, loc_types)
    df = df[df["tp"].map(len) > 0]
    rows = []
    for tone, cs in zip(df["tone"], df["cs"]):
        for c1, c2 in combinations(cs, 2):
            rows.append((c1, c2, tone))
    e = pd.DataFrame(rows, columns=["Source", "Target", "tone"])
    if e.empty:
        return pd.DataFrame(columns=["Source", "Target", "Weight", "AVG_TONE", "Weight_POS", "Weight_NEG"])
    g = e.groupby(["Source", "Target"])["tone"]
    return pd.DataFrame({"Weight": g.size(), "AVG_TONE": g.mean(),
                         "Weight_POS": g.apply(lambda s: int((s > pos).sum())),
                         "Weight_NEG": g.apply(lambda s: int((s < neg).sum()))}).reset_index()


def topic_network(slim, topics, loc_types=None) -> pd.DataFrame:
    """Topic co-occurrence edges of the 2021 package with topic totals and the number of documents."""
    df = _prep(slim, topics, loc_types if loc_types is not None else "all")
    mask = df["tp"].map(len) > 0
    if loc_types is not None:
        mask &= df["cs"].map(len) > 0
    s = df[mask]
    n_docs = len(s)
    cnt = s["tp"].explode().value_counts()
    rows = [(a, b, tone) for tone, tp in zip(s["tone"], s["tp"]) for a, b in combinations(tp, 2)]
    e = pd.DataFrame(rows, columns=["Source", "Target", "tone"])
    g = e.groupby(["Source", "Target"])["tone"]
    out = pd.DataFrame({"Weight": g.size(), "AVG_TONE": g.mean()}).reset_index()
    out["SOURCE_TOTAL"] = out["Source"].map(cnt).astype(int)
    out["TARGET_TOTAL"] = out["Target"].map(cnt).astype(int)
    out["N_DOCS"] = n_docs
    return out
