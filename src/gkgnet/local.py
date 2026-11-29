"""Local (pandas) backend with exactly the semantics of the BigQuery lens pipeline.

Use it for raw GKG files downloaded from data.gdeltproject.org, for the bundled article sample, for
teaching, and as the reference implementation against which the SQL builders are tested.

The input is an *article frame* with one row per article and the columns

``d`` (date), ``tone`` (float), ``k`` (list of lens codes), ``cs`` (list of FIPS country codes).

:func:`annotate` adds ``sm`` and ``uu`` (see :mod:`gkgnet.lens`). :func:`aggregate` returns the
long-format table ``kind, p, a, b, c, n, m, x`` produced by :func:`gkgnet.sql.lens_aggregate_sql`.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence

import numpy as np
import pandas as pd

from . import geo
from .lens import Lens

__all__ = ["articles_from_gkg", "annotate", "aggregate", "LONG_COLUMNS"]

LONG_COLUMNS = ["kind", "p", "a", "b", "c", "n", "m", "x"]


def articles_from_gkg(raw: pd.DataFrame, lens: Lens, *, loc_types="all") -> pd.DataFrame:
    """Article frame from raw GKG 2.1 records (columns DATE, Themes or V2Themes, Locations, V2Tone)."""
    lt = set(geo.resolve(loc_types))
    themes_col = "Themes" if "Themes" in raw.columns else "V2Themes"
    pre = lens.prefix
    out = []
    for date, th, loc, tone in zip(raw["DATE"], raw[themes_col], raw["Locations"], raw["V2Tone"]):
        codes = []
        for t in str(th or "").split(";"):
            t = t.split(",")[0]
            if not t.startswith(pre):
                continue
            if lens.numeric:
                part = t[len(pre):].split("_", 1)[0]
                if part.isdigit():
                    codes.append(int(part))
            else:
                codes.append(t)
        cs = set()
        for l in str(loc or "").split(";"):
            f = l.split("#")
            if len(f) > 2 and f[0].isdigit() and int(f[0]) in lt and f[2]:
                cs.add(f[2])
        s = str(date)
        d = pd.Timestamp(f"{s[:4]}-{s[4:6]}-{s[6:8]}").date()
        try:
            tv = float(str(tone).split(",")[0])
        except ValueError:
            tv = np.nan
        out.append((d, tv, codes, sorted(cs)))
    fr = pd.DataFrame(out, columns=["d", "tone", "k", "cs"])
    return annotate(fr, lens)


def annotate(frame: pd.DataFrame, lens: Lens, *, drop_empty: bool = True) -> pd.DataFrame:
    """Add ``k`` (lens codes only), ``sm`` and ``uu``; optionally drop articles outside the lens."""
    res = [lens.article(k) for k in frame["k"]]
    fr = frame.copy()
    fr["k"] = [r[0] for r in res]
    fr["sm"] = [r[1] for r in res]
    fr["uu"] = [r[2] for r in res]
    if drop_empty:
        fr = fr[fr["sm"] > 0].reset_index(drop=True)
    return fr


def _regions(cs: Sequence[str], regions: Mapping[str, Iterable[str]]) -> list[str]:
    s = set(cs)
    out = ["WORLD"]
    for name, members in regions.items():
        if s & set(members):
            out.append(name)
    return out


def _bits(mask: int, n_groups: int) -> list[int]:
    return [b + 1 for b in range(n_groups) if (mask >> b) & 1]


def aggregate(frame: pd.DataFrame, lens: Lens, *, regions: Mapping[str, Iterable[str]] | None = None,
              focus_groups: Sequence[int] = (2, 3, 6, 7, 10, 13), country_groups: Sequence[int] = (2, 6, 7, 13),
              thresholds: Mapping[str, int] | None = None, kinds: Iterable[str] | None = None) -> pd.DataFrame:
    """All long-format aggregates (see :data:`gkgnet.sql.KINDS`) from an annotated article frame."""
    regions = dict(regions if regions is not None else geo.DEFAULT_REGIONS)
    th = {"hs_world": 1000, "hs_region": 100, "te": 2000, "ce_all": 3000, "ce_group": 1000}
    th.update(thresholds or {})
    kinds = set(kinds or ["cm", "dd", "hs", "pc", "tn", "te", "ce"])
    G = lens.n_groups
    fr = frame.copy()
    fr["mo"] = pd.to_datetime(fr["d"]).dt.strftime("%Y-%m")
    fr["ds"] = pd.to_datetime(fr["d"]).dt.strftime("%Y-%m-%d")
    fr["rg"] = [_regions(cs, regions) for cs in fr["cs"]]
    fr["sg"] = [[0] + _bits(m, G) for m in fr["sm"]]
    out = []

    def agg(df, keys):
        g = df.groupby(keys, sort=False)
        r = g.agg(n=("tone", "size"), st=("tone", "sum"), nt=("tone", "count"),
                  nn=("tone", lambda s: int((s < 0).sum())))
        r["m"] = r["st"] / r["nt"]
        return r.reset_index()

    if "cm" in kinds:
        e = fr[["mo", "cs", "rg", "sg", "tone"]].copy()
        # units: every mentioned country plus the regions (a region named like a mentioned country,
        # e.g. 'HU', is not counted twice)
        e["u"] =[list(c) + [r for r in rg if r == "WORLD" or r not in c] for c, rg in zip(e["cs"], e["rg"])]
        e = e.explode("u").explode("sg")
        r = agg(e, ["mo", "u", "sg"])
        out.append(pd.DataFrame({"kind": "cm", "p": r["mo"], "a": r["u"], "b": r["sg"].astype(int), "c": "",
                                 "n": r["n"], "m": r["m"], "x": r["nn"].astype(float)}))
    if kinds & {"dd", "hs"}:
        e = fr[["ds", "rg", "sg", "sm", "tone"]].explode("rg")
        if "dd" in kinds:
            r = agg(e.explode("sg"), ["ds", "rg", "sg"])
            out.append(pd.DataFrame({"kind": "dd", "p": r["ds"], "a": r["rg"], "b": r["sg"].astype(int), "c": "",
                                     "n": r["n"], "m": r["m"], "x": r["nn"].astype(float)}))
        if "hs" in kinds:
            r = agg(e, ["rg", "sm"])
            keep = r["n"] >= np.where(r["rg"] == "WORLD", th["hs_world"], th["hs_region"])
            r = r[keep]
            out.append(pd.DataFrame({"kind": "hs", "p": "ALL", "a": r["rg"], "b": r["sm"].astype(int), "c": "",
                                     "n": r["n"], "m": r["m"], "x": r["nn"].astype(float)}))
    if "pc" in kinds:
        rows = []
        for mo, rg, sm, uu, tone in zip(fr["mo"], fr["rg"], fr["sm"], fr["uu"], fr["tone"]):
            bits = _bits(sm, G)
            for i, g1 in enumerate(bits):
                for g2 in bits[i + 1:]:
                    sup = Lens.pair_supported(g1, g2, uu)
                    for r in rg:
                        rows.append((mo, r, g1, g2, sup, tone))
        e = pd.DataFrame(rows, columns=["mo", "r", "g1", "g2", "sup", "tone"])
        g = e.groupby(["mo", "r", "g1", "g2"], sort=False)
        r = g.agg(n=("tone", "size"), ns=("sup", "sum"), st=("tone", "sum"), nt=("tone", "count")).reset_index()
        out.append(pd.DataFrame({"kind": "pc", "p": r["mo"], "a": r["g1"].astype(str), "b": r["g2"].astype(int),
                                 "c": r["r"], "n": r["n"], "m": r["ns"].astype(float), "x": r["st"] / r["nt"]}))
    if "tn" in kinds:
        e = fr[["k", "tone"]].explode("k").dropna(subset=["k"])
        r = agg(e, ["k"])
        out.append(pd.DataFrame({"kind": "tn", "p": "ALL", "a": r["k"].astype(str), "b": 0, "c": "WORLD",
                                 "n": r["n"], "m": r["m"], "x": r["nn"].astype(float)}))
    if "te" in kinds:
        fm = lens.mask_of(focus_groups)
        rows = []
        for k, tone in zip(fr["k"], fr["tone"]):
            kn = sorted(c for c in k if lens.masks.get(c, 0) & fm)
            for i, a in enumerate(kn):
                for b in kn[i + 1:]:
                    rows.append((a, b, tone))
        e = pd.DataFrame(rows, columns=["k1", "k2", "tone"])
        r = agg(e, ["k1", "k2"])
        r = r[r["n"] >= th["te"]]
        out.append(pd.DataFrame({"kind": "te", "p": "ALL", "a": r["k1"].astype(str), "b": r["k2"].astype(int),
                                 "c": "WORLD", "n": r["n"], "m": r["m"], "x": r["nn"].astype(float)}))
    if "ce" in kinds:
        cm_ = lens.mask_of(country_groups)
        rows = []
        for cs, sm, tone in zip(fr["cs"], fr["sm"], fr["tone"]):
            cs = sorted(cs)
            ss = [0] + _bits(sm & cm_, G)
            for i, a in enumerate(cs):
                for b in cs[i + 1:]:
                    for s in ss:
                        rows.append((a, b, s, tone))
        e = pd.DataFrame(rows, columns=["c1", "c2", "s", "tone"])
        r = agg(e, ["c1", "c2", "s"])
        r = r[r["n"] >= np.where(r["s"] == 0, th["ce_all"], th["ce_group"])]
        out.append(pd.DataFrame({"kind": "ce", "p": "ALL", "a": r["c1"], "b": r["s"].astype(int), "c": r["c2"],
                                 "n": r["n"], "m": r["m"], "x": r["nn"].astype(float)}))
    res = pd.concat(out, ignore_index=True) if out else pd.DataFrame(columns=LONG_COLUMNS)
    res["n"] = res["n"].astype(int)
    return res.sort_values(["kind", "p", "a", "b", "c"]).reset_index(drop=True)
