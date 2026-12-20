> GKG 2.1 location blocks have the form type#fullname#countrycode#adm1#lat#lon#featureid (V1 Locations; V2 adds ADM2 and a character offset). The country code is a FIPS 10-4 code. Location types (GKG 2.1 codebook):

Source: https://complexsystemsintelligence.github.io/gkgnet/api/geo.html

# Geography

GKG location handling.

GKG 2.1 location blocks have the form `type#fullname#countrycode#adm1#lat#lon#featureid` (V1 `Locations`; V2 adds ADM2 and a character offset). The country code is a FIPS 10-4 code. Location types (GKG 2.1 codebook):

1 COUNTRY match at country level (e.g. “Japan”) 2 USSTATE US state 3 USCITY US city or landmark 4 WORLDCITY city or landmark outside the US 5 WORLDSTATE first-order administrative division outside the US

The pilot (2026-11-29) showed that the choice of location types changes country attribution substantially: the original Mendeley scripts keep type 4 only, which assigns *zero* articles to the United States, whereas the published `country_topic.csv` is reproduced by using all types. The choice is therefore an explicit, logged parameter here.

GKG location types and presets, FIPS country lookup, regions.

## Functions

| [`resolve`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.geo.resolve.html#gkgnet.geo.resolve)(loc_types) | Return a sorted tuple of location type codes from a preset name or an iterable. |
|---|---|
| [`countries`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.geo.countries.html#gkgnet.geo.countries)() | Bundled country lookup: FIPS 10-4 code, ISO 3166-1 alpha-3/alpha-2, English name, UN M49 region. |
| [`fips_name`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.geo.fips_name.html#gkgnet.geo.fips_name)(code) | English short name of a FIPS country code (the code itself if unknown). |
| [`fips_iso_conflicts`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.geo.fips_iso_conflicts.html#gkgnet.geo.fips_iso_conflicts)(mapping) | Return ISO3 codes that several FIPS codes map to (a source of silent double counting). |

## Constants

gkgnet.geo.LOCATION_TYPES

gkgnet.geo.PRESETS

Named presets for country attribution.

gkgnet.geo.DEFAULT_REGIONS

Regions used by the bundled datasets. An article belongs to a region when it mentions at least one member; `WORLD` (every article) is always added.

gkgnet.geo.EU27_FIPS

EU member states (2020-) as FIPS 10-4 codes, the coding used by the GKG.

gkgnet.geo.V4_FIPS

Visegrád Group: Hungary, Poland, Czechia, Slovakia.
