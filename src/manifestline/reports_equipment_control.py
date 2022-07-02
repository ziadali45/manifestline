"""Equipment-control reports, registered into the report registry."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.validation import format_cents


def equipment_pool_position(engine: Engine, actor: str) -> dict[str, Any]:
    units = engine.field_totals(
        actor,
        "depot_equipment_pool",
        ("capacity_units", "available_units"),
        include_states=("active", "full"),
    )
    return {
        "pools_by_state": engine.group_count(actor, "depot_equipment_pool", "state"),
        "capacity_by_type": engine.group_totals(
            actor,
            "depot_equipment_pool",
            "equipment_type",
            "capacity_units",
            exclude_states=("closed",),
        ),
        "capacity_units": units["capacity_units"],
        "available_units": units["available_units"],
    }


def equipment_moves(engine: Engine, actor: str) -> dict[str, Any]:
    costs = engine.group_totals(
        actor, "equipment_move", "move_kind", "cost_cents", exclude_states=("cancelled",)
    )
    return {
        "moves_by_kind": engine.group_count(actor, "equipment_move", "move_kind"),
        "cost_by_kind_cents": costs,
        "cost_total": format_cents(sum(costs.values())),
        "holds_by_kind": engine.group_count(actor, "equipment_hold", "hold_kind"),
        "repositions_by_state": engine.group_count(actor, "empty_reposition", "state"),
    }


def equipment_maintenance(engine: Engine, actor: str) -> dict[str, Any]:
    completed = engine.field_totals(
        actor,
        "maintenance_order",
        ("estimated_cents", "actual_cents"),
        include_states=("completed",),
    )
    damage_total, damage_known = engine.money_totals(actor, "interchange_out", "damage_cents")
    return {
        "orders_by_work_kind": engine.group_count(actor, "maintenance_order", "work_kind"),
        "completed_estimated_cents": completed["estimated_cents"],
        "completed_actual_cents": completed["actual_cents"],
        "interchange_damage_cents": damage_total,
        "interchange_damage_known": damage_known,
        "releases_by_state": engine.group_count(actor, "equipment_release", "state"),
    }


REGISTRY: dict[str, Any] = {
    "equipment-pool-position": equipment_pool_position,
    "equipment-moves": equipment_moves,
    "equipment-maintenance": equipment_maintenance,
}
