"""Additional freight reports, registered into the report registry."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.validation import format_cents, ratio_bp


def quote_conversion(engine: Engine, actor: str) -> dict[str, Any]:
    by_state = engine.group_count(actor, "rate_quote", "state")
    total = sum(by_state.values())
    return {"by_state": by_state, "accepted_rate_bp": ratio_bp(by_state.get("accepted", 0), total)}


def booking_pipeline(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "bookings_by_state": engine.group_count(actor, "booking", "state"),
        "space_requests_by_state": engine.group_count(actor, "space_request", "state"),
        "equipment_by_state": engine.group_count(actor, "equipment_request", "state"),
    }


def consolidation_load(engine: Engine, actor: str) -> dict[str, Any]:
    totals = engine.field_totals(
        actor,
        "consolidation_member",
        ("gross_grams", "volume_mm3"),
        include_states=("loaded",),
    )
    counts = engine.group_count(actor, "consolidation_member", "state")
    return {
        "loaded_members": counts.get("loaded", 0),
        "loaded_grams": totals["gross_grams"],
        "loaded_volume_mm3": totals["volume_mm3"],
    }


def container_fleet(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "by_state": engine.group_count(actor, "container", "state"),
        "by_type": engine.group_count(actor, "container", "equipment_type"),
    }


def milestone_performance(engine: Engine, actor: str) -> dict[str, Any]:
    by_state = engine.group_count(actor, "milestone", "state")
    total = sum(by_state.values())
    return {"by_state": by_state, "reached_rate_bp": ratio_bp(by_state.get("reached", 0), total)}


def disbursement_position(engine: Engine, actor: str) -> dict[str, Any]:
    by_state = engine.group_totals(actor, "disbursement", "state", "amount_cents")
    return {"by_state_cents": by_state, "outstanding": format_cents(by_state.get("paid", 0))}


def client_concentration(engine: Engine, actor: str) -> dict[str, Any]:
    by_client = engine.group_totals(
        actor,
        "invoice",
        "client_account",
        "total_cents",
        include_states=("issued", "part_paid", "overdue", "paid"),
    )
    total = sum(by_client.values())
    top = max(by_client.values(), default=0)
    return {"by_client_cents": by_client, "top_share_bp": ratio_bp(top, total)}


def compliance_posture(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "cases_by_state": engine.group_count(actor, "compliance_case", "state"),
        "findings_by_severity": engine.group_count(actor, "compliance_finding", "severity"),
        "dg_by_state": engine.group_count(actor, "dangerous_goods", "state"),
    }


def portal_adoption(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "users_by_state": engine.group_count(actor, "portal_user", "state"),
        "shared_by_state": engine.group_count(actor, "shared_document", "state"),
    }


def staff_coverage(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "by_role": engine.group_count(actor, "staff_member", "role"),
        "by_state": engine.group_count(actor, "staff_member", "state"),
        "teams": engine.group_count(actor, "team", "state"),
    }


REGISTRY: dict[str, Any] = {
    "quote-conversion": quote_conversion,
    "booking-pipeline": booking_pipeline,
    "consolidation-load": consolidation_load,
    "container-fleet": container_fleet,
    "milestone-performance": milestone_performance,
    "disbursement-position": disbursement_position,
    "client-concentration": client_concentration,
    "compliance-posture": compliance_posture,
    "portal-adoption": portal_adoption,
    "staff-coverage": staff_coverage,
}
