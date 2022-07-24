"""Practice-area analytics: modal mix, audit recovery, onboarding funnel."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def modal_mix(engine: Engine, actor: str) -> dict[str, Any]:
    """Record counts across the modal practice areas."""
    return {
        "reefer_bookings": engine.group_count(actor, "reefer_booking", "state"),
        "air_waybills": engine.group_count(actor, "air_waybill", "state"),
        "rail_consignments": engine.group_count(actor, "rail_consignment", "state"),
        "haulage_orders": engine.group_count(actor, "haulage_order", "state"),
        "terminal_calls": engine.group_count(actor, "terminal_call", "state"),
    }


def audit_recovery_by_scope(engine: Engine, actor: str) -> list[dict[str, Any]]:
    """Overcharged and recovered cents grouped by audit scope."""
    scope_of = {
        str(row["id"]): str(row["scope"])
        for row in engine.project(actor, "audit_case", ("id", "scope"))
    }
    by_scope: dict[str, dict[str, int]] = {}
    for row in engine.project(
        actor, "rate_discrepancy", ("audit_case", "billed_cents", "contracted_cents")
    ):
        scope = scope_of.get(str(row["audit_case"]), "unknown")
        entry = by_scope.setdefault(scope, {"discrepancies": 0, "overcharged_cents": 0})
        entry["discrepancies"] += 1
        entry["overcharged_cents"] += int(row["billed_cents"] or 0) - int(
            row["contracted_cents"] or 0
        )
    return [
        {
            "scope": scope,
            **entry,
        }
        for scope, entry in sorted(by_scope.items())
    ]


def onboarding_funnel(engine: Engine, actor: str) -> dict[str, Any]:
    """Onboarding cases by state with approval rate over decided cases."""
    by_state = engine.group_count(actor, "onboarding_case", "state")
    decided = by_state.get("approved", 0) + by_state.get("rejected", 0)
    return {
        "by_state": by_state,
        "decided": decided,
        "approval_rate_bp": ratio_bp(by_state.get("approved", 0), decided),
        "by_country": engine.group_count(actor, "onboarding_case", "country_code"),
    }


def credit_hold_exposure(engine: Engine, actor: str) -> dict[str, Any]:
    """Active credit holds: count, held cents and reasons."""
    active = ("placed", "under_review", "escalated")
    counts = engine.group_count(actor, "credit_hold", "state", include_states=active)
    held = engine.group_totals(actor, "credit_hold", "reason", "held_cents", include_states=active)
    return {
        "active_by_state": counts,
        "held_by_reason_cents": held,
        "held_total_cents": sum(held.values()),
    }


def lease_portfolio(engine: Engine, actor: str) -> dict[str, Any]:
    """Container lease portfolio: agreements, units and monthly rate."""
    monthly = engine.group_totals(
        actor, "lease_agreement", "state", "monthly_rate_cents", include_states=("active",)
    )
    units = engine.field_totals(actor, "lease_agreement", ("units",), include_states=("active",))
    return {
        "agreements_by_state": engine.group_count(actor, "lease_agreement", "state"),
        "active_units": units["units"],
        "active_monthly_cents": monthly.get("active", 0),
        "units_by_state": engine.group_count(actor, "container_lease_unit", "state"),
    }
