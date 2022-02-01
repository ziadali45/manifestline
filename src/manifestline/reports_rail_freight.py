"""Reports: rail_freight, registered into the report registry."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine


def rail_pipeline(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "consignments_by_state": engine.group_count(actor, "rail_consignment", "state"),
        "delays_by_cause": engine.group_count(actor, "rail_delay", "cause"),
        "slots_by_state": engine.group_count(actor, "train_slot", "state"),
    }


def rail_freight_by_origin(engine: Engine, actor: str) -> dict[str, Any]:
    total, known = engine.money_totals(actor, "rail_consignment", "freight_cents")
    return {
        "freight_cents_by_origin": engine.group_totals(
            actor,
            "rail_consignment",
            "origin_station",
            "freight_cents",
            exclude_states=("cancelled",),
        ),
        "freight_total_cents": total,
        "freight_known": known,
    }


def rail_delay_costs(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "compensation_cents_by_cause": engine.group_totals(
            actor, "rail_delay", "cause", "compensation_cents"
        ),
        "delay_totals": engine.field_totals(
            actor, "rail_delay", ("delay_minutes", "compensation_cents")
        ),
    }


REGISTRY: dict[str, Any] = {
    "rail-pipeline": rail_pipeline,
    "rail-freight-by-origin": rail_freight_by_origin,
    "rail-delay-costs": rail_delay_costs,
}
