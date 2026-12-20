> Long-format aggregates kind, p, a, b, c, n, m, x from a compact lens table. Two-stage design: articles are first grouped by their group bitmask (and period / unit), the bits are expanded only afterwards, so the cost is…

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.lens_aggregate_sql.html

# gkgnet.sql.lens_aggregate_sql

gkgnet.sql.lens_aggregate_sql(*table*, *lens*, *kinds=('cm','dd','hs')*, ***, *regions=None*, *focus_groups=(2,3,6,7,10,13)*, *country_groups=(2,6,7,13)*, *thresholds=None*, *start=None*, *end=None*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/sql.html#lens_aggregate_sql)

Long-format aggregates `kind,p,a,b,c,n,m,x` from a compact lens table.

Two-stage design: articles are first grouped by their group bitmask (and period / unit), the bits are expanded only afterwards, so the cost is independent of the number of groups. The pandas twin is [`gkgnet.local.aggregate()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.local.aggregate.html#gkgnet.local.aggregate).

## Examples using `gkgnet.sql.lens_aggregate_sql`

!

[SQL builders: one scan, compact tables, long aggregates](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/02_bigquery/plot_02_sql_builders.html)

SQL builders: one scan, compact tables, long aggregates
