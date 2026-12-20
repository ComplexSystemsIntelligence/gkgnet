> World Bank topical taxonomy and the expert WB -> SDG mapping. Source: Honti, Czvetkó, Sebestyén, Abonyi (2021) Data in Brief 36:106978, Mendeley Data doi:10.17632/xjzztkh7gt.1 (CC BY 4.0). Files are fetched once and cached.

Source: https://complexsystemsintelligence.github.io/gkgnet/api/taxonomy.html

# Taxonomy

World Bank topical taxonomy and the expert WB -> SDG mapping.

Source: Honti, Czvetkó, Sebestyén, Abonyi (2021) Data in Brief 36:106978, Mendeley Data doi:10.17632/xjzztkh7gt.1 (CC BY 4.0). Files are fetched once and cached.

The mapping has 1662 (WB, SDG) rows over 1120 distinct WB topics; one WB topic may map to several SDGs and a few rows are duplicated (e.g. WB 2199 twice for SDG 6) - [`load_wb_sdg()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.taxonomy.load_wb_sdg.html#gkgnet.taxonomy.load_wb_sdg) removes them.

The published 2021 package on Mendeley Data: World Bank taxonomy and mapping.

## Functions

| [`load_wb_sdg`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.taxonomy.load_wb_sdg.html#gkgnet.taxonomy.load_wb_sdg)([path, cache_dir]) | WB->SDG mapping with columns WB_NUM, SDG, WB_SHORT, WB_NAME, WB_LVL (duplicates removed). |
|---|---|
| [`fetch_mendeley`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.taxonomy.fetch_mendeley.html#gkgnet.taxonomy.fetch_mendeley)(name[, cache_dir, refresh]) | Download one file of the Mendeley dataset into the cache and return its path. |
| [`read_table`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.taxonomy.read_table.html#gkgnet.taxonomy.read_table)(path_or_buf) | Read a Mendeley CSV/TSV (separator sniffed). |
| [`sdg_topics`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.taxonomy.sdg_topics.html#gkgnet.taxonomy.sdg_topics)(mapping, sdg) | World Bank topic ids mapped to goal `sdg`. |
| [`sdg_groups`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.taxonomy.sdg_groups.html#gkgnet.taxonomy.sdg_groups)(mapping[, sdgs]) | {SDG: [WB codes]} for [`gkgnet.sql.country_group_sql()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.sql.country_group_sql.html#gkgnet.sql.country_group_sql). |
| [`wb_labels`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.taxonomy.wb_labels.html#gkgnet.taxonomy.wb_labels)(mapping) | World Bank topic id -> topic name. |

## Constants

gkgnet.taxonomy.MENDELEY_DATASET

str(object=’’) -> str str(bytes_or_buffer[, encoding[, errors]]) -> str

Create a new string object from the given object. If encoding or errors is specified, then the object must expose a data buffer that will be decoded using the given encoding and error handler. Otherwise, returns the result of object.__str__() (if defined) or repr(object). encoding defaults to sys.getdefaultencoding(). errors defaults to ‘strict’.

gkgnet.taxonomy.MENDELEY_VERSION

int([x]) -> integer int(x, base=10) -> integer

Convert a number or string to an integer, or return 0 if no arguments are given. If x is a number, return x.__int__(). For floating-point numbers, this truncates towards zero.

If x is not a number or if base is given, then x must be a string, bytes, or bytearray instance representing an integer literal in the given base. The literal can be preceded by ‘+’ or ‘-’ and be surrounded by whitespace. The base defaults to 10. Valid bases are 0 and 2-36. Base 0 means to interpret the base from the string as an integer literal. >>> int(‘0b100’, base=0) 4
