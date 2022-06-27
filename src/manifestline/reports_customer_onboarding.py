"""Customer-onboarding reports, registered into the report registry."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.validation import format_cents, ratio_bp


def onboarding_pipeline(engine: Engine, actor: str) -> dict[str, Any]:
    by_state = engine.group_count(actor, "onboarding_case", "state")
    decided = by_state.get("approved", 0) + by_state.get("rejected", 0)
    expected = engine.group_totals(
        actor,
        "onboarding_case",
        "applicant_kind",
        "expected_monthly_cents",
        exclude_states=("rejected",),
    )
    return {
        "cases_by_state": by_state,
        "cases_by_applicant_kind": engine.group_count(actor, "onboarding_case", "applicant_kind"),
        "expected_monthly_by_kind_cents": expected,
        "expected_monthly_total": format_cents(sum(expected.values())),
        "approval_rate_bp": ratio_bp(by_state.get("approved", 0), decided),
    }


def onboarding_kyc(engine: Engine, actor: str) -> dict[str, Any]:
    screened = engine.field_totals(
        actor,
        "sanctions_clearance",
        ("match_count",),
        include_states=("cleared", "hit_confirmed"),
    )
    return {
        "documents_by_kind": engine.group_count(actor, "kyc_document", "doc_kind"),
        "documents_by_state": engine.group_count(actor, "kyc_document", "state"),
        "clearances_by_state": engine.group_count(actor, "sanctions_clearance", "state"),
        "screened_match_count": screened["match_count"],
        "checklist_by_state": engine.group_count(actor, "onboarding_checklist_item", "state"),
    }


def onboarding_credit(engine: Engine, actor: str) -> dict[str, Any]:
    approved = engine.field_totals(
        actor, "credit_assessment", ("recommended_limit_cents",), include_states=("approved",)
    )
    return {
        "assessments_by_state": engine.group_count(actor, "credit_assessment", "state"),
        "approved_limit_cents": approved["recommended_limit_cents"],
        "activated_limit_by_currency_cents": engine.group_totals(
            actor,
            "account_activation",
            "currency",
            "credit_limit_cents",
            include_states=("activated", "suspended"),
        ),
        "reviews_by_state": engine.group_count(actor, "periodic_review", "state"),
    }


REGISTRY: dict[str, Any] = {
    "onboarding-pipeline": onboarding_pipeline,
    "onboarding-kyc": onboarding_kyc,
    "onboarding-credit": onboarding_credit,
}
