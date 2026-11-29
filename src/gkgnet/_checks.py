"""Input validation helpers. Every value that is interpolated into SQL passes through here."""
from __future__ import annotations

import datetime as _dt
import re
from collections.abc import Iterable, Sequence

_TABLE_RE = re.compile(r"^[A-Za-z0-9_\-]+\.[A-Za-z0-9_]+\.[A-Za-z0-9_]+$")
_PREFIX_RE = re.compile(r"^[A-Z0-9_]{2,40}$")


def as_date(value) -> _dt.date:
    if isinstance(value, _dt.datetime):
        return value.date()
    if isinstance(value, _dt.date):
        return value
    if isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return _dt.date.fromisoformat(value)
    raise ValueError(f"invalid date: {value!r} (use YYYY-MM-DD or datetime.date)")


def table_id(value: str) -> str:
    if not isinstance(value, str) or not _TABLE_RE.fullmatch(value):
        raise ValueError(f"invalid fully qualified table id: {value!r} (project.dataset.table)")
    return value


def int_list(values: Iterable[int], name: str = "values") -> list[int]:
    out = []
    for v in values:
        if isinstance(v, bool) or not isinstance(v, (int,)) and not (isinstance(v, str) and v.isdigit()):
            raise ValueError(f"{name}: non-integer element {v!r}")
        out.append(int(v))
    if not out:
        raise ValueError(f"{name}: empty list")
    return sorted(set(out))


def prefix(value: str) -> str:
    if not isinstance(value, str) or not _PREFIX_RE.fullmatch(value):
        raise ValueError(f"invalid theme prefix: {value!r}")
    return value


def number(value, name: str = "value") -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name}: not a number: {value!r}")
    return float(value)


def sql_in(values: Sequence[int]) -> str:
    return ",".join(str(int(v)) for v in values)
