# Changelog

## 1.0 — 2026-11-29

First public release.

- Lens abstraction (numeric World Bank topics or full GDELT theme labels, up to 62 groups) with
  bitmask article encoding and mapping-aware co-occurrence; bundled SDG lens (Honti et al. 2021).
- One-scan lens extraction and two-stage long-format aggregation in BigQuery
  (`sql.lens_extract_sql`, `lens_materialize_sql`, `lens_aggregate_sql`).
- pandas twin (`local`) verified against BigQuery on a real article sample (40,338 aggregate rows).
- New analysis modules: `interlink`, `timeseries`, `multilayer`, `hypergraph`, `plotting`.
- Bundled data 2025-11-01 .. 2026-11-28 with manifest, executed SQL and checksums.
- Country lookup (FIPS ↔ ISO, UN regions) and default regions (HU, V4, EU27).
- Companion book (PDF, EPUB, web edition), Sphinx documentation and interactive gallery.

## 0.1.0.dev0 — 2026-11-29

Prototype: slim extraction, cost guard, 2019 reproduction of the 2021 data article.
