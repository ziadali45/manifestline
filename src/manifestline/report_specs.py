"""Report spec tables: declarative books over catalogue entities.

Each report maps a name to entry strings of one of four shapes:

- ``key=count:entity.field`` — row counts grouped by ``field``
- ``key=totals:entity.group:money`` with optional ``:!state,...``
  exclusions — money summed per group
- ``key=field_totals:entity(field,...)`` with optional ``:state,...``
  inclusions — integer fields summed in one pass
- ``key=money:entity.money`` with optional ``:known_key`` — emits
  ``key`` as total cents and the known count beside it

All aggregation happens in SQL through the engine primitives; the spec
table is the single home for what each named book contains. Malformed
entries are refused with a typed error at registry construction.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Mapping
from typing import Any

from manifestline.engine import Engine
from manifestline.errors import refuse

ReportFunc = Callable[[Engine, str], dict[str, Any]]
_NAME = r"[a-z][a-z0-9_]*"
_COUNT = re.compile(rf"^({_NAME})=count:({_NAME})\.({_NAME})$")
_TOTALS = re.compile(rf"^({_NAME})=totals:({_NAME})\.({_NAME}):({_NAME})(?::!([a-z_,]+))?$")
_FIELD_TOTALS = re.compile(
    rf"^({_NAME})=field_totals:({_NAME})\(({_NAME}(?:,{_NAME})*)\)(?::([a-z_,]+))?$"
)
_MONEY = re.compile(rf"^({_NAME})=money:({_NAME})\.({_NAME})(?::({_NAME}))?$")


def _parse(entry: str) -> tuple[Any, ...]:
    match = _COUNT.match(entry)
    if match:
        key, entity, field = match.groups()
        return (key, "count", entity, field)
    match = _TOTALS.match(entry)
    if match:
        key, entity, group, money, excluded = match.groups()
        return (key, "totals", entity, group, money, tuple(excluded.split(",")) if excluded else ())
    match = _FIELD_TOTALS.match(entry)
    if match:
        key, entity, fields, included = match.groups()
        return (
            key,
            "field_totals",
            entity,
            tuple(fields.split(",")),
            tuple(included.split(",")) if included else (),
        )
    match = _MONEY.match(entry)
    if match:
        key, entity, money, known = match.groups()
        return (key, "money", entity, money, known) if known else (key, "money", entity, money)
    raise refuse("bad_value", f"malformed report entry: {entry!r}")


def _entry_value(engine: Engine, actor: str, entry: tuple[Any, ...]) -> dict[str, Any]:
    key, kind = entry[0], entry[1]
    if kind == "count":
        return {key: engine.group_count(actor, entry[2], entry[3])}
    if kind == "totals":
        return {
            key: engine.group_totals(
                actor, entry[2], entry[3], entry[4], exclude_states=tuple(entry[5])
            )
        }
    if kind == "field_totals":
        return {
            key: engine.field_totals(
                actor, entry[2], tuple(entry[3]), include_states=tuple(entry[4])
            )
        }
    if kind == "money":
        total, known = engine.money_totals(actor, entry[2], entry[3])
        return {key: total, entry[4] if len(entry) > 4 else f"{key}_known": known}
    raise refuse("bad_value", f"unknown report entry kind: {kind!r}")


def spec_report(entries: tuple[str | tuple[Any, ...], ...]) -> ReportFunc:
    """Build one report function from its spec-table entries."""
    parsed = tuple(_parse(entry) if isinstance(entry, str) else entry for entry in entries)

    def run(engine: Engine, actor: str) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for entry in parsed:
            result.update(_entry_value(engine, actor, entry))
        return result

    return run


def spec_registry(
    specs: Mapping[str, tuple[str, ...]]
    | tuple[tuple[str, tuple[str | tuple[Any, ...], ...]], ...],
) -> dict[str, ReportFunc]:
    """Build a name-to-report registry from a spec table."""
    items = specs.items() if isinstance(specs, Mapping) else specs
    registry: dict[str, ReportFunc] = {}
    for name, entries in items:
        if name in registry:
            raise refuse("bad_value", f"duplicate report spec: {name!r}")
        registry[name] = spec_report(entries)
    return registry
