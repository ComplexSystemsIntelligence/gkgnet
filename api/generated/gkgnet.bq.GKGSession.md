> Cost-guarded BigQuery session. Every query is dry-run first; queries above max_gb_per_query or beyond the session budget max_gb_per_session raise BudgetExceeded before any byte is billed, the cap is also passed to BigQuery as…

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.bq.GKGSession.html

# gkgnet.bq.GKGSession

classgkgnet.bq.GKGSession(*project*, *location='US'*, *max_gb_per_query=50.0*, *max_gb_per_session=200.0*, *cache_dir=None*, *ledger_path=None*, *sandbox=False*, *client=None*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/bq.html#GKGSession)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Cost-guarded BigQuery session.

Every query is dry-run first; queries above `max_gb_per_query` or beyond the session budget `max_gb_per_session` raise [`BudgetExceeded`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.bq.BudgetExceeded.html#gkgnet.bq.BudgetExceeded) before any byte is billed, the cap is also passed to BigQuery as `maximum_bytes_billed`, every job can be written to a CSV ledger, and results can be cached as Parquet files.

Parameters:

**project**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Google Cloud project that runs (and is billed for) the queries.

**location**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

BigQuery location of the jobs.

**max_gb_per_query, max_gb_per_session**[`float`](https://docs.python.org/3/builtins/functions.html#float)

Byte caps in GB (10^9 bytes).

**cache_dir, ledger_path**path-like, `optional`

Directory of the Parquet result cache and path of the CSV job ledger (both off if None).

**sandbox**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)

The project is a BigQuery sandbox (no billing; 60-day table expiry).

**client**`google.cloud.bigquery.Client`, `optional`

Pre-built client (tests use a fake one).

dry_run(*sql*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/bq.html#GKGSession.dry_run)

Bytes the query would process (free).

estimate_gb(*sql*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/bq.html#GKGSession.estimate_gb)

Bytes the query would process, in GB (free dry run).

execute(*sql*, ***, *max_gb=None*, *label=''*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/bq.html#GKGSession.execute)

Run DDL (e.g. CTAS). Scripts cannot be dry-run reliably, so pass the SELECT part to [`estimate_gb()`] beforehand; here only the server-side cap applies.

materialize_slim(*dest*, *start=None*, *end=None*, *days=None*, ***, *max_gb=None*, ***slim_kw*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/bq.html#GKGSession.materialize_slim)

Estimate, then create the slim article table. Returns the estimate and the table id.

query(*sql*, ***, *max_gb=None*, *use_cache=True*, *label=''*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/bq.html#GKGSession.query)

Run a query within the byte caps and return a DataFrame (cached by SQL hash).

propertyspent_gb

GB billed (estimated) by this session so far.

staticsql_hash(*sql*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/bq.html#GKGSession.sql_hash)

Stable short hash of a SQL text (cache key and ledger id).

## Examples using `gkgnet.bq.GKGSession`

!

[SQL builders: one scan, compact tables, long aggregates](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/02_bigquery/plot_02_sql_builders.html)

SQL builders: one scan, compact tables, long aggregates
