# Where the news is about: locations and regions

> *Country statistics depend on what counts as a mention of a country. This chapter describes the location types of the GKG, shows how strongly the choice changes results, explains the country codes and defines the regions used in the case studies.*

## Location types

Each location block of the GKG starts with a type code: 1 country, 2 US state, 3 US city or landmark, 4 city or landmark outside the US, 5 first-order administrative division outside the US (The GDELT Project 2015). An article about a flood in Szeged would carry a type-4 block with country code HU, and possibly a type-1 block for Hungary.

The 2021 scripts kept type 4 only. Because US cities are type 3, this choice assigns no article to the United States. Our reproduction of the published 2019 country table succeeded only with all five types (Spearman correlation 0.996 over 254 countries); another published table matches the city types 3 and 4 up to a constant factor of 0.83 (Chapter 11). `gkgnet` therefore treats the selection as an explicit parameter with named presets (`all`, `country`, `city`, `subnational`, `mendeley_scripts`); the bundled data use `all`.

## Country codes

The GKG uses FIPS 10-4 codes, not ISO 3166. They differ in many places: Germany is GM, Czechia EZ, Slovakia LO, Austria AU, Australia AS, and RS is Russia, not Serbia (RI). A silent join with ISO codes produces plausible but wrong country statistics. `gkgnet` ships a lookup of FIPS, ISO alpha-2 and alpha-3 codes, English names and UN regions (`geo.countries()`), built from the open `country-codes` data package and the NOAA list of FIPS codes. In the bundled data 0.6% of country mentions use codes absent from both sources (mainly RB, OS and OC); they are kept under their code.

## Regions

An article belongs to a region when it mentions at least one member country. The case studies use four regions: the whole world, Hungary, the Visegrád Group (HU, PL, EZ, LO) and the 27 EU member states. Regions are counted per article, not as a sum over countries, so an article mentioning Poland and Slovakia counts once for the V4. Over the twelve complete months the regions held 74.7 million (world), 20.2 million (EU27), 2.11 million (V4) and 0.61 million (Hungary) SDG-coded articles.

    from gkgnet import geo
    geo.DEFAULT_REGIONS["V4"]       # ('HU', 'PL', 'EZ', 'LO')
    geo.fips_name("LO")             # 'Slovakia'

Mentions are not subjects: an article may mention a country in passing, and large news markets mention themselves more often. Counts are therefore best read as shares and compared within a unit over time, or through relative indices such as the one in Chapter 8.

The GDELT Project. 2015. "The GDELT Global Knowledge Graph (GKG) Data Format Codebook, Version 2.1." <https://www.gdeltproject.org/data.html>.
