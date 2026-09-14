"""Reconciliation checks: each returns findings, never mutates.

A check answers with a list of finding dicts; an empty list is a clean
answer, a non-empty list is a negative answer (CLI exit 1).
"""

from __future__ import annotations

from collections.abc import Callable
from datetime import date
from typing import Any

from manifestline import checks_agri_health as _agri
from manifestline import checks_battery_minerals as _minerals
from manifestline import checks_bulk_cargo as _bulk_cargo
from manifestline import checks_commodities as _commodities
from manifestline import checks_commodities2 as _commodities2
from manifestline import checks_exceptions as _exceptions
from manifestline import checks_fruit as _fruit
from manifestline import checks_industrial as _industrial
from manifestline import checks_lanes as _lanes
from manifestline import checks_marine as _marine
from manifestline import checks_marine2 as _marine2
from manifestline import checks_marine_works as _marine_works
from manifestline import checks_materials_trade as _materials
from manifestline import checks_operations as _operations
from manifestline import checks_practice as _practice
from manifestline import checks_quality as _quality
from manifestline import checks_secure_cargo as _secure_cargo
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
    rows = engine.parent_child_totals(
        actor,
        "invoice",
        "credit_note",
        "invoice",
        "amount_cents",
        ("id", "total_cents"),
        include_child_states=("issued", "applied"),
    )
    return [
        _finding(
            "credit-notes-exceed-invoice",
            "invoice",
            row["id"],
            "credit notes exceed invoice total",
        )
        for row in rows
        if int(row["child_total"]) > int(row.get("total_cents") or 0)
    ]


def stale_bookings(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding("stale-bookings", "booking", row["id"], f"draft past ready date {row['ready_on']}")
        for row in engine.rows_due(
            actor, "booking", "ready_on", today.isoformat(), state="draft", exclusive=True
        )
    ]


def missed_milestones(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding("missed-milestones", "milestone", row["id"], f"expected {row['expected_on']}")
        for row in engine.rows_due(
            actor, "milestone", "expected_on", today.isoformat(), state="expected", exclusive=True
        )
    ]


def expired_quotes(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding("expired-quotes", "rate_quote", row["id"], f"valid until {row['valid_until']}")
        for row in engine.rows_due(
            actor, "rate_quote", "valid_until", today.isoformat(), state="sent", exclusive=True
        )
    ]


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
    """Shipment references are unique-indexed, so duplicates cannot
    exist; the live risk is a shipment reference colliding with a
    booking reference, which confuses carrier paperwork."""
    booking_refs = {
        str(row["reference"])
        for row in engine.project(actor, "booking", ("reference",), {})
        if row.get("reference")
    }
    findings = []
    for ship in engine.project(actor, "shipment", ("id", "reference"), {}):
        reference = str(ship["reference"])
        if reference in booking_refs:
            findings.append(
                _finding(
                    "duplicate-shipment-references",
                    "shipment",
                    ship["id"],
                    f"reference {reference} also used by a booking",
                )
            )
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
    _marine_works,
    _materials,
    _agri,
    _minerals,
    _commodities,
    _commodities2,
    _fruit,
    _industrial,
    _bulk_cargo,
    _secure_cargo,
):
    REGISTRY.update(_module.REGISTRY)
