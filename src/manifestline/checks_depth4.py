"""Additional reconciliation checks: free time, dunning, milestones."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.engine import Engine


def _finding(check: str, entity: str, record_id: object, detail: str) -> dict[str, Any]:
    return {"check": check, "entity": entity, "id": str(record_id), "detail": detail}


def containers_discharged(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    """Discharged containers not yet returned accrue detention."""
    return [
        _finding(
            "containers-discharged",
            "container",
            row["id"],
            f"container {row['number']} discharged, not returned",
        )
        for row in engine.list_rows(actor, "container", {"state": "discharged"})
    ]


def invoices_final_notice(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    """Invoices more than 45 days overdue with money outstanding."""
    findings = []
    for invoice in engine.list_rows(actor, "invoice"):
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
        for row in engine.list_rows(actor, "milestone", {"state": "missed"})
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
        for row in engine.list_rows(actor, "customs_declaration", {"state": "accepted"})
    ]


def consolidations_open_past_close(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for row in engine.list_rows(actor, "consolidation", {"state": "open"}):
        closes = row.get("closes_on")
        if closes and date.fromisoformat(str(closes)) < today:
            findings.append(
                _finding(
                    "consolidations-open-past-close",
                    "consolidation",
                    row["id"],
                    f"consolidation {row['reference']} open past close {closes}",
                )
            )
    return findings


REGISTRY: dict[str, Any] = {
    "containers-discharged": containers_discharged,
    "invoices-final-notice": invoices_final_notice,
    "milestones-missed": milestones_missed,
    "declarations-unreleased": declarations_unreleased,
    "consolidations-open-past-close": consolidations_open_past_close,
}
