"""Validated SQL builders for the GDELT GKG on BigQuery.

Design rule (from the 2026-11-29 pilot): scan the public GKG **once** with the cheapest column
set that carries the needed information, materialise a slim article-level table in the user's own
project, and compute every statistic and network from that table.

Measured on 2019 (BigQuery dry runs):

* original Mendeley column set (GKGRECORDID, SourceCommonName, DocumentIdentifier, V2Themes,
  V2Locations, V2Tone): ~245 GB per full-year scan;
* slim V1 column set (GKGRECORDID, Themes, Locations, V2Tone [+SourceCommonName]): ~109-112 GB;
* V1 vs V2 extraction differs for 0.014 % of articles (WB theme sets) and 0.4 % (type-4 location sets);
* statistics and networks from the slim table cost ~0.3 GB for a 12-day sample (vs 3.1 GB raw).

All builders return plain SQL strings (BigQuery Standard SQL). Every interpolated value is
validated in :mod:`gkgnet._checks`.
"""
from __future__ import annotations

import datetime as _dt
from collections.abc import Iterable, Mapping, Sequence

from . import _checks as C
from . import geo

__all__ = ["GKG_TABLE", "KINDS", "DEFAULT_THRESHOLDS", "lens_extract_sql", "lens_materialize_sql", "lens_aggregate_sql",
           "partition_filter", "sample_days", "slim_select", "materialize_sql", "country_topic_sql", "country_group_sql",
           "country_network_sql", "topic_network_sql", "daily_series_sql", "variants_summary_sql"]

GKG_TABLE = "gdelt-bq.gdeltv2.gkg_partitioned"

_WB_RE = r"r'^WB_(\d+)_'"
_WB_OK = r"r'^WB_\d+_'"


# --------------------------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------------------------
def partition_filter(start=None, end=None, days: Iterable | None = None) -> str:
    """Partition-pruning predicate on ``_PARTITIONTIME``.

    Either a half-open interval ``[start, end)`` or an explicit list of ``days`` (sampling design).
    """
    if days is not None:
        ds = sorted({C.as_date(d) for d in days})
        if not ds:
            raise ValueError("days: empty")
        inner = ",".join(f"TIMESTAMP('{d.isoformat()}')" for d in ds)
        return f"_PARTITIONTIME IN ({inner})"
    if start is None or end is None:
        raise ValueError("give start and end (half-open) or days")
    s, e = C.as_date(start), C.as_date(end)
    if e <= s:
        raise ValueError("end must be after start")
    return f"_PARTITIONTIME >= TIMESTAMP('{s.isoformat()}') AND _PARTITIONTIME < TIMESTAMP('{e.isoformat()}')"


def sample_days(start, end, every: int = 30, offset: int = 14) -> list[_dt.date]:
    """Systematic sample of days (e.g. one day per ~month) for cheap pilot estimates."""
    s, e = C.as_date(start), C.as_date(end)
    if every < 1:
        raise ValueError("every >= 1")
    out, d = [], s + _dt.timedelta(days=offset)
    while d < e:
        out.append(d)
        d += _dt.timedelta(days=every)
    return out


def _bt(table: str) -> str:
    return f"`{C.table_id(table)}`"


