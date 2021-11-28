"""Reconciliation checks: each returns findings, never mutates.

A check answers with a list of finding dicts; an empty list is a clean
answer, a non-empty list is a negative answer (CLI exit 1).
"""

from __future__ import annotations

from collections.abc import Callable
from datetime import date
from typing import Any

from manifestline.engine import Engine
from manifestline.errors import refuse

CheckFunc = Callable[[Engine, str, date], list[dict[str, Any]]]


def _finding(check: str, entity: str, record_id: Any, detail: str) -> dict[str, Any]:
    return {"check": check, "entity": entity, "id": record_id, "detail": detail}


def overdue_invoices(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for invoice in engine.list_rows(actor, "invoice"):
        due = invoice.get("due_on")
        if (
            invoice["state"] in {"issued", "part_paid"}
            and due
            and date.fromisoformat(str(due)) < today
        ):
            findings.append(
                _finding(
                    "overdue-invoices",
                    "invoice",
                    invoice["id"],
                    f"due {due} still {invoice['state']}",
                )
            )
    return findings


def invoice_overpaid(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding("invoice-overpaid", "invoice", inv["id"], "paid exceeds total")
        for inv in engine.list_rows(actor, "invoice")
        if int(inv["paid_cents"] or 0) > int(inv["total_cents"] or 0)
    ]


def credit_notes_exceed_invoice(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    totals: dict[str, int] = {}
    for note in engine.list_rows(actor, "credit_note"):
        if note["state"] in {"issued", "applied"}:
            key = str(note["invoice"])
            totals[key] = totals.get(key, 0) + int(note["amount_cents"])
    findings = []
    for invoice_id, credited in totals.items():
        invoice = engine.get(actor, "invoice", invoice_id)
        if credited > int(invoice["total_cents"] or 0):
            findings.append(
                _finding(
                    "credit-notes-exceed-invoice",
                    "invoice",
                    invoice_id,
                    "credit notes exceed invoice total",
                )
            )
    return findings


def stale_bookings(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for booking in engine.list_rows(actor, "booking", {"state": "draft"}):
        ready = booking.get("ready_on")
        if ready and date.fromisoformat(str(ready)) < today:
            findings.append(
                _finding(
                    "stale-bookings", "booking", booking["id"], f"draft past ready date {ready}"
                )
            )
    return findings


def missed_milestones(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for milestone in engine.list_rows(actor, "milestone", {"state": "expected"}):
        expected = milestone.get("expected_on")
        if expected and date.fromisoformat(str(expected)) < today:
            findings.append(
                _finding("missed-milestones", "milestone", milestone["id"], f"expected {expected}")
            )
    return findings


def expired_quotes(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for quote in engine.list_rows(actor, "rate_quote", {"state": "sent"}):
        valid = quote.get("valid_until")
        if valid and date.fromisoformat(str(valid)) < today:
            findings.append(
                _finding("expired-quotes", "rate_quote", quote["id"], f"valid until {valid}")
            )
    return findings


def shipments_without_documents(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    documented = {
        str(doc["shipment"]) for doc in engine.list_rows(actor, "document") if doc.get("shipment")
    }
    return [
        _finding("shipments-without-documents", "shipment", ship["id"], "no documents recorded")
        for ship in engine.list_rows(actor, "shipment")
        if ship["state"] in {"in_transit", "arrived"} and ship["id"] not in documented
    ]


def declarations_without_lines(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    with_lines = {
        str(line["customs_declaration"]) for line in engine.list_rows(actor, "declaration_line")
    }
    return [
        _finding(
            "declarations-without-lines",
            "customs_declaration",
            decl["id"],
            "submitted without lines",
        )
        for decl in engine.list_rows(actor, "customs_declaration")
        if decl["state"] in {"submitted", "accepted"} and decl["id"] not in with_lines
    ]


def open_exceptions(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding(
            "open-exceptions",
            "exception_case",
            case["id"],
            f"{case['kind']} opened {case.get('opened_on')}",
        )
        for case in engine.list_rows(actor, "exception_case")
        if case["state"] in {"open", "investigating"}
    ]


def screening_hits_open(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding(
            "screening-hits-open",
            "sanction_hit",
            hit["id"],
            f"unreviewed hit {hit['matched_name']}",
        )
        for hit in engine.list_rows(actor, "sanction_hit", {"state": "open"})
    ]


def containers_overdue_return(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding("containers-discharged", "container", box["id"], "discharged but not returned")
        for box in engine.list_rows(actor, "container", {"state": "discharged"})
    ]


def charges_uninvoiced(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding("charges-uninvoiced", "charge", charge["id"], "approved charge not invoiced")
        for charge in engine.list_rows(actor, "charge", {"state": "approved"})
    ]


def permits_expiring(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for permit in engine.list_rows(actor, "permit", {"state": "granted"}):
        expires = permit.get("expires_on")
        if expires and date.fromisoformat(str(expires)) < today:
            findings.append(
                _finding(
                    "permits-expiring", "permit", permit["id"], f"expired {expires} still granted"
                )
            )
    return findings


def duplicate_shipment_references(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    seen: dict[str, str] = {}
    findings = []
    for ship in engine.list_rows(actor, "shipment"):
        reference = str(ship["reference"])
        if reference in seen:
            findings.append(
                _finding(
                    "duplicate-shipment-references",
                    "shipment",
                    ship["id"],
                    f"reference {reference} reused",
                )
            )
        seen[reference] = str(ship["id"])
    return findings


REGISTRY: dict[str, CheckFunc] = {
    "overdue-invoices": overdue_invoices,
    "invoice-overpaid": invoice_overpaid,
    "credit-notes-exceed-invoice": credit_notes_exceed_invoice,
    "stale-bookings": stale_bookings,
    "missed-milestones": missed_milestones,
    "expired-quotes": expired_quotes,
    "shipments-without-documents": shipments_without_documents,
    "declarations-without-lines": declarations_without_lines,
    "open-exceptions": open_exceptions,
    "screening-hits-open": screening_hits_open,
    "containers-discharged": containers_overdue_return,
    "charges-uninvoiced": charges_uninvoiced,
    "permits-expiring": permits_expiring,
    "duplicate-shipment-references": duplicate_shipment_references,
}


def run_check(engine: Engine, actor: str, name: str, *, today: date) -> list[dict[str, Any]]:
    try:
        func = REGISTRY[name]
    except KeyError:
        raise refuse("bad_value", f"unknown check: {name!r}") from None
    return func(engine, actor, today)


def run_all(engine: Engine, actor: str, *, today: date) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    for name in sorted(REGISTRY):
        findings.extend(run_check(engine, actor, name, today=today))
    return findings


from manifestline import checks_depth as _depth
from manifestline import checks_depth2 as _depth2

REGISTRY.update(_depth.REGISTRY)
REGISTRY.update(_depth2.REGISTRY)

from manifestline import checks_depth3 as _depth3

REGISTRY.update(_depth3.REGISTRY)

from manifestline import checks_depth4 as _depth4

REGISTRY.update(_depth4.REGISTRY)
