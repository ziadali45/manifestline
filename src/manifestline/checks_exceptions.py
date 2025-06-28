"""Exception checks: detention, final-notice dunning and milestones."""

from __future__ import annotations

from datetime import date, timedelta
from typing import Any

from manifestline.checks_common import check_registry
from manifestline.checks_common import finding as _finding
from manifestline.engine import Engine

SPECS = (
    "containers-awaiting-return=state:container(discharged):"
    "container {number} discharged, not returned",
    "milestones-missed=state:milestone(missed):{kind} milestone missed",
    "declarations-unreleased=state:customs_declaration(accepted):"
    "declaration {reference} accepted, not released",
)


def invoices_final_notice(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    """Invoices more than 45 days overdue with money outstanding."""
    findings = []
    cutoff = (today - timedelta(days=45)).isoformat()
    for invoice in engine.rows_due(actor, "invoice", "due_on", cutoff, exclusive=True):
        if invoice["state"] not in {"issued", "part_paid", "overdue"}:
            continue
        outstanding = int(invoice["total_cents"] or 0) - int(invoice["paid_cents"] or 0)
        if outstanding > 0:
            findings.append(
                _finding(
                    "invoices-final-notice",
                    "invoice",
                    invoice["id"],
                    f"{outstanding} cents outstanding past final notice",
                )
            )
    return findings


REGISTRY: dict[str, Any] = {
    **check_registry(SPECS),
    "invoices-final-notice": invoices_final_notice,
}
