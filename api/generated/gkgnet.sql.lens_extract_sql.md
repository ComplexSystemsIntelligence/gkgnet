> One scan of the public GKG -> compact lens table d, tone, k, cs, sm, uu. Only articles that touch the lens are kept. cs holds the distinct FIPS country codes of the selected location types.

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.lens_extract_sql.html

# gkgnet.sql.lens_extract_sql

gkgnet.sql.lens_extract_sql(*lens*, *start=None*, *end=None*, *days=None*, ***, *loc_types='all'*, *table='gdelt-bq.gdeltv2.gkg_partitioned'*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/sql.html#lens_extract_sql)

One scan of the public GKG -> compact lens table `d,tone,k,cs,sm,uu`.

Only articles that touch the lens are kept. `cs` holds the distinct FIPS country codes of the selected location types. Costs (2026, Themes + Locations + V2Tone): ~0.19 GB per day.
