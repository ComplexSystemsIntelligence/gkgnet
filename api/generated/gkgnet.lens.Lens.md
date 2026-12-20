> A theme -> group mapping. Short identifier used in table names and file names. DataFrame with columns code and group.

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.lens.Lens.html

# gkgnet.lens.Lens

classgkgnet.lens.Lens(*name*, *mapping*, *labels*, *prefix='WB_'*, *numeric=True*, *code_labels=<factory>*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/lens.html#Lens)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A theme -> group mapping.

Parameters:

**name:**

Short identifier used in table names and file names.

**mapping:**

DataFrame with columns `code` and `group`. For `numeric=True` the codes are the integer ids of themes that look like `<prefix><id>_<NAME>` (World Bank topics: `WB_139_SANITATION`); otherwise they are complete theme labels (`ENV_SOLAR`). One code may belong to several groups.

**labels:**

Group id -> label.

**prefix:**

Theme prefix (`"WB_"` for World Bank topics).

article(*codes*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/lens.html#Lens.article)

Return `(k,sm,uu)` for one article given the theme codes it mentions.

`k` keeps the lens codes only (sorted, distinct). `uu` lists the disjoint masks of groups that are explained by exactly one code, restricted to masks with two or more groups.

staticbits(*mask*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/lens.html#Lens.bits)

Group ids encoded in a mask (1-based).

propertycodes

Sorted list of the codes (topic ids or theme labels) of the lens.

group_codes(*groups=None*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/lens.html#Lens.group_codes)

Codes that belong to any of `groups` (all codes if None).

propertygroups

Sorted list of the groups of the lens.

label(*g*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/lens.html#Lens.label)

Label of group `g` (the SDG name for the SDG lens).

lookup_array()[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/lens.html#Lens.lookup_array)

Dense list `L` with `L[code]=mask` (numeric lenses; used by the SQL builders).

staticmask_of(*groups*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/lens.html#Lens.mask_of)

Bitmask of a set of groups (bit `g-1` for group `g`).

propertymasks

code -> group bitmask.

propertyn_groups

Number of groups (at most 62).

staticpair_supported(*g1*, *g2*, *uu*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/lens.html#Lens.pair_supported)

False when groups `g1` and `g2` co-occur only through one shared code.
