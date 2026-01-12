"""Shared check finding shape and spec tables, one home for check modules.

Simple reconciliation checks are declared as spec strings; the detail
template may reference ``{state}`` and row fields, which are projected
automatically:

- ``name=state:entity(state,...):detail`` — rows sitting in any state
- ``name=stale:entity(state,...)@date_field+age_days:detail`` — rows in
  those states whose ``date_field`` is more than ``age_days`` before
  today (``0`` means the date has passed)
- ``name=missing_ref:entity(state,...)>ref_entity.ref_field[@ref_state]:detail``
  — rows in those states that no ``ref_entity`` row (optionally only
  those in ``ref_state``) points at

Checks with genuine cross-record arithmetic stay as functions.
"""

from __future__ import annotations

import re
import string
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


_NAME = r"[a-z][a-z0-9_-]*"
_ENTITY = r"[a-z][a-z0-9_]*"
_STATES = r"\(([a-z_,]+)\)"
_STATE_SPEC = re.compile(rf"^({_NAME})=state:({_ENTITY}){_STATES}:(.+)$")
_STALE_SPEC = re.compile(rf"^({_NAME})=stale:({_ENTITY}){_STATES}@({_ENTITY})\+(\d+):(.+)$")
_MISSING_SPEC = re.compile(
    rf"^({_NAME})=missing_ref:({_ENTITY}){_STATES}>({_ENTITY})\.({_ENTITY})(?:@({_ENTITY}))?:(.+)$"
)


def _fields(detail: str) -> tuple[str, ...]:
    names = [name for _lit, name, _spec, _conv in string.Formatter().parse(detail) if name]
    return tuple(name for name in names if name != "state")


def _parse(entry: str) -> Spec:
    match = _STATE_SPEC.match(entry)
    if match:
        name, entity, states, detail = match.groups()
        return ("state", name, entity, tuple(states.split(",")), detail, _fields(detail))
    match = _STALE_SPEC.match(entry)
    if match:
        name, entity, states, date_field, age, detail = match.groups()
        return (
            "stale",
            name,
            entity,
            tuple(states.split(",")),
            date_field,
            detail,
            _fields(detail),
            int(age),
        )
    match = _MISSING_SPEC.match(entry)
    if match:
        name, entity, states, ref_entity, ref_field, ref_state, detail = match.groups()
        spec: Spec = (
            "missing_ref",
            name,
            entity,
            tuple(states.split(",")),
            ref_entity,
            ref_field,
            detail,
        )
        return (*spec, ref_state) if ref_state else spec
    raise refuse("bad_value", f"malformed check entry: {entry!r}")


_BUILDERS = {"state": _state_check, "stale": _stale_check, "missing_ref": _missing_ref_check}


def check_registry(specs: tuple[str, ...]) -> dict[str, CheckFunc]:
    """Build a name-to-check registry from a spec table."""
    registry: dict[str, CheckFunc] = {}
    for entry in specs:
        spec = _parse(entry)
        builder = _BUILDERS.get(str(spec[0]))
        if builder is None:
            raise refuse("bad_value", f"unknown check spec kind: {spec[0]!r}")
        if spec[1] in registry:
            raise refuse("bad_value", f"duplicate check spec: {spec[1]!r}")
        registry[str(spec[1])] = builder(spec)
    return registry


Detail = Callable[[int, int], str]


def declared(
    engine: Engine, actor: str, entity: str, states: tuple[str, ...], field: str
) -> dict[str, int]:
    """Declared quantity per parent record, projected in SQL."""
    return {
        str(row["id"]): int(row[field] or 0)
        for state in states
        for row in engine.project(actor, entity, ("id", field), {"state": state})
    }


def compare_declared(
    engine: Engine,
    actor: str,
    *,
    name: str,
    entity: str,
    states: tuple[str, ...],
    field: str,
    accounted: dict[str, int],
    exceeds: bool,
    detail: Detail,
) -> list[dict[str, Any]]:
    """Findings where accounted child totals break the declared quantity."""
    findings = []
    for parent_id, declared_value in declared(engine, actor, entity, states, field).items():
        total = accounted.get(parent_id, 0)
        if (total > declared_value) if exceeds else (total < declared_value):
            findings.append(finding(name, entity, parent_id, detail(total, declared_value)))
    return findings


def summed(
    engine: Engine,
    actor: str,
    child: str,
    parent: str,
    sum_field: str,
    states: tuple[str, ...],
) -> dict[str, int]:
    return engine.group_totals(actor, child, parent, sum_field, include_states=states)


def counted(
    engine: Engine, actor: str, child: str, parent: str, states: tuple[str, ...]
) -> dict[str, int]:
    return engine.group_count(actor, child, parent, include_states=states)


def packed_exceeds_check(
    name: str,
    parent: str,
    parent_states: tuple[str, ...],
    field: str,
    child: str,
    child_states: tuple[str, ...],
    detail: str,
) -> CheckFunc:
    """Check: packed child count must not exceed the declared parent count."""

    def run(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
        return compare_declared(
            engine,
            actor,
            name=name,
            entity=parent,
            states=parent_states,
            field=field,
            accounted=summed(engine, actor, child, parent, field, child_states),
            exceeds=True,
            detail=lambda total, declared: detail.format(total=total, declared=declared),
        )

    return run
