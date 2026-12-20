> Topic co-occurrence network with node totals (SOURCE_TOTAL, TARGET_TOTAL, N_DOCS).

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.topic_network_sql.html

# gkgnet.sql.topic_network_sql

gkgnet.sql.topic_network_sql(*table*, *topics*, *loc_types=None*, ***, *layer_by_country=False*, *start=None*, *end=None*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/sql.html#topic_network_sql)

Topic co-occurrence network with node totals (`SOURCE_TOTAL`, `TARGET_TOTAL`, `N_DOCS`).

Node totals make normalisations (Jaccard, association strength, PMI/lift) and the detection of taxonomy-implied edges possible without another query. `loc_types=None` keeps articles without location; otherwise only located articles are used.