# --------------------------------------------------------------------------------------------
# 1) slim extraction from the public GKG
# --------------------------------------------------------------------------------------------
def slim_select(start=None, end=None, days=None, *, keep_source: bool = True, keep_url: bool = False,
                extra_prefixes: Sequence[str] = (), require_wb: bool = True,
                table: str = GKG_TABLE) -> str:
    """Article-level slim extraction.

    Output columns: ``d`` (partition date), ``id``, [``src``], [``url``], ``tone`` (V2Tone[0]),
    ``wb`` (ARRAY<INT64> distinct World Bank topic ids), [``themes_x`` ARRAY<STRING> other
    prefixes], ``loc`` (ARRAY<STRUCT<t INT64, cc STRING>> distinct location type + FIPS country).
    """
    pf = partition_filter(start, end, days)
    cols = ["DATE(_PARTITIONTIME) AS d", "GKGRECORDID AS id"]
    if keep_source:
        cols.append("SourceCommonName AS src")
    if keep_url:
        cols.append("DocumentIdentifier AS url")
    cols.append("SAFE_CAST(SPLIT(V2Tone, ',')[SAFE_OFFSET(0)] AS FLOAT64) AS tone")
    cols.append(
        "ARRAY(SELECT DISTINCT SAFE_CAST(REGEXP_EXTRACT(t, " + _WB_RE + ") AS INT64)\n"
        "        FROM UNNEST(SPLIT(Themes, ';')) t WHERE REGEXP_CONTAINS(t, " + _WB_OK + ")) AS wb"
    )
    if extra_prefixes:
        conds = " OR ".join(f"STARTS_WITH(t, '{C.prefix(p)}')" for p in extra_prefixes)
        cols.append(f"ARRAY(SELECT DISTINCT t FROM UNNEST(SPLIT(Themes, ';')) t WHERE {conds}) AS themes_x")
    cols.append(
        "ARRAY(SELECT DISTINCT AS STRUCT SAFE_CAST(SPLIT(l, '#')[SAFE_OFFSET(0)] AS INT64) AS t,\n"
        "                                SPLIT(l, '#')[SAFE_OFFSET(2)] AS cc\n"
        "        FROM UNNEST(SPLIT(Locations, ';')) l\n"
        "        WHERE l != '' AND SPLIT(l, '#')[SAFE_OFFSET(2)] != '') AS loc"
    )
    where = [pf]
    if require_wb:
        where.append(r"Themes LIKE '%WB\\_%'")
    return "SELECT\n  " + ",\n  ".join(cols) + f"\nFROM {_bt(table)}\nWHERE " + "\n  AND ".join(where)


def materialize_sql(dest: str, select_sql: str, *, cluster_by: Sequence[str] = ("d",),
                    partition_by_date: bool = False, expiration_days: int | None = None) -> str:
    """``CREATE OR REPLACE TABLE`` wrapper.

    Note: in the BigQuery *sandbox* every partition expires 60 days after its partition date, so a
    historical table partitioned by ``d`` is emptied immediately (observed in the pilot). Default is
    therefore clustering, not partitioning.
    """
    opts = []
    if expiration_days is not None:
        opts.append(f"expiration_timestamp = TIMESTAMP_ADD(CURRENT_TIMESTAMP(), INTERVAL {int(expiration_days)} DAY)")
    part = "PARTITION BY d\n" if partition_by_date else ""
    clus = ("CLUSTER BY " + ", ".join(c for c in cluster_by if c.isidentifier()) + "\n") if cluster_by else ""
    o = ("OPTIONS(" + ", ".join(opts) + ")\n") if opts else ""
    return f"CREATE OR REPLACE TABLE {_bt(dest)}\n{part}{clus}{o}AS\n{select_sql}"


# --------------------------------------------------------------------------------------------
# 2) analyses on the slim table
# --------------------------------------------------------------------------------------------
def _articles_cte(table: str, topics: Sequence[int] | None, loc_types, start=None, end=None) -> str:
    lt = geo.resolve(loc_types)
    tp = (f"ARRAY(SELECT w FROM UNNEST(wb) w WHERE w IN ({C.sql_in(C.int_list(topics, 'topics'))}))"
          if topics is not None else "wb")
    cs = ("ARRAY(SELECT DISTINCT x.cc FROM UNNEST(loc) x)" if lt == geo.PRESETS["all"]
          else f"ARRAY(SELECT DISTINCT x.cc FROM UNNEST(loc) x WHERE x.t IN ({C.sql_in(lt)}))")
    where = ""
    if start is not None or end is not None:
        s, e = C.as_date(start), C.as_date(end)
        where = f"\n  WHERE d >= DATE '{s.isoformat()}' AND d < DATE '{e.isoformat()}'"
    return (f"a AS (\n  SELECT id, d, tone, wb,\n    {tp} AS tp,\n    {cs} AS cs\n"
            f"  FROM {_bt(table)}{where}\n)")


def _tone_cols(pos: float, neg: float, prefix: str = "") -> tuple[str, str]:
    p, n = C.number(pos, "pos"), C.number(neg, "neg")
    if n >= p:
        raise ValueError("neg threshold must be below pos threshold")
    return f"COUNTIF(tone > {p:g})", f"COUNTIF(tone < {n:g})"


