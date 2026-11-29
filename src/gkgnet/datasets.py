"""Bundled sample data: twelve months (plus the latest weeks) of SDG news attention from the GKG.

All tables were produced on 2026-11-29 with :func:`gkgnet.sql.lens_materialize_sql` and
:func:`gkgnet.sql.lens_aggregate_sql` (SDG lens, all location types) from the public table
``gdelt-bq.gdeltv2.gkg_partitioned``. The window is 2025-11-01 to 2026-11-28: 79.9 million
SDG-coded articles in 393 days. Provenance, row counts, checksums and the validation results are in
:func:`manifest`; the executed SQL is shipped in ``gkgnet/data/sql``.

Loaders return tidy :class:`pandas.DataFrame` objects:

=================  ===========================================================================
function           content
=================  ===========================================================================
monthly()          month x unit (country or region) x SDG; ``sdg = 0`` means any SDG
daily()            day x region (WORLD, HU, V4, EU27) x SDG
sdg_sets()         combinations of SDGs that appear together in articles (hyperedges)
sdg_pairs()        month x region x SDG pair; raw and content-supported co-occurrence
topic_nodes()      World Bank topics of the SDG lens with article counts
topic_edges()      co-occurrence of World Bank topics of the nexus SDGs (2, 3, 6, 7, 10, 13)
country_edges()    countries mentioned together, for all SDG news and for SDG 2, 6, 7, 13
articles()         1/10 sample of the SDG-coded articles of 2026-11-25 (article level)
reproduction_2019  published 2019 country totals of the 2021 package and a 12-day re-extraction
=================  ===========================================================================

Data terms: GDELT data may be used and redistributed without restriction, provided the GDELT
Project is cited with a link to https://www.gdeltproject.org/. The WB->SDG mapping is CC BY 4.0
(Honti et al. 2021).
"""
from __future__ import annotations

import json
from functools import cache
from importlib import resources

import pandas as pd

from .lens import SDG_NAMES, Lens

__all__ = ["monthly", "daily", "sdg_sets", "sdg_pairs", "topic_nodes", "topic_edges", "country_edges", "articles",
           "sample_reference", "reproduction_2019", "long_table", "manifest", "sdg_label", "REGIONS"]

E1 = "sdg_2511_2611_e1.csv.gz"
E2 = "sdg_2511_2611_e2.csv.gz"
SAMPLE = "sdg_articles_20261125.csv.gz"
REGIONS = ("WORLD", "HU", "V4", "EU27")


def _path(name):
    return resources.files("gkgnet") / "data" / name


@cache
def _long(name: str) -> pd.DataFrame:
    with _path(name).open("rb") as fh:
        df = pd.read_csv(fh, compression="gzip", keep_default_na=False, na_values=[""],
                         dtype={"kind": str, "p": str, "a": str, "c": str})
    df["a"] = df["a"].fillna("")
    df["c"] = df["c"].fillna("")
    return df


def long_table(which: str = "all") -> pd.DataFrame:
    """The raw long-format tables (``kind, p, a, b, c, n, m, x``) as exported from BigQuery."""
    if which == "e1":
        return _long(E1).copy()
    if which == "e2":
        return _long(E2).copy()
    if which == "sample":
        return _long(SAMPLE).copy()
    return pd.concat([_long(E1), _long(E2)], ignore_index=True)


def manifest() -> dict:
    """Provenance of the bundled data: window, executed SQL, row counts, checksums, scan costs, validation."""
    with _path("MANIFEST.json").open("r", encoding="utf-8") as fh:
        return json.load(fh)


def monthly(complete_only: bool = False) -> pd.DataFrame:
    """Columns: ``month, unit, is_region, sdg, n, tone, n_neg``.

    ``unit`` is a FIPS country code or one of the regions ``WORLD``, ``V4``, ``EU27`` (Hungary is
    the country unit ``HU``). ``complete_only`` drops the running month (2026-11).
    """
    d = _long(E1)
    d = d[d["kind"] == "cm"]
    out = pd.DataFrame({"month": d["p"], "unit": d["a"], "sdg": d["b"].astype(int), "n": d["n"].astype(int),
                        "tone": d["m"].astype(float), "n_neg": d["x"].astype(int)})
    out["is_region"] = out["unit"].isin(("WORLD", "V4", "EU27"))
    if complete_only:
        out = out[out["month"] < "2026-11"]
    return out.reset_index(drop=True)


def daily() -> pd.DataFrame:
    """Columns: ``date, region, sdg, n, tone, n_neg`` (``sdg = 0``: any SDG)."""
    d = _long(E1)
    d = d[d["kind"] == "dd"]
    return pd.DataFrame({"date": pd.to_datetime(d["p"]), "region": d["a"], "sdg": d["b"].astype(int),
                         "n": d["n"].astype(int), "tone": d["m"].astype(float),
                         "n_neg": d["x"].astype(int)}).reset_index(drop=True)


