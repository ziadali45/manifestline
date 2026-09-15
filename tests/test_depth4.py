"""Depth reports, checks and calculators: exact outcomes."""

from __future__ import annotations

from datetime import date

from conftest import ACTOR, make, make_invoice, make_shipment
from manifestline import calculators, checks, reports, services
from manifestline.engine import Engine


def test_detention_and_lane_books(engine: Engine) -> None:
    shipment = make_shipment(engine, eta="2027-01-01")
    container = make(engine, "container", shipment=shipment["id"], number="MSKU0000001")
    for target in ("loaded", "in_transit", "discharged"):
        engine.transition(ACTOR, "container", container["id"], target)
    book = reports.run_report(engine, ACTOR, "detention-book", today=date(2027, 1, 15))
    assert book["containers_by_state"] == {"discharged": 1}
    lane = reports.run_report(engine, ACTOR, "lane-book", today=date(2027, 1, 15))
    assert lane["lane_count"] == 1
    assert lane["lanes"][0]["origin"] == "EGALY"


def test_dunning_book_and_final_notice_check(engine: Engine) -> None:
    invoice = make_invoice(engine)
    services.issue_invoice(engine, ACTOR, invoice["id"])
    book = reports.run_report(engine, ACTOR, "dunning-book", today=date(2027, 1, 15))
    assert book["invoices_by_state"] == {"issued": 1}
    findings = checks.run_check(engine, ACTOR, "invoices-final-notice", today=date(2027, 3, 20))
    assert len(findings) == 1
    assert findings[0]["entity"] == "invoice"
    early = checks.run_check(engine, ACTOR, "invoices-final-notice", today=date(2027, 2, 10))
    assert early == []


def test_milestone_and_declaration_checks(engine: Engine) -> None:
    shipment = make_shipment(engine)
    milestone = make(engine, "milestone", shipment=shipment["id"], kind="arrived")
    engine.transition(ACTOR, "milestone", milestone["id"], "missed")
    findings = checks.run_check(engine, ACTOR, "milestones-missed", today=date(2027, 1, 15))
    assert [item["id"] for item in findings] == [milestone["id"]]
    book = reports.run_report(engine, ACTOR, "milestone-book", today=date(2027, 1, 15))
    assert book["by_state"] == {"missed": 1}


def test_consolidation_past_close_check(engine: Engine) -> None:
    consolidation = make(engine, "consolidation", closes_on="2027-01-01")
    findings = checks.run_check(engine, ACTOR, "consolidations-stale", today=date(2027, 1, 15))
    assert [item["id"] for item in findings] == [consolidation["id"]]


def test_depth_calculators_exact() -> None:
    assert (
        calculators.run("demurrage-tiered", {"days_used": 10, "free_days": 7, "containers": 2})
        == 45_000
    )
    assert (
        calculators.run(
            "landed-cost-duty",
            {"value_cents": 1_000_000, "duty_bp": 500, "freight_cents": 25_000},
        )
        == 1_075_000
    )
    assert (
        calculators.run(
            "late-interest",
            {"outstanding_cents": 365_000, "annual_bp": 1_000, "days_overdue": 73},
        )
        == 7_300
    )
    assert (
        calculators.run("storage", {"pallets": 10, "days": 30, "rate_cents_per_day": 150}) == 45_000
    )
