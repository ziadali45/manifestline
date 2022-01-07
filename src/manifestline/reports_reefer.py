"""Reports: reefer, registered into the report registry."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine


def reefer_pipeline(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "bookings_by_state": engine.group_count(actor, "reefer_booking", "state"),
        "alarms_by_severity": engine.group_count(actor, "reefer_alarm", "severity"),
        "breaches_by_state": engine.group_count(actor, "cold_chain_breach", "state"),
    }


def reefer_freight_by_commodity(engine: Engine, actor: str) -> dict[str, Any]:
    total, known = engine.money_totals(actor, "reefer_booking", "freight_cents")
    return {
        "freight_cents_by_commodity": engine.group_totals(
            actor, "reefer_booking", "commodity", "freight_cents", exclude_states=("cancelled",)
        ),
        "freight_total_cents": total,
        "freight_known": known,
    }


def reefer_incident_costs(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "cleared_alarm_totals": engine.field_totals(
            actor, "reefer_alarm", ("repair_cents", "response_minutes"), include_states=("cleared",)
        ),
        "breach_value_cents_by_state": engine.group_totals(
            actor, "cold_chain_breach", "state", "cargo_value_cents"
        ),
    }


REGISTRY: dict[str, Any] = {
    "reefer-pipeline": reefer_pipeline,
    "reefer-freight-by-commodity": reefer_freight_by_commodity,
    "reefer-incident-costs": reefer_incident_costs,
}
