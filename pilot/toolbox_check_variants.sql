WITH f AS (SELECT id, wb, loc, EXISTS(SELECT 1 FROM UNNEST(wb) w WHERE w IN (137,138,139,140,141,142,143,144,149,150,151,152,155,156,157,158,159,423,424,425,427,526,527,590,849,989,990,991,1000,1002,1021,1063,1064,1199,1215,1220,1462,1718,1729,1731,1732,1778,1790,1798,1805,1829,1831,1874,1988,1995,1998,2000,2001,2002,2003,2004,2005,2006,2007,2008,2009,2199,2421,2860,2968,2971,2972,2978,2981,2982,2984,2985,2992,3014,3026,3199,3390)) AS sel FROM `galvanized-yeti-143006.gdelt_pilot.gkg_slim_2019s12_cl`),
v AS (
  SELECT 'all' AS variant, id, wb, sel, ARRAY(SELECT DISTINCT x.cc FROM UNNEST(loc) x WHERE x.t IN (1,2,3,4,5)) AS cs FROM f
  UNION ALL SELECT 'country' AS variant, id, wb, sel, ARRAY(SELECT DISTINCT x.cc FROM UNNEST(loc) x WHERE x.t IN (1)) AS cs FROM f
  UNION ALL SELECT 'city' AS variant, id, wb, sel, ARRAY(SELECT DISTINCT x.cc FROM UNNEST(loc) x WHERE x.t IN (3,4)) AS cs FROM f
  UNION ALL SELECT 'mendeley_scripts' AS variant, id, wb, sel, ARRAY(SELECT DISTINCT x.cc FROM UNNEST(loc) x WHERE x.t IN (4)) AS cs FROM f
),
agg AS (SELECT variant, cc, COUNT(*) AS tot, COUNTIF(sel) AS sel FROM v, UNNEST(cs) cc GROUP BY variant, cc)
SELECT variant, COUNT(*) AS n_countries, SUM(tot) AS sum_tot, SUM(sel) AS sum_sel,
  MAX(IF(cc = 'US', tot, NULL)) AS tot_US, MAX(IF(cc = 'US', sel, NULL)) AS sel_US,
  MAX(IF(cc = 'HU', tot, NULL)) AS tot_HU, MAX(IF(cc = 'HU', sel, NULL)) AS sel_HU
FROM agg GROUP BY variant ORDER BY variant