def country_topic_sql(table: str, topics: Sequence[int] | None, loc_types="all", *,
                      pos: float = 10, neg: float = -10, start=None, end=None) -> str:
    """Per country x topic statistics (cf. Mendeley script 2 / ``country_topic.csv``).

    ``TOTAL_NEWS_COUNT`` = WB-tagged articles located in the country (same location types).
    Defaults ``pos=10, neg=-10`` reproduce the original definition; see the documentation for why
    distribution-based thresholds are recommended.
    """
    pc, nc = _tone_cols(pos, neg)
    return (
        f"WITH {_articles_cte(table, topics, loc_types, start, end)},\n"
        "tot AS (SELECT cc AS COUNTRY, COUNT(*) AS TOTAL_NEWS_COUNT FROM a, UNNEST(cs) cc GROUP BY cc),\n"
        "ct AS (\n"
        "  SELECT cc AS COUNTRY, w AS TOPIC, COUNT(*) AS NEWS_COUNT, AVG(tone) AS AVG_TONE,\n"
        f"         {pc} AS POSITIVE_NEWS_COUNT, {nc} AS NEGATIVE_NEWS_COUNT\n"
        "  FROM a, UNNEST(cs) cc, UNNEST(tp) w GROUP BY cc, w\n"
        ")\n"
        "SELECT ct.*, tot.TOTAL_NEWS_COUNT,\n"
        "  SAFE_DIVIDE(NEWS_COUNT, TOTAL_NEWS_COUNT) AS NEWS_PERCENT,\n"
        "  SAFE_DIVIDE(POSITIVE_NEWS_COUNT, NEWS_COUNT) AS POSITIVE_NEWS_PERCENT,\n"
        "  SAFE_DIVIDE(NEGATIVE_NEWS_COUNT, NEWS_COUNT) AS NEGATIVE_NEWS_PERCENT\n"
        "FROM ct JOIN tot USING (COUNTRY)"
    )


def _groups_cte(groups: Mapping[int | str, Sequence[int]]) -> str:
    rows = []
    for g, codes in groups.items():
        gl = str(g)
        if not gl.replace("_", "").isalnum():
            raise ValueError(f"invalid group label {g!r}")
        for c in C.int_list(codes, f"group {g}"):
            rows.append(f"STRUCT('{gl}' AS grp, {c} AS code)")
    return "g AS (SELECT * FROM UNNEST([" + ", ".join(rows) + "]))"


def country_group_sql(table: str, groups: Mapping[int | str, Sequence[int]], loc_types="all", *,
                      pos: float = 10, neg: float = -10, start=None, end=None) -> str:
    """Per country x topic *group* (e.g. SDG) statistics; an article counts once per group."""
    pc, nc = _tone_cols(pos, neg)
    return (
        f"WITH {_articles_cte(table, None, loc_types, start, end)},\n{_groups_cte(groups)},\n"
        "ag AS (SELECT DISTINCT a.id, g.grp FROM a, UNNEST(a.wb) w JOIN g ON g.code = w),\n"
        "tot AS (SELECT cc AS COUNTRY, COUNT(*) AS TOTAL_NEWS_COUNT FROM a, UNNEST(cs) cc GROUP BY cc),\n"
        "cg AS (\n"
        "  SELECT cc AS COUNTRY, ag.grp AS GRP, COUNT(*) AS NEWS_COUNT, AVG(a.tone) AS AVG_TONE,\n"
        f"         {pc.replace('tone', 'a.tone')} AS POSITIVE_NEWS_COUNT, {nc.replace('tone', 'a.tone')} AS NEGATIVE_NEWS_COUNT\n"
        "  FROM ag JOIN a USING (id), UNNEST(a.cs) cc GROUP BY cc, ag.grp\n"
        ")\n"
        "SELECT cg.*, tot.TOTAL_NEWS_COUNT, SAFE_DIVIDE(NEWS_COUNT, TOTAL_NEWS_COUNT) AS NEWS_PERCENT\n"
        "FROM cg JOIN tot USING (COUNTRY)"
    )