def sdg_sets() -> pd.DataFrame:
    """Columns: ``region, mask, sdgs, size, n, tone, n_neg`` (sets with >= 1000 articles worldwide,
    >= 100 in the regions)."""
    d = _long(E1)
    d = d[d["kind"] == "hs"]
    masks = d["b"].astype(int)
    sets = [tuple(Lens.bits(m)) for m in masks]
    return pd.DataFrame({"region": d["a"].values, "mask": masks.values, "sdgs": sets,
                         "size": [len(s) for s in sets], "n": d["n"].astype(int).values,
                         "tone": d["m"].astype(float).values, "n_neg": d["x"].astype(int).values})


def sdg_pairs() -> pd.DataFrame:
    """Columns: ``month, region, sdg_a, sdg_b, n, n_supported, tone``.

    ``n`` counts articles that mention both goals; ``n_supported`` leaves out articles in which the
    two goals are linked only by one World Bank topic mapped to both (mapping-induced links).
    """
    d = _long(E2)
    d = d[d["kind"] == "pc"]
    return pd.DataFrame({"month": d["p"].values, "region": d["c"].values, "sdg_a": d["a"].astype(int).values,
                         "sdg_b": d["b"].astype(int).values, "n": d["n"].astype(int).values,
                         "n_supported": d["m"].astype(float).round().astype(int).values,
                         "tone": d["x"].astype(float).values})


def topic_nodes() -> pd.DataFrame:
    """Columns: ``code, name, sdgs, n, tone, n_neg`` for every World Bank topic of the lens."""
    from .lens import sdg_lens

    lens = sdg_lens()
    d = _long(E2)
    d = d[d["kind"] == "tn"]
    codes = d["a"].astype(int)
    return pd.DataFrame({"code": codes.values, "name": [lens.code_labels.get(c, str(c)) for c in codes],
                         "sdgs": [tuple(Lens.bits(lens.masks.get(c, 0))) for c in codes],
                         "n": d["n"].astype(int).values, "tone": d["m"].astype(float).values,
                         "n_neg": d["x"].astype(float).astype(int).values})


def topic_edges() -> pd.DataFrame:
    """Columns: ``source, target, n, tone, n_neg`` (World Bank topics of SDGs 2, 3, 6, 7, 10, 13;
    edges with >= 2000 articles)."""
    d = _long(E2)
    d = d[d["kind"] == "te"]
    return pd.DataFrame({"source": d["a"].astype(int).values, "target": d["b"].astype(int).values,
                         "n": d["n"].astype(int).values, "tone": d["m"].astype(float).values,
                         "n_neg": d["x"].astype(float).astype(int).values})


def country_edges(sdg: int | None = None) -> pd.DataFrame:
    """Columns: ``source, target, sdg, n, tone, n_neg``.

    ``sdg = 0`` rows count all SDG-coded articles (edges with >= 3000 articles); rows for SDG 2, 6, 7
    and 13 keep edges with >= 1000 articles.
    """
    d = _long(E2)
    d = d[d["kind"] == "ce"]
    out = pd.DataFrame({"source": d["a"].values, "target": d["c"].values, "sdg": d["b"].astype(int).values,
                        "n": d["n"].astype(int).values, "tone": d["m"].astype(float).values,
                        "n_neg": d["x"].astype(float).astype(int).values})
    if sdg is not None:
        out = out[out["sdg"] == int(sdg)].reset_index(drop=True)
    return out


def articles(annotate: bool = True) -> pd.DataFrame:
    """Article-level sample (2026-11-25): ``d, tone, k, cs`` (+ ``sm, uu`` with ``annotate``)."""
    d = _long(SAMPLE)
    d = d[d["kind"] == "ar"]
    fr = pd.DataFrame({"d": pd.to_datetime(d["p"]).dt.date.values, "tone": d["m"].astype(float).values,
                       "k": [[int(x) for x in s.split(";")] if s else [] for s in d["a"]],
                       "cs": [s.split(";") if s else [] for s in d["c"]]})
    if annotate:
        from .lens import sdg_lens
        from .local import annotate as _ann

        fr = _ann(fr, sdg_lens())
    return fr


def sample_reference() -> pd.DataFrame:
    """BigQuery aggregates of :func:`articles` (all thresholds = 1), for equivalence tests."""
    d = _long(SAMPLE)
    d = d[d["kind"].str.startswith("q")].copy()
    d["kind"] = d["kind"].str[1:]
    return d.reset_index(drop=True)


def reproduction_2019() -> pd.DataFrame:
    """Published 2019 country totals of the 2021 package next to a 12-day re-extraction.

    Columns ``fips, published_total, published_water, sample_total, sample_water, sample_sdg6``.
    ``published_*`` are the totals of ``country_topic.csv`` of Honti et al. (2021) (all articles with a
    World Bank topic, and those with topic 137 *Water*); ``sample_*`` were extracted from the 15th day
    of every month of 2019 with all location types (multiply by 365/12 to compare). Missing values
    mark countries present in only one of the two sources.
    """
    with _path("reproduction_2019.csv").open("rb") as fh:
        return pd.read_csv(fh, keep_default_na=False, na_values=[""])


def sdg_label(g: int, short: bool = False) -> str:
    """``"SDG 6 Clean water and sanitation"`` (or ``"SDG 6"`` with ``short=True``)."""
    return f"SDG {g}" if short else f"SDG {g} {SDG_NAMES.get(int(g), '')}".strip()
