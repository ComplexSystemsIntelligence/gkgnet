# 4 Where the news is about: locations and regions

> Country statistics depend on what counts as a mention of a country. This chapter describes the location types of the Global Knowledge Graph, measures how strongly the choice between them changes the results – for one choice the…

Source: https://complexsystemsintelligence.github.io/gkgnet/book/04-where-the-news-is-about.html

## Chapter 4
Where the news is about: locations and regions

Country statistics depend on what counts as a mention of a country. This chapter describes the location types of the Global Knowledge Graph, measures how strongly the choice between them changes the results – for one choice the United States disappears from the data –, explains the country codes, which differ from the ISO standard in treacherous ways, and defines the regions of the case studies.

### 4.1 Location types

Each location block of the GKG starts with a type code (fig. [4.1]): 1 country, 2 US state, 3 US city or landmark, 4 city or landmark outside the United States, 5 first-order administrative division outside the United States [[13]]. The third field is the FIPS code of the country. An article about a flood in Szeged carries a type-4 block with the country code HU, and perhaps a type-1 block for Hungary.

![Figure 4.1](https://complexsystemsintelligence.github.io/gkgnet/book/main_web7x.svg)

Figure 4.1. A location block of the Locations column (fields separated by #; the coordinates and the feature identifier are illustrative). gkgnet keeps the type and the FIPS country code.

The 2021 scripts kept type 4 only. Because US cities are type 3, this choice assigns almost no article to the United States. Table [4.1] shows the effect on a twelve-day sample of 2019 (the 15th of every month), computed from one compact table with the location-type presets of the package. Using every type finds 254 countries and 961 093 article mentions of the United States; type 4 alone finds 235 countries and 5 mentions of the United States, and the total number of country mentions falls to a third. Our reproduction of the published 2019 country table succeeded only with all five types (section [11.1](https://complexsystemsintelligence.github.io/gkgnet/book/11-validity-reproduction-and-limits.html#reproducing-the-tables)); another published table matches the city types 3 and 4 up to a constant factor. gkgnet therefore treats the selection as an explicit parameter with named presets; the bundled data use all types.

Table 4.1. Country statistics of a twelve-day sample of 2019 (articles with a World Bank topic) under different location-type selections: number of countries, all country mentions, and mentions of the United States and of Hungary.

| Types | preset | countries | mentions | US | HU |
|---|---|---|---|---|---|
| 1–5 | all | 254 | 6 072 153 | 961 093 | 23 830 |
| 1, 4, 5 |  | 254 | 5 640 279 | 529 219 | 23 830 |
| 2–5 | subnational | 235 | 2 827 964 | 701 750 | 8 608 |
| 3, 4 | city | 235 | 2 614 025 | 520 977 | 8 526 |
| 1 | country | 248 | 4 727 323 | 529 218 | 19 776 |
| 4 | mendeley_scripts | 235 | 2 093 053 | 5 | 8 526 |

### 4.2 Country codes

The GKG uses FIPS 10-4 codes, not ISO 3166. The two systems differ in many places, often with codes that exist in both: Germany is GM, Czechia EZ, Slovakia LO, Austria AU, Australia AS, and RS is Russia, not Serbia (RI). A silent join with ISO codes therefore produces plausible but wrong country statistics. gkgnet ships a lookup of FIPS, ISO alpha-2 and alpha-3 codes, English names and UN regions (geo.countries()), built from the open country-codes data package and the NOAA list of FIPS codes; geo.fips_iso_conflicts flags ISO codes to which several FIPS codes map, a source of silent double counting. In the bundled data 0.6 % of country mentions use codes absent from both sources (mainly RB, OS and OC); they are kept under their code.

Never join GKG countries on ISO codes

Convert FIPS codes with geo.countries() before joining news statistics with indicator data, and check the result on a few codes that differ between the systems (AU, AS, GM, RS, EZ, LO). A join that “works” without errors is not evidence of a correct join.

### 4.3 Regions

An article belongs to a region when it mentions at least one member country. The case studies use four regions: the whole world, Hungary, the Visegrád Group (HU, PL, EZ, LO) and the 27 member states of the European Union. Regions are counted per article, not as a sum over countries, so an article mentioning Poland and Slovakia counts once for the V4. Over the twelve complete months the regions held 74.7 million (world), 20.2 million (EU27), 2.11 million (V4) and 0.61 million (Hungary) SDG-coded articles. Further regions are dictionaries of FIPS codes passed to the aggregation (chapter [5](https://complexsystemsintelligence.github.io/gkgnet/book/05-the-pipeline-one-scan-compact.html#the-pipeline-one-scan-compact-tables-verified-aggregates)).

```
print(geo.DEFAULT_REGIONS["V4"], [geo.fips_name(c) for c in ("LO", "EZ", "GM", "AU", "AS", "RS")])
months = sorted(ds.monthly(complete_only=True).month.unique())
units = monthly[monthly.month.isin(months) & (monthly.sdg == 0)].groupby("unit").n.sum()
print((units[["WORLD", "EU27", "V4", "HU"]] / 1e6).round(2).to_dict())     # million articles

```

Mentions are not subjects. An article may mention a country in passing, and large news markets mention themselves more often. Counts are therefore best read as shares and compared within a unit over time, or through relative indices such as the relative attention of chapter [8](https://complexsystemsintelligence.github.io/gkgnet/book/08-countries-and-layers.html#countries-and-layers).

In a nutshell: Geography of the news

A country is mentioned through location blocks of five types; the selection is a parameter with named presets (all, country, city, subnational, mendeley_scripts), and the choice changes country statistics by a factor of three – for type 4 alone the United States all but disappears. Country codes are FIPS 10-4, not ISO 3166; convert them before any join. Regions count an article once if it mentions any member. In gkgnet: geo.resolve, geo.PRESETS, geo.countries, geo.fips_name, geo.DEFAULT_REGIONS.