def country_network_sql(table: str, topics: Sequence[int] | None, loc_types="all", *,
                        layer_by_topic: bool = False, pos: float = 10, neg: float = -10,
                        start=None, end=None) -> str:
    """Country co-occurrence network (undirected, Source < Target) of articles on ``topics``."""
    pc, nc = _tone_cols(pos, neg)
    layer_sel = "w AS Layer, " if layer_by_topic else ""
    layer_from = ", UNNEST(tp) w" if layer_by_topic else ""
    layer_grp = "Layer, " if layer_by_topic else ""
    return (
        f"WITH {_articles_cte(table, topics, loc_types, start, end)},\n"
        "s AS (SELECT * FROM a WHERE ARRAY_LENGTH(tp) > 0)\n"
        f"SELECT {layer_sel}c1 AS Source, c2 AS Target, COUNT(*) AS Weight, AVG(tone) AS AVG_TONE,\n"
        f"  {pc} AS Weight_POS, {nc} AS Weight_NEG\n"
        f"FROM s, UNNEST(cs) c1, UNNEST(cs) c2{layer_from}\n"
        f"WHERE c1 < c2\nGROUP BY {layer_grp}Source, Target"
    )


def topic_network_sql(table: str, topics: Sequence[int] | None, loc_types=None, *,
                      layer_by_country: bool = False, start=None, end=None) -> str:
    """Topic co-occurrence network with node totals (``SOURCE_TOTAL``, ``TARGET_TOTAL``, ``N_DOCS``).

    Node totals make normalisations (Jaccard, association strength, PMI/lift) and the detection
    of taxonomy-implied edges possible without another query. ``loc_types=None`` keeps articles
    without location; otherwise only located articles are used.
    """
    require_loc = loc_types is not None
    cte = _articles_cte(table, topics, loc_types if require_loc else "all", start, end)
    filt = "ARRAY_LENGTH(tp) > 0" + (" AND ARRAY_LENGTH(cs) > 0" if require_loc else "")
    if layer_by_country:
        return (
            f"WITH {cte},\ns AS (SELECT * FROM a WHERE {filt}),\n"
            "n AS (SELECT cc AS Layer, w AS node, COUNT(*) AS cnt FROM s, UNNEST(cs) cc, UNNEST(tp) w GROUP BY 1, 2),\n"
            "nd AS (SELECT cc AS Layer, COUNT(*) AS N_DOCS FROM s, UNNEST(cs) cc GROUP BY 1),\n"
            "e AS (SELECT cc AS Layer, t1 AS Source, t2 AS Target, COUNT(*) AS Weight, AVG(tone) AS AVG_TONE\n"
            "      FROM s, UNNEST(cs) cc, UNNEST(tp) t1, UNNEST(tp) t2 WHERE t1 < t2 GROUP BY 1, 2, 3)\n"
            "SELECT e.*, ns.cnt AS SOURCE_TOTAL, nt.cnt AS TARGET_TOTAL, nd.N_DOCS\n"
            "FROM e JOIN n ns ON ns.Layer = e.Layer AND ns.node = e.Source\n"
            "       JOIN n nt ON nt.Layer = e.Layer AND nt.node = e.Target\n"
            "       JOIN nd ON nd.Layer = e.Layer"
        )
    return (
        f"WITH {cte},\ns AS (SELECT * FROM a WHERE {filt}),\n"
        "n AS (SELECT w AS node, COUNT(*) AS cnt FROM s, UNNEST(tp) w GROUP BY 1),\n"
        "e AS (SELECT t1 AS Source, t2 AS Target, COUNT(*) AS Weight, AVG(tone) AS AVG_TONE\n"
        "      FROM s, UNNEST(tp) t1, UNNEST(tp) t2 WHERE t1 < t2 GROUP BY 1, 2)\n"
        "SELECT e.*, ns.cnt AS SOURCE_TOTAL, nt.cnt AS TARGET_TOTAL, (SELECT COUNT(*) FROM s) AS N_DOCS\n"
        "FROM e JOIN n ns ON ns.node = e.Source JOIN n nt ON nt.node = e.Target"
    )


