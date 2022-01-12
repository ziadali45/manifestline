"""Additional reconciliation checks: free time, dunning, milestones."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.checks_common import finding as _finding
from manifestline.engine import Engine


def containers_discharged(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    """Discharged containers not yet returned accrue detention."""
    return [
        _finding(
            "containers-awaiting-return",
            "container",
            row["id"],
            f"container {row['number']} discharged, not returned",
        )
        for row in engine.project(actor, "container", ("id", "number"), {"state": "discharged"})
    ]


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


def milestones_missed(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding("milestones-missed", "milestone", row["id"], f"{row['kind']} milestone missed")
        for row in engine.project(actor, "milestone", ("id", "kind"), {"state": "missed"})
    ]


def declarations_unreleased(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    """Accepted declarations not yet released hold cargo at the border."""
    return [
        _finding(
            "declarations-unreleased",
            "customs_declaration",
            row["id"],
            f"declaration {row['reference']} accepted, not released",
        )
        for row in engine.project(
            actor, "customs_declaration", ("id", "reference"), {"state": "accepted"}
        )
    ]


REGISTRY: dict[str, Any] = {
    "containers-awaiting-return": containers_discharged,
    "invoices-final-notice": invoices_final_notice,
    "milestones-missed": milestones_missed,
    "declarations-unreleased": declarations_unreleased,
}
