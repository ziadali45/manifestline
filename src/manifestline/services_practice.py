"""Practice-area cross-record services: cold chain, audit, onboarding, credit.

Totals aggregate in SQL through bound parent filters; Python only
combines the aggregated figures into positions.
"""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline import services
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def reefer_excursion_position(engine: Engine, actor: str, reefer_booking_id: str) -> dict[str, Any]:
    """Temperature-log deviations and open breaches for one reefer booking."""
    booking = engine.get(actor, "reefer_booking", reefer_booking_id)
    logs = engine.group_count(
        actor, "temperature_log", "state", filters={"reefer_booking": reefer_booking_id}
    )
    _lo, max_deviation, _known = engine.field_extremes(
        actor, "temperature_log", "deviation_tenths", filters={"reefer_booking": reefer_booking_id}
    )
    breaches = engine.group_count(
        actor, "cold_chain_breach", "state", filters={"reefer_booking": reefer_booking_id}
    )
    at_risk = engine.field_totals(
        actor,
        "cold_chain_breach",
        ("cargo_value_cents",),
        include_states=("detected", "investigating"),
        filters={"reefer_booking": reefer_booking_id},
    )
    return {
        "reefer_booking": reefer_booking_id,
        "commodity": booking["commodity"],
        "logs": sum(logs.values()),
        "flagged_logs": logs.get("flagged", 0),
        "max_deviation_tenths": max_deviation,
        "open_breaches": breaches.get("detected", 0) + breaches.get("investigating", 0),
        "cargo_at_risk_cents": at_risk["cargo_value_cents"],
    }


def audit_recovery_position(engine: Engine, actor: str, audit_case_id: str) -> dict[str, Any]:
    """Billed versus contracted and recovered amounts for one audit case."""
    case = engine.get(actor, "audit_case", audit_case_id)
    totals = engine.field_totals(
        actor,
        "rate_discrepancy",
        ("billed_cents", "contracted_cents"),
        filters={"audit_case": audit_case_id},
    )
    billed, contracted = totals["billed_cents"], totals["contracted_cents"]
    overcharged = billed - contracted
    discrepancies = engine.project(
        actor, "rate_discrepancy", ("id",), {"audit_case": audit_case_id}
    )
    discrepancy_ids = [str(row["id"]) for row in discrepancies]
    claims = (
        engine.find_in(actor, "overcharge_claim", "rate_discrepancy", discrepancy_ids)
        if discrepancy_ids
        else []
    )
    recovered = sum(int(row["claimed_cents"] or 0) for row in claims if row["state"] == "settled")
    return {
        "audit_case": audit_case_id,
        "reference": case["reference"],
        "discrepancies": len(discrepancies),
        "billed_cents": billed,
        "contracted_cents": contracted,
        "overcharged_cents": overcharged,
        "recovered_cents": recovered,
        "recovery_bp": ratio_bp(recovered, overcharged) if overcharged > 0 else None,
    }


def onboarding_readiness(engine: Engine, actor: str, onboarding_case_id: str) -> dict[str, Any]:
    """Checklist and document completion for one onboarding case."""
    case = engine.get(actor, "onboarding_case", onboarding_case_id)
    items = engine.group_count(
        actor,
        "onboarding_checklist_item",
        "state",
        filters={"onboarding_case": onboarding_case_id},
    )
    documents = engine.group_count(
        actor, "kyc_document", "state", filters={"onboarding_case": onboarding_case_id}
    )
    done_items = items.get("done", 0) + items.get("waived", 0)
    verified_docs = documents.get("verified", 0)
    total = sum(items.values()) + sum(documents.values())
    complete = done_items + verified_docs
    return {
        "onboarding_case": onboarding_case_id,
        "reference": case["reference"],
        "state": case["state"],
        "checklist_done": done_items,
        "checklist_total": sum(items.values()),
        "documents_verified": verified_docs,
        "documents_total": sum(documents.values()),
        "readiness_bp": ratio_bp(complete, total),
        "ready": total > 0 and complete == total,
    }


def credit_exposure_position(
    engine: Engine, actor: str, client_account_id: str, *, today: date
) -> dict[str, Any]:
    """Outstanding, active holds and headroom for one client account."""
    position = services.credit_position(engine, actor, client_account_id)
    active_states = ("placed", "under_review", "escalated")
    holds = engine.group_count(
        actor,
        "credit_hold",
        "state",
        include_states=active_states,
        filters={"client_account": client_account_id},
    )
    held = engine.field_totals(
        actor,
        "credit_hold",
        ("held_cents",),
        include_states=active_states,
        filters={"client_account": client_account_id},
    )
    overdue_reviews = engine.count_due(
        actor,
        "credit_hold",
        "review_on",
        today.isoformat(),
        include_states=active_states,
        filters={"client_account": client_account_id},
    )
    return {
        "client_account": client_account_id,
        **position,
        "active_holds": sum(holds.values()),
        "held_cents": held["held_cents"],
        "overdue_reviews": overdue_reviews,
    }
