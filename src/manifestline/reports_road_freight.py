"""Reports: road_freight, registered into the report registry."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine


def haulage_pipeline(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "orders_by_state": engine.group_count(actor, "haulage_order", "state"),
        "appointments_by_state": engine.group_count(actor, "road_delivery_appointment", "state"),
        "inspections_by_state": engine.group_count(actor, "vehicle_inspection", "state"),
    }


def haulage_revenue_by_pickup(engine: Engine, actor: str) -> dict[str, Any]:
    total, known = engine.money_totals(actor, "haulage_order", "haulage_cents")
    return {
        "haulage_cents_by_pickup": engine.group_totals(
            actor, "haulage_order", "pickup_place", "haulage_cents", exclude_states=("cancelled",)
        ),
        "haulage_total_cents": total,
        "haulage_known": known,
    }


def road_costs(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "toll_cents_by_country": engine.group_totals(actor, "road_toll", "country", "amount_cents"),
        "detention_totals": engine.field_totals(
            actor, "road_delivery_appointment", ("detention_cents", "waiting_minutes")
        ),
    }


REGISTRY: dict[str, Any] = {
    "haulage-pipeline": haulage_pipeline,
    "haulage-revenue-by-pickup": haulage_revenue_by_pickup,
    "road-costs": road_costs,
}
