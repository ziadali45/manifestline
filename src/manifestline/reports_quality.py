"""Project, quality, digital and finance-operations reports."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.validation import format_cents, ratio_bp


def project_book(engine: Engine, actor: str) -> dict[str, Any]:
    cost, _ = engine.money_totals(actor, "project_cost", "amount_cents")
    return {
        "projects_by_state": engine.group_count(actor, "project_cargo", "state"),
        "lifts_by_state": engine.group_count(actor, "heavy_lift", "state"),
        "project_cost": format_cents(cost),
    }


def quality_posture(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "audits_by_state": engine.group_count(actor, "quality_audit", "state"),
        "nonconformances_by_severity": engine.group_count(actor, "nonconformance", "severity"),
        "nonconformances_by_state": engine.group_count(actor, "nonconformance", "state"),
    }


def digital_health(engine: Engine, actor: str) -> dict[str, Any]:
    totals = engine.field_totals(actor, "sync_run", ("records", "errors"))
    records, errors = totals["records"], totals["errors"]
    return {
        "integrations_by_state": engine.group_count(actor, "integration", "state"),
        "edi_by_state": engine.group_count(actor, "edi_message", "state"),
        "sync_records": records,
        "sync_errors": errors,
        "sync_error_rate_bp": ratio_bp(errors, records),
    }


def finance_ops_book(engine: Engine, actor: str) -> dict[str, Any]:
    budget, _ = engine.money_totals(actor, "budget", "amount_cents")
    accrual, _ = engine.money_totals(actor, "accrual", "amount_cents")
    provision, _ = engine.money_totals(actor, "provision", "amount_cents")
    return {
        "budget": format_cents(budget),
        "accruals": format_cents(accrual),
        "provisions": format_cents(provision),
        "reconciliations_by_state": engine.group_count(actor, "bank_reconciliation", "state"),
    }


REGISTRY: dict[str, Any] = {
    "project-book": project_book,
    "quality-posture": quality_posture,
    "digital-health": digital_health,
    "finance-ops-book": finance_ops_book,
}
