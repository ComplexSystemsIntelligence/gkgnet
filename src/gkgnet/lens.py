"""Lenses: mappings from GKG themes to a small set of analytical groups.

A *lens* turns the thousands of GKG theme labels into at most 62 groups (for example the 17
Sustainable Development Goals) through an expert mapping. Every article is then described by

* ``k``  - the lens codes it mentions (e.g. World Bank topic ids),
* ``sm`` - a bitmask of the groups it touches (bit ``g-1`` for group ``g``),
* ``uu`` - the *mapping-induced* group sets: groups that are explained by one single code only,
  and share that code. Two such groups co-occur in the article only because the mapping assigns
  one topic to both, so their co-occurrence says nothing about news content.

The bitmask representation keeps the BigQuery extraction compact (one INT64 per article) and makes
every later statistic a cheap bit operation. The same logic is implemented in pure Python here and
in SQL in :mod:`gkgnet.sql`; the test-suite checks that both give identical results.

The SDG lens uses the expert World Bank -> SDG mapping of Honti, Czvetkó, Sebestyén and Abonyi
(2021), *Data in Brief* 36:106978 (Mendeley Data doi:10.17632/xjzztkh7gt.1, CC BY 4.0), which is
bundled with the package.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from functools import cached_property
from importlib import resources

import pandas as pd

from . import _checks as C

__all__ = ["Lens", "sdg_lens", "custom_lens", "wb_sdg_mapping", "SDG_NAMES", "SDG_COLORS", "SDG_LINE_COLORS",
           "MAX_GROUPS"]

#: Short English names of the 17 SDGs (United Nations).
SDG_NAMES = {
    1: "No poverty", 2: "Zero hunger", 3: "Good health and well-being", 4: "Quality education",
    5: "Gender equality", 6: "Clean water and sanitation", 7: "Affordable and clean energy",
    8: "Decent work and economic growth", 9: "Industry, innovation and infrastructure",
    10: "Reduced inequalities", 11: "Sustainable cities and communities",
    12: "Responsible consumption and production", 13: "Climate action", 14: "Life below water",
    15: "Life on land", 16: "Peace, justice and strong institutions", 17: "Partnerships for the goals",
}

#: Official SDG colours (UN communications guidelines), used by the plotting helpers.
SDG_COLORS = {
    1: "#E5243B", 2: "#DDA63A", 3: "#4C9F38", 4: "#C5192D", 5: "#FF3A21", 6: "#26BDE2",
    7: "#FCC30B", 8: "#A21942", 9: "#FD6925", 10: "#DD1367", 11: "#FD9D24", 12: "#BF8B2E",
    13: "#3F7E44", 14: "#0A97D9", 15: "#56C02B", 16: "#00689D", 17: "#19486A",
}

#: Darker variants of four SDG colours for thin marks (lines) on white; validated for lightness,
#: colour-vision-deficiency separation and normal-vision distance as a set (2, 6, 7, 13).
SDG_LINE_COLORS = {**SDG_COLORS, 2: "#9C6B1F", 6: "#1B8FB5", 7: "#E0A800", 13: "#3F7E44"}

MAX_GROUPS = 62


@dataclass(frozen=True)
class Lens:
    """A theme -> group mapping.

    Parameters
    ----------
    name:
        Short identifier used in table names and file names.
    mapping:
        DataFrame with columns ``code`` and ``group``. For ``numeric=True`` the codes are the
        integer ids of themes that look like ``<prefix><id>_<NAME>`` (World Bank topics:
        ``WB_139_SANITATION``); otherwise they are complete theme labels (``ENV_SOLAR``).
        One code may belong to several groups.
    labels:
        Group id -> label.
    prefix:
        Theme prefix (``"WB_"`` for World Bank topics).
    """

    name: str
    mapping: pd.DataFrame
    labels: Mapping[int, str]
    prefix: str = "WB_"
    numeric: bool = True
    code_labels: Mapping = field(default_factory=dict)

    def __post_init__(self):
        if not {"code", "group"} <= set(self.mapping.columns):
            raise ValueError("mapping needs columns 'code' and 'group'")
        g = self.mapping["group"].astype(int)
        if g.min() < 1 or g.max() > MAX_GROUPS:
            raise ValueError(f"group ids must be in 1..{MAX_GROUPS}")
        C.prefix(self.prefix)
        if not self.numeric:
            for c in self.mapping["code"]:
                C.prefix(str(c))  # full theme labels follow the same character rules

    # ------------------------------------------------------------------ structure
    @cached_property
    def groups(self) -> list[int]:
        """Sorted list of the groups of the lens."""
        return sorted(int(x) for x in set(self.mapping["group"]))

    @property
    def n_groups(self) -> int:
        """Number of groups (at most 62)."""
        return max(self.groups)

    @cached_property
    def codes(self) -> list:
        """Sorted list of the codes (topic ids or theme labels) of the lens."""
        vals = set(self.mapping["code"])
        return sorted(int(v) for v in vals) if self.numeric else sorted(str(v) for v in vals)

    @cached_property
    def masks(self) -> dict:
        """code -> group bitmask."""
        out: dict = {}
        for c, g in zip(self.mapping["code"], self.mapping["group"].astype(int)):
            c = int(c) if self.numeric else str(c)
            out[c] = out.get(c, 0) | (1 << (g - 1))
        return out

    def lookup_array(self) -> list[int]:
        """Dense list ``L`` with ``L[code] = mask`` (numeric lenses; used by the SQL builders)."""
        if not self.numeric:
            raise TypeError("lookup_array is defined for numeric lenses only")
        m = self.masks
        return [m.get(i, 0) for i in range(max(m) + 1)]

    def group_codes(self, groups: Iterable[int] | None = None) -> list:
        """Codes that belong to any of ``groups`` (all codes if None)."""
        if groups is None:
            return list(self.codes)
        want = 0
        for g in groups:
            want |= 1 << (int(g) - 1)
        return [c for c in self.codes if self.masks[c] & want]

    @staticmethod
    def mask_of(groups: Iterable[int]) -> int:
        """Bitmask of a set of groups (bit ``g-1`` for group ``g``)."""
        m = 0
        for g in groups:
            m |= 1 << (int(g) - 1)
        return m

    @staticmethod
    def bits(mask: int) -> list[int]:
        """Group ids encoded in a mask (1-based)."""
        out, g = [], 1
        mask = int(mask)
        while mask:
            if mask & 1:
                out.append(g)
            mask >>= 1
            g += 1
        return out

    # ------------------------------------------------------------------ article level
    def article(self, codes: Iterable) -> tuple[list, int, list[int]]:
        """Return ``(k, sm, uu)`` for one article given the theme codes it mentions.

        ``k`` keeps the lens codes only (sorted, distinct). ``uu`` lists the disjoint masks of
        groups that are explained by exactly one code, restricted to masks with two or more groups.
        """
        m = self.masks
        k = sorted({(int(c) if self.numeric else str(c)) for c in codes} & m.keys())
        ms = [m[c] for c in k]
        sm, once, twice = 0, 0, 0
        for x in ms:
            twice |= once & x
            once |= x
        sm = once
        single = sm & ~twice
        uu = sorted({x & single for x in ms if bin(x & single).count("1") >= 2})
        return k, sm, uu

    @staticmethod
    def pair_supported(g1: int, g2: int, uu: Sequence[int]) -> bool:
        """False when groups ``g1`` and ``g2`` co-occur only through one shared code."""
        b = (1 << (g1 - 1)) | (1 << (g2 - 1))
        return not any((u & b) == b for u in uu)

    def label(self, g: int) -> str:
        """Label of group ``g`` (the SDG name for the SDG lens)."""
        return self.labels.get(int(g), str(g))


# ---------------------------------------------------------------------- bundled lenses
def _data_path(name: str):
    return resources.files("gkgnet") / "data" / name


def wb_sdg_mapping() -> pd.DataFrame:
    """The expert World Bank -> SDG mapping (Honti et al. 2021, CC BY 4.0), duplicates removed.

    Columns: ``code`` (WB topic id), ``group`` (SDG 1-17), ``wb_short``, ``wb_name``, ``wb_level``.
    """
    with _data_path("wb_sdg.csv.gz").open("rb") as fh:
        df = pd.read_csv(fh, compression="gzip")
    return df


def sdg_lens() -> Lens:
    """The 17-goal SDG lens over World Bank topics."""
    df = wb_sdg_mapping()
    names = dict(zip(df["code"].astype(int), df["wb_name"].astype(str)))
    return Lens("sdg", df[["code", "group"]], SDG_NAMES, prefix="WB_", numeric=True, code_labels=names)


def custom_lens(name: str, mapping: Mapping, labels: Mapping[int, str] | None = None, *,
                prefix: str = "WB_", numeric: bool = True) -> Lens:
    """Build a lens from ``{group_label: [codes...]}``.

    Example: an energy-transition lens with three groups built from World Bank topics, or a lens
    over GDELT's own ``ENV_`` themes with ``numeric=False``.
    """
    rows, lab = [], {}
    for i, (gl, codes) in enumerate(mapping.items(), start=1):
        lab[i] = str(gl)
        rows += [(c, i) for c in codes]
    if labels:
        lab.update(labels)
    return Lens(name, pd.DataFrame(rows, columns=["code", "group"]), lab, prefix=prefix, numeric=numeric)
