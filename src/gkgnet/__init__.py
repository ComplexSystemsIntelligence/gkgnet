"""gkgnet: networks of news attention from the GDELT Global Knowledge Graph on Google BigQuery.

Layers
------
lens        theme -> group mappings (the 17-goal SDG lens is bundled); bitmask article encoding
sql         validated SQL builders: one-scan extraction, compact lens tables, long-format aggregates
bq          cost-guarded BigQuery session (dry run, byte caps, ledger, local Parquet cache)
local       pandas twin of the BigQuery pipeline (raw GKG files, teaching, tests)
datasets    bundled sample: SDG news attention 2025-11-01 .. 2026-11-28 (79.9 M articles)
interlink   goal-goal association measures with mapping-aware co-occurrence
timeseries  shares, weekday adjustment, robust anomalies, Granger-type lead-lag tests
multilayer  country profiles, relative attention, layer overlap, multiplex participation
hypergraph  goal combinations as weighted hyperedges, frequent and closed itemsets
network     edge normalisation, taxonomy-implied edges, backbones, GEXF export
geo         GKG location types, FIPS country lookup, regions (EU27, V4)
taxonomy    the published 2021 Mendeley package (World Bank taxonomy and mapping)
costs       empirical cost model from BigQuery dry runs
validate    reproduction checks against published aggregates
plotting    matplotlib helpers with the SDG palette
"""
from . import (sql, lens, local, datasets, interlink, timeseries, multilayer, hypergraph,  # noqa: F401
               network, geo, taxonomy, reference, costs, validate)
from .lens import Lens, sdg_lens, custom_lens  # noqa: F401

__version__ = "1.0"
__all__ = ["Lens", "sdg_lens", "custom_lens", "__version__"]
