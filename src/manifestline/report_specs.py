"""Report spec tables: declarative books over catalogue entities.

Each report is a name plus entries of one of four shapes:

- ``(key, "count", entity, field)`` — row counts grouped by ``field``
- ``(key, "totals", entity, group_field, money_field, exclude_states)``
- ``(key, "field_totals", entity, (field, ...), include_states)``
- ``(key, "money", entity, money_field[, known_key])`` — emits ``key``
  as the total cents and ``known_key`` (default ``key_known``) as the
  count of rows carrying a value

All aggregation happens in SQL through the engine primitives; the spec
table is the single home for what each named book contains.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from manifestline.engine import Engine
from manifestline.errors import refuse

ReportFunc = Callable[[Engine, str], dict[str, Any]]
Entry = tuple[Any, ...]
Spec = tuple[str, tuple[Entry, ...]]


def _entry_value(engine: Engine, actor: str, entry: Entry) -> dict[str, Any]:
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


def spec_report(spec: Spec) -> ReportFunc:
    """Build one report function from its spec-table row."""
    _name, entries = spec

    def run(engine: Engine, actor: str) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for entry in entries:
            result.update(_entry_value(engine, actor, entry))
        return result

    return run


def spec_registry(specs: tuple[Spec, ...]) -> dict[str, ReportFunc]:
    """Build a name-to-report registry from a spec table."""
    registry: dict[str, ReportFunc] = {}
    for spec in specs:
        if spec[0] in registry:
            raise refuse("bad_value", f"duplicate report spec: {spec[0]!r}")
        registry[spec[0]] = spec_report(spec)
    return registry
