"""Exception checks: detention, final-notice dunning and milestones."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.checks_common import check_registry
from manifestline.checks_common import finding as _finding
from manifestline.engine import Engine

SPECS = (
    (
        "state",
        "containers-awaiting-return",
        "container",
        ("discharged",),
        "container {number} discharged, not returned",
        ("number",),
    ),
    ("state", "milestones-missed", "milestone", ("missed",), "{kind} milestone missed", ("kind",)),
    (
        "state",
        "declarations-unreleased",
        "customs_declaration",
        ("accepted",),
        "declaration {reference} accepted, not released",
        ("reference",),
    ),
)


def invoices_final_notice(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    """Invoices more than 45 days overdue with money outstanding."""
    findings = []
    for invoice in engine.project(
        actor, "invoice", ("id", "state", "due_on", "total_cents", "paid_cents")
    ):
        if invoice["state"] not in {"issued", "part_paid", "overdue"}:
            continue
        due = invoice.get("due_on")
        outstanding = int(invoice["total_cents"] or 0) - int(invoice["paid_cents"] or 0)
        if due and outstanding > 0 and (today - date.fromisoformat(str(due))).days > 45:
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
