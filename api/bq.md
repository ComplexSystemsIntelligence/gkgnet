> Cost-guarded BigQuery session. Every query is (1) dry-run first, (2) refused if the estimate exceeds the session/query cap, (3) executed with maximum_bytes_billed as a hard server-side limit, (4) logged in a CSV ledger (time, SQL…

Source: https://complexsystemsintelligence.github.io/gkgnet/api/bq.html

# BigQuery session

Cost-guarded BigQuery session.

Every query is (1) dry-run first, (2) refused if the estimate exceeds the session/query cap, (3) executed with `maximum_bytes_billed` as a hard server-side limit, (4) logged in a CSV ledger (time, SQL hash, estimated and billed bytes, cache hit) and (5) optionally cached locally as Parquet keyed by the SQL hash, so re-running a notebook costs nothing.

`google-cloud-bigquery` is imported lazily; a `client` object with the same interface can be injected for testing.

Cost-guarded execution: dry runs, byte caps, ledger and local cache.

## Classes

| [`GKGSession`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.bq.GKGSession.html#gkgnet.bq.GKGSession)(project[, location, ...]) | Cost-guarded BigQuery session. |
|---|---|
| [`BudgetExceeded`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.bq.BudgetExceeded.html#gkgnet.bq.BudgetExceeded) | Raised when a dry-run estimate exceeds the configured byte cap. |
