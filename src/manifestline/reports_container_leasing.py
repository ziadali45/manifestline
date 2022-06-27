"""Reports: container_leasing, registered into the report registry."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine


def lease_pipeline(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "agreements_by_state": engine.group_count(actor, "lease_agreement", "state"),
        "units_by_type": engine.group_count(actor, "container_lease_unit", "equipment_type"),
        "units_by_state": engine.group_count(actor, "container_lease_unit", "state"),
    }


def lease_revenue(engine: Engine, actor: str) -> dict[str, Any]:
    total, known = engine.money_totals(actor, "lease_invoice_run", "total_cents")
    return {
        "monthly_cents_by_lessee": engine.group_totals(
            actor,
            "lease_agreement",
            "lessee_name",
            "monthly_rate_cents",
            exclude_states=("terminated", "expired"),
        ),
        "invoiced_total_cents": total,
        "invoiced_known": known,
    }


def lease_damage_costs(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "survey_fee_cents_by_severity": engine.group_totals(
            actor, "damage_survey", "severity", "survey_fee_cents"
        ),
        "repair_totals": engine.field_totals(
            actor, "repair_estimate", ("labour_cents", "parts_cents", "total_cents")
        ),
    }


REGISTRY: dict[str, Any] = {
    "lease-pipeline": lease_pipeline,
    "lease-revenue": lease_revenue,
    "lease-damage-costs": lease_damage_costs,
}
