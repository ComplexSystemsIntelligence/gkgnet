"""World Bank topical taxonomy and the expert WB -> SDG mapping.

Source: Honti, Czvetkó, Sebestyén, Abonyi (2021) Data in Brief 36:106978,
Mendeley Data doi:10.17632/xjzztkh7gt.1 (CC BY 4.0). Files are fetched once and cached.

The mapping has 1662 (WB, SDG) rows over 1120 distinct WB topics; one WB topic may map to several
SDGs and a few rows are duplicated (e.g. WB 2199 twice for SDG 6) - :func:`load_wb_sdg` removes them.
"""
from __future__ import annotations

import io
import os
from pathlib import Path

import pandas as pd

__all__ = ["load_wb_sdg", "fetch_mendeley", "read_table", "sdg_topics", "sdg_groups", "wb_labels", "MENDELEY_DATASET",
           "MENDELEY_VERSION"]

MENDELEY_DATASET = "xjzztkh7gt"
MENDELEY_VERSION = 1
_FILES = {
    "world_bank_to_sdg.csv": "c7a8070f-714b-4051-b5fc-8189aeca32b4",
    "world_bank_taxonomy.csv": "b8f4a189-0e9e-482c-9d21-229253c69d7c",
    "country_FIPS.csv": "bba6f580-8fe0-4202-88a3-b77cbc87a632",
    "country_ISO_A3.csv": "c31a171d-2218-4b71-acdc-83cf3be9d9f8",
    "country_topic.csv": "f1947e91-7091-40d4-92ee-5e102d920584",
    "news_analysis_countries_topics.csv": "3a829c1c-1bdf-41cc-b00b-a726367e4cee",
}
_URL = "https://data.mendeley.com/public-files/datasets/{ds}/files/{fid}/file_downloaded"

#: SDG 6 (Clean Water and Sanitation) WB topics, derived from world_bank_to_sdg.csv (77 codes).
SDG6_CODES = (
    137, 138, 139, 140, 141, 142, 143, 144, 149, 150, 151, 152, 155, 156, 157, 158, 159, 423, 424, 425,
    427, 526, 527, 590, 849, 989, 990, 991, 1000, 1002, 1021, 1063, 1064, 1199, 1215, 1220, 1462, 1718,
    1729, 1731, 1732, 1778, 1790, 1798, 1805, 1829, 1831, 1874, 1988, 1995, 1998, 2000, 2001, 2002, 2003,
    2004, 2005, 2006, 2007, 2008, 2009, 2199, 2421, 2860, 2968, 2971, 2972, 2978, 2981, 2982, 2984, 2985,
    2992, 3014, 3026, 3199, 3390,
)


def _cache_dir(cache_dir) -> Path:
    p = Path(cache_dir or os.environ.get("GKGNET_CACHE", Path.home() / ".cache" / "gkgnet"))
    p.mkdir(parents=True, exist_ok=True)
    return p


def fetch_mendeley(name: str, cache_dir=None, *, refresh: bool = False) -> Path:
    """Download one file of the Mendeley dataset into the cache and return its path."""
    if name not in _FILES:
        raise KeyError(f"unknown file {name!r}; known: {sorted(_FILES)}")
    path = _cache_dir(cache_dir) / name
    if path.exists() and not refresh:
        return path
    import urllib.request
    url = _URL.format(ds=MENDELEY_DATASET, fid=_FILES[name])
    with urllib.request.urlopen(url, timeout=60) as r:  # noqa: S310 (fixed https host)
        path.write_bytes(r.read())
    return path


def read_table(path_or_buf) -> pd.DataFrame:
    """Read a Mendeley CSV/TSV (separator sniffed)."""
    if isinstance(path_or_buf, (str, os.PathLike)):
        raw = Path(path_or_buf).read_bytes()
    else:
        raw = path_or_buf.read()
        raw = raw.encode() if isinstance(raw, str) else raw
    head = raw[:2000].decode("utf-8", "replace")
    sep = "\t" if "\t" in head else (";" if head.count(";") > head.count(",") else ",")
    return pd.read_csv(io.BytesIO(raw), sep=sep)


def load_wb_sdg(path=None, cache_dir=None) -> pd.DataFrame:
    """WB->SDG mapping with columns WB_NUM, SDG, WB_SHORT, WB_NAME, WB_LVL (duplicates removed)."""
    df = read_table(path or fetch_mendeley("world_bank_to_sdg.csv", cache_dir))
    df = df.rename(columns=str.strip)
    df["WB_NUM"] = df["WB_NUM"].astype(int)
    df["SDG"] = df["SDG"].astype(int)
    return df.drop_duplicates(["WB_NUM", "SDG"]).reset_index(drop=True)


def sdg_topics(mapping: pd.DataFrame, sdg: int) -> list[int]:
    """World Bank topic ids mapped to goal ``sdg``."""
    return sorted(mapping.loc[mapping["SDG"] == int(sdg), "WB_NUM"].unique().tolist())


def sdg_groups(mapping: pd.DataFrame, sdgs=range(1, 18)) -> dict[int, list[int]]:
    """{SDG: [WB codes]} for :func:`gkgnet.sql.country_group_sql`."""
    return {int(s): sdg_topics(mapping, s) for s in sdgs if sdg_topics(mapping, s)}


def wb_labels(mapping: pd.DataFrame) -> dict[int, str]:
    """World Bank topic id -> topic name."""
    return dict(zip(mapping["WB_NUM"].astype(int), mapping["WB_NAME"]))


_read_any = read_table  # backward compatible alias