def daily_series_sql(table: str, topics: Sequence[int] | None, loc_types="all", *,
                     by_country: bool = True, start=None, end=None) -> str:
    """Daily article counts and mean tone (per country), the basis of monitoring dashboards."""
    if by_country:
        return (f"WITH {_articles_cte(table, topics, loc_types, start, end)}\n"
                "SELECT d, cc AS COUNTRY, COUNTIF(ARRAY_LENGTH(tp) > 0) AS NEWS_COUNT, COUNT(*) AS TOTAL_NEWS_COUNT,\n"
                "  AVG(IF(ARRAY_LENGTH(tp) > 0, tone, NULL)) AS AVG_TONE\n"
                "FROM a, UNNEST(cs) cc GROUP BY d, cc")
    return (f"WITH {_articles_cte(table, topics, loc_types, start, end)}\n"
            "SELECT d, COUNTIF(ARRAY_LENGTH(tp) > 0) AS NEWS_COUNT, COUNT(*) AS TOTAL_NEWS_COUNT,\n"
            "  AVG(IF(ARRAY_LENGTH(tp) > 0, tone, NULL)) AS AVG_TONE\nFROM a GROUP BY d")


def variants_summary_sql(table: str, topics: Sequence[int] | None,
                         variants: Mapping[str, object] | None = None, *, focus=("US", "HU")) -> str:
    """Compare location-type variants in one scan of the slim table (pilot query D1)."""
    variants = variants or {k: k for k in ("all", "country", "city", "mendeley_scripts")}
    tp = (f"EXISTS(SELECT 1 FROM UNNEST(wb) w WHERE w IN ({C.sql_in(C.int_list(topics, 'topics'))}))"
          if topics is not None else "TRUE")
    parts = []
    for name, lt in variants.items():
        if not str(name).isidentifier():
            raise ValueError(f"invalid variant name {name!r}")
        cs = f"ARRAY(SELECT DISTINCT x.cc FROM UNNEST(loc) x WHERE x.t IN ({C.sql_in(geo.resolve(lt))}))"
        parts.append(f"SELECT '{name}' AS variant, id, wb, sel, {cs} AS cs FROM f")
    for cc in focus:
        if not (isinstance(cc, str) and cc.isalnum() and len(cc) <= 3):
            raise ValueError(f"invalid focus country {cc!r}")
    focus_cols = ",\n  ".join(f"MAX(IF(cc = '{cc}', tot, NULL)) AS tot_{cc}, MAX(IF(cc = '{cc}', sel, NULL)) AS sel_{cc}"
                              for cc in focus)
    return (
        f"WITH f AS (SELECT id, wb, loc, {tp} AS sel FROM {_bt(table)}),\n"
        "v AS (\n  " + "\n  UNION ALL ".join(parts) + "\n),\n"
        "agg AS (SELECT variant, cc, COUNT(*) AS tot, COUNTIF(sel) AS sel FROM v, UNNEST(cs) cc GROUP BY variant, cc)\n"
        "SELECT variant, COUNT(*) AS n_countries, SUM(tot) AS sum_tot, SUM(sel) AS sum_sel,\n  "
        f"{focus_cols}\nFROM agg GROUP BY variant ORDER BY variant"
    )


# --------------------------------------------------------------------------------------------
# 3) lens pipeline (bitmask design, 2026): extraction -> compact table -> long-format aggregates
# --------------------------------------------------------------------------------------------
#: Long-format output kinds of :func:`lens_aggregate_sql` and :func:`gkgnet.local.aggregate`.
KINDS = {
    "cm": "month x unit (country or region) x group; b=0 is 'any group'",
    "dd": "day x region x group; b=0 is 'any group'",
    "hs": "group sets (hyperedges, b = bitmask) per region over the window",
    "pc": "month x region x group pair: n = co-occurrence, m = content-supported co-occurrence",
    "tn": "lens-code nodes over the window",
    "te": "lens-code edges among codes of the focus groups",
    "ce": "country co-mention edges; b = group (0: any)",
}

DEFAULT_THRESHOLDS = {"hs_world": 1000, "hs_region": 100, "te": 2000, "ce_all": 3000, "ce_group": 1000}


def _mask_expr(lens, var: str) -> str:
    if lens.numeric:
        return f"z.lk[OFFSET({var})]"
    whens = " ".join(f"WHEN '{c}' THEN {m}" for c, m in sorted(lens.masks.items()))
    return f"(CASE {var} {whens} ELSE 0 END)"


