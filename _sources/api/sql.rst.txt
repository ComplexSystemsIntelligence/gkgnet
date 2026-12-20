SQL builders
============

.. currentmodule:: gkgnet.sql

.. automodule:: gkgnet.sql
   :no-members:

Validated BigQuery SQL: one-scan lens extraction into compact tables, two-stage long-format aggregation, and the slim-table builders of the 2021 reproduction.

Functions
---------

.. autosummary::
   :toctree: generated/
   :template: autosummary/function.rst

   lens_extract_sql
   lens_materialize_sql
   lens_aggregate_sql
   partition_filter
   sample_days
   slim_select
   materialize_sql
   country_topic_sql
   country_group_sql
   country_network_sql
   topic_network_sql
   daily_series_sql
   variants_summary_sql

Constants
---------

.. autodata:: GKG_TABLE
   :no-value:

.. autodata:: KINDS
   :no-value:

.. autodata:: DEFAULT_THRESHOLDS
   :no-value:
