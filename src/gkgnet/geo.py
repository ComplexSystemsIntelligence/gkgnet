"""GKG location handling.

GKG 2.1 location blocks have the form ``type#fullname#countrycode#adm1#lat#lon#featureid``
(V1 ``Locations``; V2 adds ADM2 and a character offset). The country code is a FIPS 10-4 code.
Location types (GKG 2.1 codebook):

1 COUNTRY     match at country level (e.g. "Japan")
2 USSTATE     US state
3 USCITY      US city or landmark
4 WORLDCITY   city or landmark outside the US
5 WORLDSTATE  first-order administrative division outside the US

The pilot (2026-11-29) showed that the choice of location types changes country attribution
substantially: the original Mendeley scripts keep type 4 only, which assigns *zero* articles to
the United States, whereas the published ``country_topic.csv`` is reproduced by using all types.
The choice is therefore an explicit, logged parameter here.
"""
from __future__ import annotations

from collections.abc import Iterable

__all__ = ["LOCATION_TYPES", "PRESETS", "DEFAULT_REGIONS", "EU27_FIPS", "V4_FIPS", "resolve", "countries", "fips_name",
           "fips_iso_conflicts"]

LOCATION_TYPES = {1: "COUNTRY", 2: "USSTATE", 3: "USCITY", 4: "WORLDCITY", 5: "WORLDSTATE"}

#: Named presets for country attribution.
PRESETS: dict[str, tuple[int, ...]] = {
    "all": (1, 2, 3, 4, 5),          # reproduces published country_topic.csv (Honti et al. 2021)
    "country": (1,),                 # explicit country-level mentions only
    "city": (3, 4),                  # city level incl. US cities; closest to news_analysis_countries_topics.csv
    "mendeley_scripts": (4,),        # as hard-coded in the published SQL scripts (excludes the US)
    "subnational": (2, 3, 4, 5),
}


def resolve(loc_types: str | Iterable[int] | None) -> tuple[int, ...]:
    """Return a sorted tuple of location type codes from a preset name or an iterable."""
    if loc_types is None:
        return PRESETS["all"]
    if isinstance(loc_types, str):
        try:
            return PRESETS[loc_types]
        except KeyError as exc:
            raise ValueError(f"unknown location preset {loc_types!r}; choose from {sorted(PRESETS)}") from exc
    out = tuple(sorted({int(t) for t in loc_types}))
    bad = [t for t in out if t not in LOCATION_TYPES]
    if bad or not out:
        raise ValueError(f"invalid location types: {bad or 'empty'}")
    return out


def fips_iso_conflicts(mapping) -> dict[str, list[str]]:
    """Return ISO3 codes that several FIPS codes map to (a source of silent double counting).

    ``mapping`` is a DataFrame with columns ``FIPS`` and ``ISO_A3`` or a dict FIPS->ISO3.
    """
    if hasattr(mapping, "to_dict"):
        pairs = list(zip(mapping["FIPS"], mapping["ISO_A3"]))
    else:
        pairs = list(mapping.items())
    inv: dict[str, list[str]] = {}
    for f, i in pairs:
        if i is None or (isinstance(i, float)):
            continue
        inv.setdefault(str(i), []).append(str(f))
    return {k: sorted(v) for k, v in inv.items() if len(v) > 1}


# ---------------------------------------------------------------------------- country groups
#: EU member states (2020-) as FIPS 10-4 codes, the coding used by the GKG.
EU27_FIPS = ("AU", "BE", "BU", "HR", "CY", "EZ", "DA", "EN", "FI", "FR", "GM", "GR", "HU", "EI", "IT",
             "LG", "LH", "LU", "MT", "NL", "PL", "PO", "RO", "LO", "SI", "SP", "SW")
#: Visegrád Group: Hungary, Poland, Czechia, Slovakia.
V4_FIPS = ("HU", "PL", "EZ", "LO")

#: Regions used by the bundled datasets. An article belongs to a region when it mentions at least
#: one member; ``WORLD`` (every article) is always added.
DEFAULT_REGIONS: dict[str, tuple[str, ...]] = {"HU": ("HU",), "V4": V4_FIPS, "EU27": EU27_FIPS}


def countries():
    """Bundled country lookup: FIPS 10-4 code, ISO 3166-1 alpha-3/alpha-2, English name, UN M49 region.

    Built from the open ``datasets/country-codes`` data package (ODC-PDDL) restricted to factual
    code columns; FIPS 10-4 is a public-domain US Government standard.
    """
    from importlib import resources

    import pandas as pd

    with (resources.files("gkgnet") / "data" / "countries.csv").open("rb") as fh:
        return pd.read_csv(fh, keep_default_na=False)


def fips_name(code: str) -> str:
    """English short name of a FIPS country code (the code itself if unknown)."""
    global _NAMES
    try:
        return _NAMES.get(code, code)
    except NameError:
        df = countries()
        _NAMES = dict(zip(df["fips"], df["name"]))
        return _NAMES.get(code, code)
