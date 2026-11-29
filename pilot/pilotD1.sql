-- Pilot D1: metadata + equivalence with Pilot B + location-type variants (from slim table)
WITH f AS (
  SELECT d, id, tone, wb, loc,
    EXISTS(SELECT 1 FROM UNNEST(wb) w WHERE w IN (3026,142,156,159,1798,1998,1215,139,143,144,1790,1995,1729,149,2199,2000,2003,1718,151,989,990,152,1829,590,1831,849,526,3199,527,1988,2005,2006,2007,2008,2009,2421,2860,2968,2971,2972,2978,2981,2982,2984,2985,2992,3014,3390,423,424,425,991,158,150,1462,1002,1000,1021,1063,1064,1199,1220,137,138,140,141,155,157,1731,1732,1778,1805,1874,427,2001,2002,2004)) AS sdg6
  FROM `galvanized-yeti-143006.gdelt_pilot.gkg_slim_2019s12_cl`
),
v AS (
  SELECT 'all' AS variant, d, id, wb, sdg6, ARRAY(SELECT DISTINCT x.cc FROM UNNEST(loc) x) AS cs FROM f
  UNION ALL SELECT 't1', d, id, wb, sdg6, ARRAY(SELECT DISTINCT x.cc FROM UNNEST(loc) x WHERE x.t = 1) FROM f
  UNION ALL SELECT 't4', d, id, wb, sdg6, ARRAY(SELECT DISTINCT x.cc FROM UNNEST(loc) x WHERE x.t = 4) FROM f
  UNION ALL SELECT 't145', d, id, wb, sdg6, ARRAY(SELECT DISTINCT x.cc FROM UNNEST(loc) x WHERE x.t IN (1,4,5)) FROM f
),
agg AS (
  SELECT variant, cc, COUNT(*) AS tot, COUNTIF(137 IN UNNEST(wb)) AS water, COUNTIF(sdg6) AS s6
  FROM v, UNNEST(cs) cc GROUP BY variant, cc
)
SELECT variant,
  COUNT(*) AS n_countries,
  SUM(tot) AS sum_tot, SUM(water) AS sum_water, SUM(s6) AS sum_s6,
  MAX(IF(cc='US', tot, NULL)) AS us_tot, MAX(IF(cc='HU', tot, NULL)) AS hu_tot,
  MAX(IF(cc='US', s6, NULL)) AS us_s6,
  STRING_AGG(FORMAT('%s:%d:%d', cc, tot, s6), ' ' ORDER BY tot DESC LIMIT 12) AS top12
FROM agg GROUP BY variant ORDER BY variant
