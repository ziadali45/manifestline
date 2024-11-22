"""Reconciliation checks: each returns findings, never mutates.

A check answers with a list of finding dicts; an empty list is a clean
answer, a non-empty list is a negative answer (CLI exit 1).
"""

from __future__ import annotations

from collections.abc import Callable
from datetime import date
from typing import Any

from manifestline import checks_exceptions as _exceptions
from manifestline import checks_lanes as _lanes
from manifestline import checks_marine as _marine
from manifestline import checks_marine2 as _marine2
from manifestline import checks_operations as _operations
from manifestline import checks_practice as _practice
from manifestline import checks_quality as _quality
from manifestline import checks_round6 as _round6
from manifestline import checks_round7 as _round7
from manifestline import checks_round7b as _round7b
from manifestline import checks_specialist as _specialist
from manifestline import checks_trade as _trade
from manifestline.checks_common import finding as _finding
from manifestline.engine import Engine
from manifestline.errors import refuse

CheckFunc = Callable[[Engine, str, date], list[dict[str, Any]]]


def overdue_invoices(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for state in ("issued", "part_paid"):
        for invoice in engine.rows_due(
            actor, "invoice", "due_on", today.isoformat(), state=state, exclusive=True
        ):
            findings.append(
                _finding(
                    "overdue-invoices",
                    "invoice",
                    invoice["id"],
                    f"due {invoice['due_on']} still {invoice['state']}",
                )
            )
    return findings


def invoice_overpaid(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding("invoice-overpaid", "invoice", inv["id"], "paid exceeds total")
        for inv in engine.rows_field_gt(actor, "invoice", "paid_cents", "total_cents", ("id",))
    ]


def credit_notes_exceed_invoice(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    totals = engine.group_totals(
        actor,
        "credit_note",
        "invoice",
        "amount_cents",
        include_states=("issued", "applied"),
    )
    invoice_totals = {
        str(row["id"]): int(row["total_cents"] or 0)
        for row in engine.project(actor, "invoice", ("id", "total_cents"))
    }
    return [
        _finding(
            "credit-notes-exceed-invoice",
            "invoice",
            invoice_id,
            "credit notes exceed invoice total",
        )
        for invoice_id, credited in totals.items()
        if credited > invoice_totals.get(invoice_id, 0)
    ]


def stale_bookings(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for booking in engine.project(actor, "booking", ("id", "ready_on"), {"state": "draft"}):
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
    for milestone in engine.project(
        actor, "milestone", ("id", "expected_on"), {"state": "expected"}
    ):
        expected = milestone.get("expected_on")
        if expected and date.fromisoformat(str(expected)) < today:
            findings.append(
                _finding("missed-milestones", "milestone", milestone["id"], f"expected {expected}")
            )
    return findings


def expired_quotes(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for quote in engine.project(actor, "rate_quote", ("id", "valid_until"), {"state": "sent"}):
        valid = quote.get("valid_until")
        if valid and date.fromisoformat(str(valid)) < today:
            findings.append(
                _finding("expired-quotes", "rate_quote", quote["id"], f"valid until {valid}")
            )
    return findings


def shipments_without_documents(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    documented = engine.ref_set(actor, "document", "shipment")
    return [
        _finding("shipments-without-documents", "shipment", ship["id"], "no documents recorded")
        for state in ("in_transit", "arrived")
        for ship in engine.project(actor, "shipment", ("id",), {"state": state})
        if ship["id"] not in documented
    ]


def declarations_without_lines(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    with_lines = engine.ref_set(actor, "declaration_line", "customs_declaration")
    return [
        _finding(
            "declarations-without-lines",
            "customs_declaration",
            decl["id"],
            "submitted without lines",
        )
        for state in ("submitted", "accepted")
        for decl in engine.project(actor, "customs_declaration", ("id",), {"state": state})
        if decl["id"] not in with_lines
    ]


def open_exceptions(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding(
            "open-exceptions",
            "exception_case",
            case["id"],
            f"{case['kind']} opened {case.get('opened_on')}",
        )
        for state in ("open", "investigating")
        for case in engine.project(
            actor, "exception_case", ("id", "kind", "opened_on"), {"state": state}
        )
    ]


def screening_hits_open(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding(
            "screening-hits-open",
            "sanction_hit",
            hit["id"],
            f"unreviewed hit {hit['matched_name']}",
        )
        for hit in engine.project(actor, "sanction_hit", ("id", "matched_name"), {"state": "open"})
    ]


def containers_overdue_return(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding("containers-discharged", "container", box["id"], "discharged but not returned")
        for box in engine.project(actor, "container", ("id",), {"state": "discharged"})
    ]


def charges_uninvoiced(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding("charges-uninvoiced", "charge", charge["id"], "approved charge not invoiced")
        for charge in engine.project(actor, "charge", ("id",), {"state": "approved"})
    ]


def permits_expiring(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for permit in engine.project(actor, "permit", ("id", "expires_on"), {"state": "granted"}):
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
    for ship in engine.duplicate_value_rows(actor, "shipment", "reference", ("id", "reference")):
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
    with engine.read_seat(actor):
        return func(engine, actor, today)


def run_all(engine: Engine, actor: str, *, today: date) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    with engine.read_seat(actor):
        for name in sorted(REGISTRY):
            findings.extend(run_check(engine, actor, name, today=today))
    return findings


for _module in (
    _operations,
    _trade,
    _quality,
    _exceptions,
    _practice,
    _lanes,
    _marine,
    _marine2,
    _specialist,
    _round6,
    _round7,
    _round7b,
):
    REGISTRY.update(_module.REGISTRY)
