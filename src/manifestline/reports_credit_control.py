"""Credit-control reports, registered into the report registry."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.validation import format_cents, ratio_bp


def credit_exposure(engine: Engine, actor: str) -> dict[str, Any]:
    held = engine.group_totals(
        actor,
        "credit_hold",
        "reason",
        "held_cents",
        include_states=("placed", "under_review", "escalated"),
    )
    insured = engine.field_totals(
        actor,
        "credit_insurance_limit",
        ("insured_limit_cents",),
        include_states=("approved", "active"),
    )
    return {
        "holds_by_reason": engine.group_count(actor, "credit_hold", "reason"),
        "held_by_reason_cents": held,
        "held_total": format_cents(sum(held.values())),
        "insured_limit_cents": insured["insured_limit_cents"],
        "limit_reviews_by_state": engine.group_count(actor, "credit_limit_review", "state"),
    }


def dunning_outcomes(engine: Engine, actor: str) -> dict[str, Any]:
    by_state = engine.group_count(actor, "payment_promise", "state")
    settled = by_state.get("kept", 0) + by_state.get("broken", 0)
    kept = engine.field_totals(
        actor, "payment_promise", ("promised_cents",), include_states=("kept",)
    )
    return {
        "letters_by_stage": engine.group_count(actor, "dunning_letter", "stage"),
        "chased_by_stage_cents": engine.group_totals(
            actor,
            "dunning_letter",
            "stage",
            "amount_cents",
            include_states=("sent", "responded", "escalated"),
        ),
        "promises_by_state": by_state,
        "kept_cents": kept["promised_cents"],
        "kept_rate_bp": ratio_bp(by_state.get("kept", 0), settled),
    }


def collections_position(engine: Engine, actor: str) -> dict[str, Any]:
    live = engine.field_totals(
        actor,
        "collection_case",
        ("claim_cents", "recovered_cents"),
        include_states=("negotiating", "legal_action", "settled"),
    )
    provision_total, provision_known = engine.money_totals(
        actor, "bad_debt_provision", "amount_cents"
    )
    return {
        "cases_by_state": engine.group_count(actor, "collection_case", "state"),
        "claim_cents": live["claim_cents"],
        "recovered_cents": live["recovered_cents"],
        "recovery_rate_bp": ratio_bp(live["recovered_cents"], live["claim_cents"]),
        "provision_cents": provision_total,
        "provision_known": provision_known,
    }


REGISTRY: dict[str, Any] = {
    "credit-exposure": credit_exposure,
    "dunning-outcomes": dunning_outcomes,
    "collections-position": collections_position,
}
