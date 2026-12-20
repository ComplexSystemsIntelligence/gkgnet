> Pure-pandas reference implementation with the same semantics as gkgnet.sql. Uses: (i) unit tests and SQL-equivalence tests, (ii) small offline analyses of raw GKG 2.1 files…

Source: https://complexsystemsintelligence.github.io/gkgnet/api/reference.html

# 2021 reference

Pure-pandas reference implementation with the same semantics as [`gkgnet.sql`](https://complexsystemsintelligence.github.io/gkgnet/api/sql.html#module-gkgnet.sql).

Uses: (i) unit tests and SQL-equivalence tests, (ii) small offline analyses of raw GKG 2.1 files (`http://data.gdeltproject.org/gdeltv2/YYYYMMDDHHMMSS.gkg.csv.zip`), (iii) cross-backend validation: the same 15-minute slice analysed from the raw file and from BigQuery must agree.

pandas versions of the analyses of the 2021 package, for reproduction.

## Functions

| [`read_gkg_csv`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.reference.read_gkg_csv.html#gkgnet.reference.read_gkg_csv)(path[, usecols]) | Read a raw GKG 2.1 file (tab separated, no header; .zip accepted). |
|---|---|
| [`parse_wb`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.reference.parse_wb.html#gkgnet.reference.parse_wb)(themes) | World Bank topic ids of a GKG `Themes` field. |
| [`parse_loc`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.reference.parse_loc.html#gkgnet.reference.parse_loc)(locations) | `(type,country)` pairs of a GKG `Locations` field. |
| [`parse_tone`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.reference.parse_tone.html#gkgnet.reference.parse_tone)(v2tone) | Average tone (first value) of a GKG `V2Tone` field. |
| [`slim_from_raw`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.reference.slim_from_raw.html#gkgnet.reference.slim_from_raw)(raw, *[, require_wb]) | Raw GKG rows -> slim records (id, d, src, tone, wb, loc), identical to `sql.slim_select`. |
| [`country_topic`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.reference.country_topic.html#gkgnet.reference.country_topic)(slim, topics[, loc_types, ...]) | Country x topic table of the 2021 package (counts, mean tone, positive and negative counts). |
| [`country_network`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.reference.country_network.html#gkgnet.reference.country_network)(slim, topics[, loc_types, ...]) | Country co-mention edges of the 2021 package (weight, mean tone, positive and negative weights). |
| [`topic_network`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.reference.topic_network.html#gkgnet.reference.topic_network)(slim, topics[, loc_types]) | Topic co-occurrence edges of the 2021 package with topic totals and the number of documents. |
