"""Fumigation reports: treatment pipeline, compliance and revenue."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine


def fumigation_pipeline(engine: Engine, actor: str) -> dict[str, Any]:
    """Treatment orders by state and quoted value by fumigant."""
    return {
        "orders_by_state": engine.group_count(actor, "fumigation_order", "state"),
        "quoted_by_fumigant_cents": engine.group_totals(
            actor, "fumigation_order", "fumigant", "quoted_cents"
        ),
    }


def treatment_compliance(engine: Engine, actor: str) -> dict[str, Any]:
    """Certificates, gas readings and reinspections awaiting clearance."""
    return {
        "certificates_by_state": engine.group_count(actor, "treatment_certificate", "state"),
        "readings_by_state": engine.group_count(actor, "gas_reading", "state"),
        "reinspections_by_reason": engine.group_count(actor, "reinspection", "reason"),
    }


def fumigation_revenue(engine: Engine, actor: str) -> dict[str, Any]:
    """Invoiced treatment revenue against gas and labour cost."""
    phyto_total, phyto_known = engine.money_totals(actor, "phytosanitary_cert", "fee_cents")
    return {
        "invoiced_by_state_cents": engine.group_totals(
            actor, "fumigation_invoice", "state", "amount_cents"
        ),
        "costs": engine.field_totals(
            actor, "fumigation_invoice", ("gas_cost_cents", "labour_cents")
        ),
        "phytosanitary_fees_cents": phyto_total,
        "phytosanitary_certs_known": phyto_known,
    }


REGISTRY: dict[str, Any] = {
    "fumigation-pipeline": fumigation_pipeline,
    "treatment-compliance": treatment_compliance,
    "fumigation-revenue": fumigation_revenue,
}
