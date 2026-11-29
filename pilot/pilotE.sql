-- Pilot E: SDG6 country and topic co-occurrence networks + tone threshold diagnostics (from slim table)
WITH a AS (
  SELECT id, tone,
    ARRAY(SELECT w FROM UNNEST(wb) w WHERE w IN (3026,142,156,159,1798,1998,1215,139,143,144,1790,1995,1729,149,2199,2000,2003,1718,151,989,990,152,1829,590,1831,849,526,3199,527,1988,2005,2006,2007,2008,2009,2421,2860,2968,2971,2972,2978,2981,2982,2984,2985,2992,3014,3390,423,424,425,991,158,150,1462,1002,1000,1021,1063,1064,1199,1220,137,138,140,141,155,157,1731,1732,1778,1805,1874,427,2001,2002,2004)) AS t6,
    ARRAY(SELECT DISTINCT x.cc FROM UNNEST(loc) x) AS cs
  FROM `galvanized-yeti-143006.gdelt_pilot.gkg_slim_2019s12_cl`
),
s AS (SELECT * FROM a WHERE ARRAY_LENGTH(t6) > 0),
cn AS (
  SELECT c1, c2, COUNT(*) AS w, AVG(tone) AS tone, COUNTIF(tone > 10) AS pos10, COUNTIF(tone < -10) AS neg10,
         COUNTIF(tone > 2) AS pos2, COUNTIF(tone < -2) AS neg2
  FROM s, UNNEST(cs) c1, UNNEST(cs) c2 WHERE c1 < c2 GROUP BY c1, c2
),
tn AS (
  SELECT t1, t2, COUNT(*) AS w, AVG(tone) AS tone
  FROM s, UNNEST(t6) t1, UNNEST(t6) t2 WHERE t1 < t2 GROUP BY t1, t2
)
SELECT
  (SELECT COUNT(*) FROM s) AS n_sdg6_articles,
  (SELECT COUNTIF(tone > 10) FROM s) AS n_tone_gt10, (SELECT COUNTIF(tone < -10) FROM s) AS n_tone_lt_m10,
  (SELECT COUNTIF(tone > 5) FROM s) AS n_tone_gt5, (SELECT COUNTIF(tone < -5) FROM s) AS n_tone_lt_m5,
  (SELECT APPROX_QUANTILES(tone, 20) FROM s) AS tone_q05,
  (SELECT COUNT(*) FROM cn) AS cn_edges, (SELECT SUM(w) FROM cn) AS cn_weight, (SELECT SUM(pos10) FROM cn) AS cn_pos10, (SELECT SUM(neg10) FROM cn) AS cn_neg10,
  (SELECT STRING_AGG(FORMAT('%s-%s:%d:%.2f', c1, c2, w, tone), ' ' ORDER BY w DESC LIMIT 12) FROM cn) AS cn_top,
  (SELECT COUNT(*) FROM tn) AS tn_edges, (SELECT SUM(w) FROM tn) AS tn_weight,
  (SELECT STRING_AGG(FORMAT('%d-%d:%d:%.2f', t1, t2, w, tone), ' ' ORDER BY w DESC LIMIT 12) FROM tn) AS tn_top
