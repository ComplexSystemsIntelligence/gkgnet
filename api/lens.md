> Lenses: mappings from GKG themes to a small set of analytical groups. A lens turns the thousands of GKG theme labels into at most 62 groups (for example the 17 Sustainable Development Goals) through an expert mapping.

Source: https://complexsystemsintelligence.github.io/gkgnet/api/lens.html

# Lenses

Lenses: mappings from GKG themes to a small set of analytical groups.

A *lens* turns the thousands of GKG theme labels into at most 62 groups (for example the 17 Sustainable Development Goals) through an expert mapping. Every article is then described by

- `k` - the lens codes it mentions (e.g. World Bank topic ids),

- `sm` - a bitmask of the groups it touches (bit `g-1` for group `g`),

- `uu` - the *mapping-induced* group sets: groups that are explained by one single code only, and share that code. Two such groups co-occur in the article only because the mapping assigns one topic to both, so their co-occurrence says nothing about news content.

The bitmask representation keeps the BigQuery extraction compact (one INT64 per article) and makes every later statistic a cheap bit operation. The same logic is implemented in pure Python here and in SQL in [`gkgnet.sql`](https://complexsystemsintelligence.github.io/gkgnet/api/sql.html#module-gkgnet.sql); the test-suite checks that both give identical results.

The SDG lens uses the expert World Bank -> SDG mapping of Honti, Czvetkó, Sebestyén and Abonyi (2021), *Data in Brief* 36:106978 (Mendeley Data doi:10.17632/xjzztkh7gt.1, CC BY 4.0), which is bundled with the package.

Theme-to-group mappings, the bundled SDG lens and the bitmask encoding of articles.

## Classes

| [`Lens`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.lens.Lens.html#gkgnet.lens.Lens)(name, mapping, labels[, prefix, ...]) | A theme -> group mapping. |
|---|---|

## Functions

| [`sdg_lens`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.lens.sdg_lens.html#gkgnet.lens.sdg_lens)() | The 17-goal SDG lens over World Bank topics. |
|---|---|
| [`custom_lens`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.lens.custom_lens.html#gkgnet.lens.custom_lens)(name, mapping[, labels, prefix, ...]) | Build a lens from `{group_label:[codes...]}`. |
| [`wb_sdg_mapping`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.lens.wb_sdg_mapping.html#gkgnet.lens.wb_sdg_mapping)() | The expert World Bank -> SDG mapping (Honti et al. 2021, CC BY 4.0), duplicates removed. |

## Constants

gkgnet.lens.SDG_NAMES

Short English names of the 17 SDGs (United Nations).

gkgnet.lens.SDG_COLORS

Official SDG colours (UN communications guidelines), used by the plotting helpers.

gkgnet.lens.SDG_LINE_COLORS

Darker variants of four SDG colours for thin marks (lines) on white; validated for lightness, colour-vision-deficiency separation and normal-vision distance as a set (2, 6, 7, 13).

gkgnet.lens.MAX_GROUPS

int([x]) -> integer int(x, base=10) -> integer

Convert a number or string to an integer, or return 0 if no arguments are given. If x is a number, return x.__int__(). For floating-point numbers, this truncates towards zero.

If x is not a number or if base is given, then x must be a string, bytes, or bytearray instance representing an integer literal in the given base. The literal can be preceded by ‘+’ or ‘-’ and be surrounded by whitespace. The base defaults to 10. Valid bases are 0 and 2-36. Base 0 means to interpret the base from the string as an integer literal. >>> int(‘0b100’, base=0) 4
