"""Survey reports: pipeline, damage mix and fee income."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine


def survey_pipeline(engine: Engine, actor: str) -> dict[str, Any]:
    """Cargo surveys by state and agreed fees by charging basis."""
    return {
        "surveys_by_state": engine.group_count(actor, "cargo_survey", "state"),
        "fees_by_basis_cents": engine.group_totals(actor, "survey_fee", "basis", "amount_cents"),
    }


def survey_damage_mix(engine: Engine, actor: str) -> dict[str, Any]:
    """Damage evidence, report recommendations and tally accuracy."""
    return {
        "photos_by_damage_kind": engine.group_count(actor, "damage_photo", "damage_kind"),
        "reports_by_recommendation": engine.group_count(
            actor, "cargo_survey_report", "recommendation"
        ),
        "tally": engine.field_totals(
            actor,
            "quantity_survey",
            ("expected_count", "counted_count", "shortfall_count"),
        ),
    }


def survey_fees(engine: Engine, actor: str) -> dict[str, Any]:
    """Fee income by state, draft-survey fees and equipment condition."""
    draft_total, draft_known = engine.money_totals(actor, "draft_survey", "fee_cents")
    return {
        "fees_by_state_cents": engine.group_totals(actor, "survey_fee", "state", "amount_cents"),
        "draft_survey_fees_cents": draft_total,
        "draft_surveys_known": draft_known,
        "condition_reports_by_condition": engine.group_count(
            actor, "condition_report", "condition"
        ),
    }


REGISTRY: dict[str, Any] = {
    "survey-pipeline": survey_pipeline,
    "survey-damage-mix": survey_damage_mix,
    "survey-fees": survey_fees,
}
