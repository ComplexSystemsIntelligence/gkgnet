WITH a AS (
  SELECT d, FORMAT_DATE('%Y-%m', d) AS mo, tone, k, cs, sm, uu,
    ARRAY_CONCAT(['WORLD'],
      IF(EXISTS(SELECT 1 FROM UNNEST(cs) c WHERE c IN ('HU')), ['HU'], []),
      IF(EXISTS(SELECT 1 FROM UNNEST(cs) c WHERE c IN ('HU','PL','EZ','LO')), ['V4'], []),
      IF(EXISTS(SELECT 1 FROM UNNEST(cs) c WHERE c IN ('AU','BE','BU','HR','CY','EZ','DA','EN','FI','FR','GM','GR','HU','EI','IT','LG','LH','LU','MT','NL','PL','PO','RO','LO','SI','SP','SW')), ['EU27'], [])) AS rg
  FROM `galvanized-yeti-143006.gdelt_pilot.sdg_articles_2511_2611`
),
s1 AS (
  SELECT mo, u, sm, COUNT(*) AS nr, SUM(tone) AS st, COUNT(tone) AS nt, COUNTIF(tone < 0) AS nn
  FROM a, UNNEST(ARRAY_CONCAT(cs, ARRAY(SELECT x FROM UNNEST(rg) x WHERE x NOT IN UNNEST(cs)))) u
  GROUP BY mo, u, sm
),
cm AS (
  SELECT 'cm' AS kind, mo AS p, u AS a, s AS b, '' AS c, SUM(nr) AS n, SUM(st) / SUM(nt) AS m,
         CAST(SUM(nn) AS FLOAT64) AS x
  FROM s1, UNNEST(ARRAY_CONCAT([0], ARRAY(SELECT b + 1 FROM UNNEST(GENERATE_ARRAY(0, 16)) b WHERE (sm >> b) & 1 = 1))) s
  GROUP BY mo, u, s
),
s2 AS (
  SELECT d, r, sm, COUNT(*) AS nr, SUM(tone) AS st, COUNT(tone) AS nt, COUNTIF(tone < 0) AS nn
  FROM a, UNNEST(rg) r GROUP BY d, r, sm
),
dd AS (
  SELECT 'dd' AS kind, FORMAT_DATE('%Y-%m-%d', d) AS p, r AS a, s AS b, '' AS c, SUM(nr) AS n,
         SUM(st) / SUM(nt) AS m, CAST(SUM(nn) AS FLOAT64) AS x
  FROM s2, UNNEST(ARRAY_CONCAT([0], ARRAY(SELECT b + 1 FROM UNNEST(GENERATE_ARRAY(0, 16)) b WHERE (sm >> b) & 1 = 1))) s
  GROUP BY d, r, s
),
hs AS (
  SELECT 'hs' AS kind, 'ALL' AS p, r AS a, sm AS b, '' AS c, SUM(nr) AS n, SUM(st) / SUM(nt) AS m,
         CAST(SUM(nn) AS FLOAT64) AS x
  FROM s2 GROUP BY r, sm
  HAVING SUM(nr) >= IF(r = 'WORLD', 1000, 100)
)
SELECT kind, p, a, b, c, n, m, x FROM (
SELECT * FROM cm
UNION ALL SELECT * FROM dd
UNION ALL SELECT * FROM hs
) ORDER BY kind, p, a, b, c
