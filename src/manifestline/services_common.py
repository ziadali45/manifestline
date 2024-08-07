"""Shared cross-record position helpers.

Every total is aggregated in SQL through the engine primitives with
bound parent filters; Python only combines aggregated figures.
"""

from __future__ import annotations

from types import SimpleNamespace
from typing import Any

from manifestline.engine import Engine

_Fields = tuple[str, ...]


def bound(engine: Engine, actor: str, field: str, pid: str) -> SimpleNamespace:
    """Aggregates and the parent row, bound to one parent record."""
    bound = {field: pid}

    def states(entity: str) -> dict[str, int]:
        return engine.group_count(actor, entity, "state", filters=bound)

    def totals(
        entity: str, fields: _Fields, inc: _Fields = (), exc: _Fields = ()
    ) -> dict[str, int]:
        return engine.field_totals(
            actor, entity, fields, include_states=inc, exclude_states=exc, filters=bound
        )

    def group(entity: str, group_field: str, sum_field: str) -> dict[str, int]:
        return engine.group_totals(actor, entity, group_field, sum_field, filters=bound)

    def due(entity: str, date_field: str, before: str, include: tuple[str, ...]) -> int:
        return engine.count_due(
            actor, entity, date_field, before, include_states=include, filters=bound
        )

    def project(entity: str, columns: tuple[str, ...]) -> list[dict[str, Any]]:
        return engine.project(actor, entity, columns, bound)

    return SimpleNamespace(
        states=states,
        totals=totals,
        group=group,
        due=due,
        project=project,
        row=engine.get(actor, field, pid),
    )


def position_head(q: SimpleNamespace, *fields: str) -> dict[str, Any]:
    """Reference plus named parent fields heading a position result."""
    return {"reference": q.row["reference"], **{field: q.row[field] for field in fields}}
