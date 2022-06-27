"""Freight-audit reports: recovery, findings mix and realised savings."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def audit_recovery_position(engine: Engine, actor: str) -> dict[str, Any]:
    """Claimed overcharges by state against cash actually recovered."""
    claims = engine.group_totals(actor, "overcharge_claim", "state", "claimed_cents")
    recovered, known = engine.money_totals(actor, "recovery_payment", "amount_cents")
    return {
        "claims_by_state_cents": claims,
        "recovered_cents": recovered,
        "recovery_payments_known": known,
        "recovery_rate_bp": ratio_bp(recovered, sum(claims.values())),
    }


def audit_findings_mix(engine: Engine, actor: str) -> dict[str, Any]:
    """Where discrepancies sit, by charge kind and workflow state."""
    return {
        "discrepancies_by_charge_kind": engine.group_count(
            actor, "rate_discrepancy", "charge_kind"
        ),
        "discrepancies_by_state": engine.group_count(actor, "rate_discrepancy", "state"),
        "billed_vs_contracted_cents": engine.field_totals(
            actor, "rate_discrepancy", ("billed_cents", "contracted_cents")
        ),
    }


def audit_savings(engine: Engine, actor: str) -> dict[str, Any]:
    """Live savings by kind (expired savings excluded) and case scope."""
    return {
        "savings_by_kind_cents": engine.group_totals(
            actor,
            "audit_saving",
            "saving_kind",
            "amount_cents",
            exclude_states=("expired",),
        ),
        "cases_by_scope": engine.group_count(actor, "audit_case", "scope"),
    }


REGISTRY: dict[str, Any] = {
    "audit-recovery-position": audit_recovery_position,
    "audit-findings-mix": audit_findings_mix,
    "audit-savings": audit_savings,
}
