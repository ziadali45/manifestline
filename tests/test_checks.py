"""Reconciliation check outcomes: clean vs findings."""

from datetime import date

import pytest

from conftest import ACTOR, make, make_invoice, make_shipment
from manifestline import checks, services
from manifestline.engine import Engine
from manifestline.errors import DomainError

TODAY = date(2027, 1, 15)


def test_clean_database_has_no_findings(engine: Engine) -> None:
    assert checks.run_all(engine, ACTOR, today=TODAY) == []


def test_overdue_invoice_finding(engine: Engine) -> None:
    invoice = make_invoice(engine)
    services.issue_invoice(engine, ACTOR, invoice["id"])
    findings = checks.run_check(engine, ACTOR, "overdue-invoices", today=date(2027, 3, 1))
    assert [f["id"] for f in findings] == [invoice["id"]]
    assert checks.run_check(engine, ACTOR, "overdue-invoices", today=date(2027, 1, 1)) == []


def test_missed_milestone_and_stale_booking(engine: Engine) -> None:
    shipment = make_shipment(engine)
    engine.create(
        ACTOR,
        "milestone",
        {"shipment": shipment["id"], "kind": "departed", "expected_on": "2027-01-05"},
    )
    findings = checks.run_check(engine, ACTOR, "missed-milestones", today=TODAY)
    assert len(findings) == 1
    booking = make(engine, "booking", ready_on="2027-01-01")
    stale = checks.run_check(engine, ACTOR, "stale-bookings", today=TODAY)
    assert [f["id"] for f in stale] == [booking["id"]]


def test_shipments_without_documents(engine: Engine) -> None:
    shipment = make_shipment(engine)
    engine.transition(ACTOR, "shipment", shipment["id"], "in_transit")
    findings = checks.run_check(engine, ACTOR, "shipments-without-documents", today=TODAY)
    assert [f["id"] for f in findings] == [shipment["id"]]
    engine.create(
        ACTOR,
        "document",
        {"reference": "DOC-1", "shipment": shipment["id"], "doc_type": "bill_of_lading"},
    )
    assert checks.run_check(engine, ACTOR, "shipments-without-documents", today=TODAY) == []


def test_depth_checks(engine: Engine) -> None:
    booking = make(engine, "booking")
    engine.transition(ACTOR, "booking", booking["id"], "confirmed")
    findings = checks.run_check(engine, ACTOR, "bookings-without-shipment", today=TODAY)
    assert [f["id"] for f in findings] == [booking["id"]]
    shipment = make_shipment(engine, eta="2027-01-10")
    engine.transition(ACTOR, "shipment", shipment["id"], "in_transit")
    past = checks.run_check(engine, ACTOR, "shipments-past-eta", today=TODAY)
    assert [f["id"] for f in past] == [shipment["id"]]


def test_unknown_check_refused(engine: Engine) -> None:
    with pytest.raises(DomainError):
        checks.run_check(engine, ACTOR, "nope", today=TODAY)


def test_every_check_runs_on_empty_db(engine: Engine) -> None:
    for name in sorted(checks.REGISTRY):
        assert checks.run_check(engine, ACTOR, name, today=TODAY) == [], name


def test_credit_notes_exceed_invoice_total(engine: Engine) -> None:
    invoice = make_invoice(engine, total_cents=100_000)
    services.issue_invoice(engine, ACTOR, invoice["id"])  # derives total_cents
    note = make(engine, "credit_note", invoice=invoice["id"], amount_cents=60_000)
    engine.transition(ACTOR, "credit_note", note["id"], "issued")
    draft = make(engine, "credit_note", invoice=invoice["id"], amount_cents=90_000)
    assert draft["state"] == "draft"  # drafts never count toward the total
    assert checks.run_check(engine, ACTOR, "credit-notes-exceed-invoice", today=TODAY) == []
    second = make(engine, "credit_note", invoice=invoice["id"], amount_cents=50_000)
    engine.transition(ACTOR, "credit_note", second["id"], "issued")
    findings = checks.run_check(engine, ACTOR, "credit-notes-exceed-invoice", today=TODAY)
    assert [f["id"] for f in findings] == [invoice["id"]]
