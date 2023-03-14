"""Practice-area cross-record services: cold chain, audit, onboarding, credit."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline import services
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def reefer_excursion_position(engine: Engine, actor: str, reefer_booking_id: str) -> dict[str, Any]:
    """Temperature-log deviations and open breaches for one reefer booking."""
    booking = engine.get(actor, "reefer_booking", reefer_booking_id)
    logs = engine.project(
        actor,
        "temperature_log",
        ("state", "deviation_tenths"),
        {"reefer_booking": reefer_booking_id},
    )
    deviations = [int(row["deviation_tenths"] or 0) for row in logs]
    breaches = engine.project(
        actor,
        "cold_chain_breach",
        ("state", "cargo_value_cents"),
        {"reefer_booking": reefer_booking_id},
    )
    open_breaches = [row for row in breaches if row["state"] in {"detected", "investigating"}]
    return {
        "reefer_booking": reefer_booking_id,
        "commodity": booking["commodity"],
        "logs": len(logs),
        "flagged_logs": sum(1 for row in logs if row["state"] == "flagged"),
        "max_deviation_tenths": max(deviations) if deviations else None,
        "open_breaches": len(open_breaches),
        "cargo_at_risk_cents": sum(int(row["cargo_value_cents"] or 0) for row in open_breaches),
    }


def audit_recovery_position(engine: Engine, actor: str, audit_case_id: str) -> dict[str, Any]:
    """Billed versus contracted and recovered amounts for one audit case."""
    case = engine.get(actor, "audit_case", audit_case_id)
    discrepancies = engine.project(
        actor,
        "rate_discrepancy",
        ("id", "billed_cents", "contracted_cents"),
        {"audit_case": audit_case_id},
    )
    billed = sum(int(row["billed_cents"] or 0) for row in discrepancies)
    contracted = sum(int(row["contracted_cents"] or 0) for row in discrepancies)
    overcharged = billed - contracted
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
    items = engine.project(
        actor, "onboarding_checklist_item", ("state",), {"onboarding_case": onboarding_case_id}
    )
    documents = engine.project(
        actor, "kyc_document", ("state",), {"onboarding_case": onboarding_case_id}
    )
    done_items = sum(1 for row in items if row["state"] in {"done", "waived"})
    verified_docs = sum(1 for row in documents if row["state"] == "verified")
    total = len(items) + len(documents)
    complete = done_items + verified_docs
    return {
        "onboarding_case": onboarding_case_id,
        "reference": case["reference"],
        "state": case["state"],
        "checklist_done": done_items,
        "checklist_total": len(items),
        "documents_verified": verified_docs,
        "documents_total": len(documents),
        "readiness_bp": ratio_bp(complete, total),
        "ready": total > 0 and complete == total,
    }


def credit_exposure_position(
    engine: Engine, actor: str, client_account_id: str, *, today: date
) -> dict[str, Any]:
    """Outstanding, active holds and headroom for one client account."""
    position = services.credit_position(engine, actor, client_account_id)
    holds = engine.project(
        actor,
        "credit_hold",
        ("state", "held_cents", "review_on"),
        {"client_account": client_account_id},
    )
    active = [row for row in holds if row["state"] in {"placed", "under_review", "escalated"}]
    overdue_reviews = sum(
        1
        for row in active
        if row.get("review_on") and date.fromisoformat(str(row["review_on"])) < today
    )
    return {
        "client_account": client_account_id,
        **position,
        "active_holds": len(active),
        "held_cents": sum(int(row["held_cents"] or 0) for row in active),
        "overdue_reviews": overdue_reviews,
    }
