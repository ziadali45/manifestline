"""Shared cross-record position helpers.

Every total is aggregated in SQL through the engine primitives with
bound parent filters; Python only combines aggregated figures.
"""

from __future__ import annotations

from types import SimpleNamespace
from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp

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


def _unit(count_field: str) -> str:
    """Plural unit noun for a ``*_count`` field; other fields pass through."""
    return count_field[:-6] + "s" if count_field.endswith("_count") else count_field


def assayed_position(
    q: SimpleNamespace,
    head: tuple[str, ...],
    test_entity: str,
    lot: tuple[str, tuple[str, str], tuple[str, ...]],
    warehouse: tuple[str, str, tuple[str, ...]],
    packed: tuple[str, tuple[str, str], tuple[str, ...]],
) -> dict[str, Any]:
    """Standard assay/lot/warehouse/packed position over a bound parent.

    Result keys derive from the lot/packed states and count-field units:
    ``<lot_state>_<unit>``, ``<lot_state>_lot_cents``,
    ``<packed_state>_<unit>``, ``<packed_state>_<grams field>``, its bp
    share and ``<warehouse state>_<warehouse unit>``. The packed share denominator
    is the parent count field named last in ``head``; unknown stays
    unknown through ``ratio_bp``.
    """
    test = q.states(test_entity)
    lot_totals = q.totals(lot[0], lot[1], lot[2])
    stored = q.totals(warehouse[0], (warehouse[1],), warehouse[2])
    packed_totals = q.totals(packed[0], packed[1], packed[2])
    decided = test.get("passed", 0) + test.get("failed", 0)
    lot_state, packed_state = lot[2][0], packed[2][0]
    return position_head(q, *head) | {
        f"{lot_state}_{_unit(lot[1][0])}": lot_totals[lot[1][0]],
        f"{lot_state}_lot_cents": lot_totals[lot[1][1]],
        f"{packed_state}_{_unit(packed[1][0])}": packed_totals[packed[1][0]],
        f"{packed_state}_{packed[1][1]}": packed_totals[packed[1][1]],
        f"{packed_state}_{_unit(packed[1][0])}_bp": ratio_bp(
            packed_totals[packed[1][0]], q.row[head[-1]]
        ),
        f"{warehouse[2][0]}_{_unit(warehouse[1])}": stored[warehouse[1]],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def processed_position(
    q: SimpleNamespace,
    head: tuple[str, ...],
    test_entity: str,
    lot: tuple[str, tuple[str, str], tuple[str, ...]],
    warehouse: tuple[str, str, tuple[str, ...]],
    process: tuple[str, str, tuple[str, ...]],
    keys: tuple[str, ...],
) -> dict[str, Any]:
    """Assay/lot/warehouse/process position over a bound parent.

    ``keys`` names lot count, lot cents, lot share bp, stored count
    and processed grams; the share denominator is the parent count
    field named last in ``head``.
    """
    test = q.states(test_entity)
    lot_totals = q.totals(lot[0], lot[1], lot[2])
    stored = q.totals(warehouse[0], (warehouse[1],), warehouse[2])
    processed = q.totals(process[0], (process[1],), process[2])
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, *head) | {
        keys[0]: lot_totals[lot[1][0]],
        keys[1]: lot_totals[lot[1][1]],
        keys[2]: ratio_bp(lot_totals[lot[1][0]], q.row[head[-1]]),
        keys[3]: stored[warehouse[1]],
        keys[4]: processed[process[1]],
        (keys[5] if len(keys) > 5 else "assay_pass_bp"): ratio_bp(test.get("passed", 0), decided),
        (keys[6] if len(keys) > 6 else "failed_assays"): test.get("failed", 0),
    }


def position_functions(specs: dict[str, tuple[Any, ...]]) -> dict[str, Any]:
    """Build assayed-position functions from a spec table.

    Each entry maps the public function name to ``(parent, head, test,
    lot, warehouse, packed)`` exactly as ``assayed_position`` takes
    them, so an area module is a table, not repeated function bodies.
    """
    functions: dict[str, Any] = {}
    for name, (parent, head, test, lot, warehouse, packed) in specs.items():

        def run(
            engine: Engine,
            actor: str,
            parent_id: str,
            _parent: str = parent,
            _head: tuple[str, ...] = head,
            _test: str = test,
            _lot: Any = lot,
            _warehouse: Any = warehouse,
            _packed: Any = packed,
        ) -> dict[str, Any]:
            return assayed_position(
                bound(engine, actor, _parent, parent_id),
                _head,
                _test,
                _lot,
                _warehouse,
                _packed,
            )

        run.__name__ = name
        run.__doc__ = f"Cross-record position for one {parent.replace('_', ' ')}."
        functions[name] = run
    return functions
