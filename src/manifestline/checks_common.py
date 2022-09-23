"""Shared check finding shape and spec tables, one home for check modules.

Simple reconciliation checks are declared as spec rows:

- ``("state", name, entity, states, detail, fields)`` — rows sitting in
  any of ``states``; ``detail`` may reference ``{state}`` and row fields
- ``("stale", name, entity, states, date_field, detail, fields, age_days)``
  — rows in ``states`` whose ``date_field`` is more than ``age_days``
  before today (``0`` means the date has passed)
- ``("missing_ref", name, entity, states, ref_entity, ref_field, detail
  [, ref_state])`` — rows in ``states`` that no ``ref_entity`` row
  (optionally only those in ``ref_state``) points at

Checks with genuine cross-record arithmetic stay as functions.
"""

from __future__ import annotations

from collections.abc import Callable
from datetime import date, timedelta
from typing import Any

from manifestline.engine import Engine
from manifestline.errors import refuse

CheckFunc = Callable[[Engine, str, date], list[dict[str, Any]]]
Spec = tuple[Any, ...]


def finding(check: str, entity: str, record_id: Any, detail: str) -> dict[str, Any]:
    return {"check": check, "entity": entity, "id": record_id, "detail": detail}


def _detail(template: str, row: dict[str, Any], state: str) -> str:
    return template.format(state=state, **{key: row.get(key) for key in row})


def _state_check(spec: Spec) -> CheckFunc:
    _kind, name, entity, states, detail, fields = spec

    def run(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
        return [
            finding(name, entity, row["id"], _detail(detail, row, state))
            for state in states
            for row in engine.project(actor, entity, ("id", *fields), {"state": state})
        ]

    return run


def _stale_check(spec: Spec) -> CheckFunc:
    _kind, name, entity, states, date_field, detail, fields, age_days = spec

    def run(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
        cutoff = today - timedelta(days=int(age_days))
        findings = []
        for state in states:
            columns = tuple(dict.fromkeys(("id", date_field, *fields)))
            for row in engine.project(actor, entity, columns, {"state": state}):
                value = row.get(date_field)
                if value and date.fromisoformat(str(value)) < cutoff:
                    findings.append(finding(name, entity, row["id"], _detail(detail, row, state)))
        return findings

    return run


def _missing_ref_check(spec: Spec) -> CheckFunc:
    _kind, name, entity, states, ref_entity, ref_field, detail = spec[:7]
    ref_state = spec[7] if len(spec) > 7 else None

    def run(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
        referenced = engine.ref_set(actor, ref_entity, ref_field, state=ref_state)
        return [
            finding(name, entity, row["id"], _detail(detail, row, state))
            for state in states
            for row in engine.project(actor, entity, ("id",), {"state": state})
            if row["id"] not in referenced
        ]

    return run


_BUILDERS = {"state": _state_check, "stale": _stale_check, "missing_ref": _missing_ref_check}


def check_registry(specs: tuple[Spec, ...]) -> dict[str, CheckFunc]:
    """Build a name-to-check registry from a spec table."""
    registry: dict[str, CheckFunc] = {}
    for spec in specs:
        builder = _BUILDERS.get(str(spec[0]))
        if builder is None:
            raise refuse("bad_value", f"unknown check spec kind: {spec[0]!r}")
        if spec[1] in registry:
            raise refuse("bad_value", f"duplicate check spec: {spec[1]!r}")
        registry[str(spec[1])] = builder(spec)
    return registry
