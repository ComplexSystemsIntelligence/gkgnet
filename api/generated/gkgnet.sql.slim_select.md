> Article-level slim extraction. Output columns: d (partition date), id, [ src ], [ url ], tone (V2Tone[0]), wb (ARRAY<INT64> distinct World Bank topic ids), [ themes_x ARRAY<STRING> other prefixes], loc (ARRAY<STRUCT<t INT64, cc…

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.slim_select.html

# gkgnet.sql.slim_select

gkgnet.sql.slim_select(*start=None*, *end=None*, *days=None*, ***, *keep_source=True*, *keep_url=False*, *extra_prefixes=()*, *require_wb=True*, *table='gdelt-bq.gdeltv2.gkg_partitioned'*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/sql.html#slim_select)

Article-level slim extraction.

Output columns: `d` (partition date), `id`, [`src`], [`url`], `tone` (V2Tone[0]), `wb` (ARRAY<INT64> distinct World Bank topic ids), [`themes_x` ARRAY<STRING> other prefixes], `loc` (ARRAY<STRUCT<t INT64, cc STRING>> distinct location type + FIPS country).
