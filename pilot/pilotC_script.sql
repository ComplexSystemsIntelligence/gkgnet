CREATE SCHEMA IF NOT EXISTS `galvanized-yeti-143006.gdelt_pilot` OPTIONS(location='US', default_table_expiration_days=60);
-- first attempt used PARTITION BY d -> 0 rows (sandbox 60-day partition expiry); executed version:
CREATE OR REPLACE TABLE `galvanized-yeti-143006.gdelt_pilot.gkg_slim_2019s12_cl`
CLUSTER BY d AS
SELECT
  DATE(_PARTITIONTIME) AS d,
  GKGRECORDID AS id,
  SourceCommonName AS src,
  SAFE_CAST(SPLIT(V2Tone, ',')[SAFE_OFFSET(0)] AS FLOAT64) AS tone,
  ARRAY(SELECT DISTINCT SAFE_CAST(REGEXP_EXTRACT(t, r'^WB_(\d+)_') AS INT64)
        FROM UNNEST(SPLIT(Themes,';')) t WHERE STARTS_WITH(t,'WB_')) AS wb,
  ARRAY(SELECT DISTINCT AS STRUCT SAFE_CAST(SPLIT(l,'#')[SAFE_OFFSET(0)] AS INT64) AS t,
                         SPLIT(l,'#')[SAFE_OFFSET(2)] AS cc
        FROM UNNEST(SPLIT(Locations,';')) l
        WHERE l != '' AND SPLIT(l,'#')[SAFE_OFFSET(2)] != '') AS loc
FROM `gdelt-bq.gdeltv2.gkg_partitioned`
WHERE _PARTITIONTIME IN (TIMESTAMP('2019-01-15'),TIMESTAMP('2019-02-15'),TIMESTAMP('2019-03-15'),TIMESTAMP('2019-04-15'),TIMESTAMP('2019-05-15'),TIMESTAMP('2019-06-15'),TIMESTAMP('2019-07-15'),TIMESTAMP('2019-08-15'),TIMESTAMP('2019-09-15'),TIMESTAMP('2019-10-15'),TIMESTAMP('2019-11-15'),TIMESTAMP('2019-12-15'))
  AND Themes LIKE '%WB\\_%';