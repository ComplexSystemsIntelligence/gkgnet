> CREATE OR REPLACE TABLE wrapper.

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.materialize_sql.html

# gkgnet.sql.materialize_sql

gkgnet.sql.materialize_sql(*dest*, *select_sql*, ***, *cluster_by=('d',)*, *partition_by_date=False*, *expiration_days=None*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/sql.html#materialize_sql)

`CREATEORREPLACETABLE` wrapper.

Note: in the BigQuery *sandbox* every partition expires 60 days after its partition date, so a historical table partitioned by `d` is emptied immediately (observed in the pilot). Default is therefore clustering, not partitioning.