def _z_cte(lens) -> str:
    return f"z AS (SELECT [{','.join(map(str, lens.lookup_array()))}] AS lk)" if lens.numeric else ""


def lens_extract_sql(lens, start=None, end=None, days=None, *, loc_types="all", table: str = GKG_TABLE) -> str:
    """One scan of the public GKG -> compact lens table ``d, tone, k, cs, sm, uu``.

    Only articles that touch the lens are kept. ``cs`` holds the distinct FIPS country codes of the
    selected location types. Costs (2026, Themes + Locations + V2Tone): ~0.19 GB per day.
    """
    pf = partition_filter(start, end, days)
    lt = geo.resolve(loc_types)
    pre = C.prefix(lens.prefix)
    if lens.numeric:
        kexpr = (f"ARRAY(SELECT DISTINCT c FROM UNNEST(SPLIT(Themes, ';')) t,\n"
                 f"          UNNEST([SAFE_CAST(REGEXP_EXTRACT(t, r'^{pre}(\\d+)_') AS INT64)]) c\n"
                 f"          WHERE c IN UNNEST([{C.sql_in(lens.codes)}]))")
    else:
        kexpr = ("ARRAY(SELECT DISTINCT t FROM UNNEST(SPLIT(Themes, ';')) t WHERE t IN ("
                 + ",".join(f"'{c}'" for c in lens.codes) + "))")
    lfilter = "" if lt == geo.PRESETS["all"] else f" AND SPLIT(l, '#')[SAFE_OFFSET(0)] IN ({','.join(repr(str(t)) for t in lt)})"
    like = pre.replace("_", "\\\\_")
    zc = _z_cte(lens)
    head = f"WITH {zc},\nr AS (" if zc else "WITH r AS ("
    cross = " CROSS JOIN z" if zc else ""
    return f"""{head}
  SELECT DATE(_PARTITIONTIME) AS d,
    SAFE_CAST(SPLIT(V2Tone, ',')[SAFE_OFFSET(0)] AS FLOAT64) AS tone,
    {kexpr} AS k,
    ARRAY(SELECT DISTINCT SPLIT(l, '#')[SAFE_OFFSET(2)] FROM UNNEST(SPLIT(Locations, ';')) l
          WHERE l != '' AND SPLIT(l, '#')[SAFE_OFFSET(2)] != ''{lfilter}) AS cs
  FROM {_bt(table)}
  WHERE {pf}
    AND Themes LIKE '%{like}%'
),
m AS (
  SELECT d, tone, k, cs, ARRAY(SELECT {_mask_expr(lens, 'kk')} FROM UNNEST(k) kk) AS ms
  FROM r{cross} WHERE ARRAY_LENGTH(k) > 0
),
q AS (
  SELECT d, tone, k, cs, ms,
    (SELECT BIT_OR(x) FROM UNNEST(ms) x) AS sm,
    (SELECT IFNULL(BIT_OR(x & y), 0) FROM UNNEST(ms) x WITH OFFSET i, UNNEST(ms) y WITH OFFSET j WHERE i < j) AS tw
  FROM m
)
SELECT d, tone, k, cs, sm,
  ARRAY(SELECT DISTINCT x & (sm & ~tw) FROM UNNEST(ms) x WHERE BIT_COUNT(x & (sm & ~tw)) >= 2) AS uu
FROM q"""


def lens_materialize_sql(dest: str, lens, start=None, end=None, days=None, **kw) -> str:
    """``CREATE OR REPLACE TABLE dest CLUSTER BY d AS`` + :func:`lens_extract_sql`."""
    return f"CREATE OR REPLACE TABLE {_bt(dest)}\nCLUSTER BY d AS\n" + lens_extract_sql(lens, start, end, days, **kw)


def _region_array(regions) -> str:
    parts = ["['WORLD']"]
    for name, members in regions.items():
        if not (isinstance(name, str) and name.isalnum() and name.upper() == name):
            raise ValueError(f"invalid region name {name!r}")
        if any(not (isinstance(m, str) and len(m) == 2 and m.isalnum()) for m in members):
            raise ValueError(f"region {name}: members must be 2-character FIPS codes")
        mem = ",".join(f"'{m}'" for m in members)
        parts.append(f"IF(EXISTS(SELECT 1 FROM UNNEST(cs) c WHERE c IN ({mem})), ['{name}'], [])")
    return "ARRAY_CONCAT(" + ",\n      ".join(parts) + ")"


