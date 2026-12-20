> Local (pandas) backend with exactly the semantics of the BigQuery lens pipeline. Use it for raw GKG files downloaded from data.gdeltproject.org, for the bundled article sample, for teaching, and as the reference implementation…

Source: https://complexsystemsintelligence.github.io/gkgnet/api/local.html

# pandas twin

Local (pandas) backend with exactly the semantics of the BigQuery lens pipeline.

Use it for raw GKG files downloaded from data.gdeltproject.org, for the bundled article sample, for teaching, and as the reference implementation against which the SQL builders are tested.

The input is an *article frame* with one row per article and the columns

`d` (date), `tone` (float), `k` (list of lens codes), `cs` (list of FIPS country codes).

[`annotate()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.local.annotate.html#gkgnet.local.annotate) adds `sm` and `uu` (see [`gkgnet.lens`](https://complexsystemsintelligence.github.io/gkgnet/api/lens.html#module-gkgnet.lens)). [`aggregate()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.local.aggregate.html#gkgnet.local.aggregate) returns the long-format table `kind,p,a,b,c,n,m,x` produced by [`gkgnet.sql.lens_aggregate_sql()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.lens_aggregate_sql.html#gkgnet.sql.lens_aggregate_sql).

The definitions of the BigQuery pipeline in pandas, for raw GKG files and samples.

## Functions

| [`articles_from_gkg`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.local.articles_from_gkg.html#gkgnet.local.articles_from_gkg)(raw, lens, *[, loc_types]) | Article frame from raw GKG 2.1 records (columns DATE, Themes or V2Themes, Locations, V2Tone). |
|---|---|
| [`annotate`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.local.annotate.html#gkgnet.local.annotate)(frame, lens, *[, drop_empty]) | Add `k` (lens codes only), `sm` and `uu`; optionally drop articles outside the lens. |
| [`aggregate`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.local.aggregate.html#gkgnet.local.aggregate)(frame, lens, *[, regions, ...]) | All long-format aggregates (see [`gkgnet.sql.KINDS`](https://complexsystemsintelligence.github.io/gkgnet/api/sql.html#gkgnet.sql.KINDS)) from an annotated article frame. |

## Constants

gkgnet.local.LONG_COLUMNS

Built-in mutable sequence.

If no argument is given, the constructor creates a new empty list. The argument must be an iterable if specified.
