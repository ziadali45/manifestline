"""Reports: air_cargo, registered into the report registry."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine


def air_waybill_pipeline(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "by_state": engine.group_count(actor, "air_waybill", "state"),
        "by_origin": engine.group_count(actor, "air_waybill", "origin_airport"),
        "screening_by_state": engine.group_count(actor, "air_screening", "state"),
    }


def air_freight_revenue(engine: Engine, actor: str) -> dict[str, Any]:
    total, known = engine.money_totals(actor, "air_waybill", "freight_cents")
    return {
        "freight_cents_by_origin": engine.group_totals(
            actor, "air_waybill", "origin_airport", "freight_cents", exclude_states=("cancelled",)
        ),
        "freight_total_cents": total,
        "freight_known": known,
    }


def air_screening_posture(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "by_method": engine.group_count(actor, "air_screening", "method"),
        "cleared_totals": engine.field_totals(
            actor, "air_screening", ("fee_cents", "pieces_screened"), include_states=("cleared",)
        ),
        "claims_cents_by_type": engine.group_totals(
            actor, "airline_claim", "claim_type", "claimed_cents"
        ),
    }


REGISTRY: dict[str, Any] = {
    "air-waybill-pipeline": air_waybill_pipeline,
    "air-freight-revenue": air_freight_revenue,
    "air-screening-posture": air_screening_posture,
}