def lens_aggregate_sql(table: str, lens, kinds=("cm", "dd", "hs"), *, regions=None,
                       focus_groups=(2, 3, 6, 7, 10, 13), country_groups=(2, 6, 7, 13),
                       thresholds=None, start=None, end=None) -> str:
    """Long-format aggregates ``kind, p, a, b, c, n, m, x`` from a compact lens table.

    Two-stage design: articles are first grouped by their group bitmask (and period / unit), the
    bits are expanded only afterwards, so the cost is independent of the number of groups.
    The pandas twin is :func:`gkgnet.local.aggregate`.
    """
    regions = dict(regions if regions is not None else geo.DEFAULT_REGIONS)
    th = dict(DEFAULT_THRESHOLDS, **(thresholds or {}))
    kinds = [k for k in kinds]
    bad = [k for k in kinds if k not in KINDS]
    if bad:
        raise ValueError(f"unknown kinds {bad}; choose from {sorted(KINDS)}")
    G = lens.n_groups
    bits = f"ARRAY(SELECT b + 1 FROM UNNEST(GENERATE_ARRAY(0, {G - 1})) b WHERE (sm >> b) & 1 = 1)"
    where = ""
    if start is not None or end is not None:
        s, e = C.as_date(start), C.as_date(end)
        where = f"\n  WHERE d >= DATE '{s.isoformat()}' AND d < DATE '{e.isoformat()}'"
    ctes = []
    if "te" in kinds and lens.numeric:
        ctes.append(_z_cte(lens))
    ctes.append(f"""a AS (
  SELECT d, FORMAT_DATE('%Y-%m', d) AS mo, tone, k, cs, sm, uu,
    {_region_array(regions)} AS rg
  FROM {_bt(table)}{where}
)""")
    sel = []
    agg = "COUNT(*) AS nr, SUM(tone) AS st, COUNT(tone) AS nt, COUNTIF(tone < 0) AS nn"
    if "cm" in kinds:
        ctes.append(f"""s1 AS (
  SELECT mo, u, sm, {agg}
  FROM a, UNNEST(ARRAY_CONCAT(cs, ARRAY(SELECT x FROM UNNEST(rg) x WHERE x NOT IN UNNEST(cs)))) u
  GROUP BY mo, u, sm
)""")
        ctes.append(f"""cm AS (
  SELECT 'cm' AS kind, mo AS p, u AS a, s AS b, '' AS c, SUM(nr) AS n, SUM(st) / SUM(nt) AS m,
         CAST(SUM(nn) AS FLOAT64) AS x
  FROM s1, UNNEST(ARRAY_CONCAT([0], {bits})) s
  GROUP BY mo, u, s
)""")
        sel.append("cm")
    if "dd" in kinds or "hs" in kinds:
        ctes.append(f"""s2 AS (
  SELECT d, r, sm, {agg}
  FROM a, UNNEST(rg) r GROUP BY d, r, sm
)""")
    if "dd" in kinds:
        ctes.append(f"""dd AS (
  SELECT 'dd' AS kind, FORMAT_DATE('%Y-%m-%d', d) AS p, r AS a, s AS b, '' AS c, SUM(nr) AS n,
         SUM(st) / SUM(nt) AS m, CAST(SUM(nn) AS FLOAT64) AS x
  FROM s2, UNNEST(ARRAY_CONCAT([0], {bits})) s
  GROUP BY d, r, s
)""")
        sel.append("dd")
    if "hs" in kinds:
        ctes.append(f"""hs AS (
  SELECT 'hs' AS kind, 'ALL' AS p, r AS a, sm AS b, '' AS c, SUM(nr) AS n, SUM(st) / SUM(nt) AS m,
         CAST(SUM(nn) AS FLOAT64) AS x
  FROM s2 GROUP BY r, sm
  HAVING SUM(nr) >= IF(r = 'WORLD', {int(th['hs_world'])}, {int(th['hs_region'])})
)""")
        sel.append("hs")
    if "pc" in kinds:
        ctes.append("""s3 AS (
  SELECT mo, r, sm, TO_JSON_STRING(ARRAY(SELECT x FROM UNNEST(uu) x ORDER BY x)) AS uj, ANY_VALUE(uu) AS uu,
         COUNT(*) AS nr, SUM(tone) AS st, COUNT(tone) AS nt
  FROM a, UNNEST(rg) r GROUP BY mo, r, sm, uj
)""")
        ctes.append(f"""pc AS (
  SELECT 'pc' AS kind, mo AS p, CAST(b1 + 1 AS STRING) AS a, b2 + 1 AS b, r AS c, SUM(nr) AS n,
         CAST(SUM(IF(EXISTS(SELECT 1 FROM UNNEST(uu) u WHERE (u >> b1) & 1 = 1 AND (u >> b2) & 1 = 1), 0, nr)) AS FLOAT64) AS m,
         SUM(st) / SUM(nt) AS x
  FROM s3, UNNEST(GENERATE_ARRAY(0, {G - 1})) b1, UNNEST(GENERATE_ARRAY(0, {G - 1})) b2
  WHERE b1 < b2 AND (sm >> b1) & 1 = 1 AND (sm >> b2) & 1 = 1
  GROUP BY mo, r, b1, b2
)""")
        sel.append("pc")
    if "tn" in kinds:
        ctes.append("""tn AS (
  SELECT 'tn' AS kind, 'ALL' AS p, CAST(kk AS STRING) AS a, 0 AS b, 'WORLD' AS c, COUNT(*) AS n, AVG(tone) AS m,
         CAST(COUNTIF(tone < 0) AS FLOAT64) AS x
  FROM a, UNNEST(k) kk GROUP BY kk
)""")
        sel.append("tn")
    if "te" in kinds:
        fm = lens.mask_of(focus_groups)
        cross = " CROSS JOIN z" if lens.numeric else ""
        ctes.append(f"""te AS (
  SELECT 'te' AS kind, 'ALL' AS p, CAST(k1 AS STRING) AS a, {'k2' if lens.numeric else '0'} AS b,
         {"'WORLD'" if lens.numeric else 'k2'} AS c, COUNT(*) AS n, AVG(tone) AS m, CAST(COUNTIF(tone < 0) AS FLOAT64) AS x
  FROM (SELECT tone, ARRAY(SELECT x FROM UNNEST(k) x WHERE {_mask_expr(lens, 'x')} & {fm} != 0) AS kn FROM a{cross}),
       UNNEST(kn) k1, UNNEST(kn) k2
  WHERE k1 < k2 GROUP BY k1, k2 HAVING COUNT(*) >= {int(th['te'])}
)""")
        sel.append("te")
    if "ce" in kinds:
        cmask = lens.mask_of(country_groups)
        ctes.append(f"""s4 AS (
  SELECT c1, c2, sm & {cmask} AS sx, {agg}
  FROM a, UNNEST(cs) c1, UNNEST(cs) c2 WHERE c1 < c2 GROUP BY c1, c2, sx
)""")
        ctes.append(f"""ce AS (
  SELECT 'ce' AS kind, 'ALL' AS p, c1 AS a, s AS b, c2 AS c, SUM(nr) AS n, SUM(st) / SUM(nt) AS m,
         CAST(SUM(nn) AS FLOAT64) AS x
  FROM s4, UNNEST(ARRAY_CONCAT([0], ARRAY(SELECT b + 1 FROM UNNEST(GENERATE_ARRAY(0, {G - 1})) b WHERE (sx >> b) & 1 = 1))) s
  GROUP BY c1, c2, s
  HAVING SUM(nr) >= IF(s = 0, {int(th['ce_all'])}, {int(th['ce_group'])})
)""")
        sel.append("ce")
    body = "\nUNION ALL ".join(f"SELECT * FROM {s}" for s in sel)
    # name the columns once via the first block
    return ("WITH " + ",\n".join(ctes) + "\nSELECT kind, p, a, b, c, n, m, x FROM (\n" + body
            + "\n) ORDER BY kind, p, a, b, c")
