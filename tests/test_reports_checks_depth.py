"""Depth report/check outcomes for insurance, finance, emissions, pricing."""

from datetime import date

from conftest import ACTOR, make, make_shipment
from manifestline import checks, reports
from manifestline.engine import Engine

TODAY = date(2027, 1, 15)


def test_claims_and_policy_reports(engine: Engine) -> None:
    policy = make(engine, "insurance_policy", declared_cents=1_000_000, premium_cents=3_000)
    engine.transition(ACTOR, "insurance_policy", policy["id"], "active")
    engine.create(
        ACTOR,
        "insurance_claim",
        {"reference": "CLM-1", "insurance_policy": policy["id"], "claimed_cents": 400_000},
    )
    pipeline = reports.run_report(engine, ACTOR, "claims-pipeline", today=date(2027, 1, 15))
    assert pipeline["by_state"] == {"reported": 1}
    assert pipeline["claimed"] == "4000.00"
    book = reports.run_report(engine, ACTOR, "policy-book", today=date(2027, 1, 15))
    assert book["premium_rate_bp"] == 30


def test_trade_finance_and_emissions_reports(engine: Engine) -> None:
    make(engine, "letter_of_credit", amount_cents=500_000)
    book = reports.run_report(engine, ACTOR, "trade-finance-book", today=date(2027, 1, 15))
    assert book["lc_amount"] == "5000.00"
    shipment = make_shipment(engine)
    engine.create(
        ACTOR,
        "emission_record",
        {"shipment": shipment["id"], "co2_grams": 60_000_000, "method": "carrier"},
    )
    engine.create(
        ACTOR,
        "offset_purchase",
        {"reference": "OFF-1", "co2_grams": 10_000_000, "cost_cents": 5_000},
    )
    summary = reports.run_report(engine, ACTOR, "emissions-summary", today=date(2027, 1, 15))
    assert summary["total_co2_grams"] == 60_000_000
    assert summary["net_co2_grams"] == 50_000_000


def test_pricing_report(engine: Engine) -> None:
    make(engine, "surcharge", amount_cents=2_500)
    book = reports.run_report(engine, ACTOR, "pricing-book", today=date(2027, 1, 15))
    assert book["surcharge_total"] == "25.00"
    assert book["surcharges_by_state"] == {"draft": 1}


def test_depth_checks_findings(engine: Engine) -> None:
    policy = make(engine, "insurance_policy", ends_on="2026-12-31")
    engine.transition(ACTOR, "insurance_policy", policy["id"], "active")
    findings = checks.run_check(engine, ACTOR, "policies-expiring", today=TODAY)
    assert [f["id"] for f in findings] == [policy["id"]]
    claim = engine.create(
        ACTOR,
        "insurance_claim",
        {"reference": "CLM-9", "insurance_policy": policy["id"], "claimed_cents": 100_000},
    )
    unassessed = checks.run_check(engine, ACTOR, "claims-unassessed", today=TODAY)
    assert [f["id"] for f in unassessed] == [claim["id"]]
    loan = make(engine, "trade_loan", due_on="2027-01-01")
    for target in ("approved", "disbursed"):
        engine.transition(ACTOR, "trade_loan", loan["id"], target)
    overdue = checks.run_check(engine, ACTOR, "loans-overdue", today=TODAY)
    assert [f["id"] for f in overdue] == [loan["id"]]
