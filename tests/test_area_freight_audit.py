"""Outcome tests for the freight audit catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline.engine import Engine
from manifestline.errors import DomainError
from manifestline.reports_freight_audit import (
    audit_findings_mix,
    audit_recovery_position,
    audit_savings,
)


def test_audit_case_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "audit_case",
        reference="AUD-2027-014",
        scope="ocean",
        period_start="2026-07-01",
        period_end="2026-12-31",
        invoices_in_scope=342,
        potential_saving_cents=1845000,
        auditor="M. Haddad",
    )
    assert row["state"] == "opened"
    assert row["reference"] == "AUD-2027-014"
    assert row["scope"] == "ocean"
    assert row["period_start"] == "2026-07-01"
    assert row["period_end"] == "2026-12-31"
    assert row["invoices_in_scope"] == 342
    assert row["potential_saving_cents"] == 1845000
    assert row["auditor"] == "M. Haddad"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "audit_case", row["id"], "findings_issued")
    moved = engine.transition(ACTOR, "audit_case", row["id"], "in_review")
    assert moved["state"] == "in_review"
    with pytest.raises(DomainError):
        make(
            engine,
            "audit_case",
            reference="AUD-2027-014",
            scope="ocean",
            period_start="2026-07-01",
            period_end="2026-12-31",
            invoices_in_scope=342,
            potential_saving_cents=1845000,
            auditor="M. Haddad",
        )


def test_rate_discrepancy_behaviour(engine: Engine) -> None:
    audit_case = make(engine, "audit_case")
    row = make(
        engine,
        "rate_discrepancy",
        reference="RD-881",
        audit_case=audit_case["id"],
        charge_kind="bunker",
        billed_cents=412000,
        contracted_cents=365000,
        variance_bp=1288,
        detected_on="2027-01-12",
    )
    assert row["state"] == "detected"
    assert row["reference"] == "RD-881"
    assert row["audit_case"] == audit_case["id"]
    assert row["charge_kind"] == "bunker"
    assert row["billed_cents"] == 412000
    assert row["contracted_cents"] == 365000
    assert row["variance_bp"] == 1288
    assert row["detected_on"] == "2027-01-12"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "rate_discrepancy", row["id"], "disputed")
    moved = engine.transition(ACTOR, "rate_discrepancy", row["id"], "confirmed")
    assert moved["state"] == "confirmed"
    with pytest.raises(DomainError):
        make(
            engine,
            "rate_discrepancy",
            reference="RD-881",
            audit_case=audit_case["id"],
            charge_kind="bunker",
            billed_cents=412000,
            contracted_cents=365000,
            variance_bp=1288,
            detected_on="2027-01-12",
        )


def test_overcharge_claim_behaviour(engine: Engine) -> None:
    rate_discrepancy = make(engine, "rate_discrepancy")
    row = make(
        engine,
        "overcharge_claim",
        reference="CLM-204",
        rate_discrepancy=rate_discrepancy["id"],
        claimed_cents=47000,
        filed_on="2027-01-20",
        response_due_on="2027-02-19",
        claim_basis="contract_rate",
    )
    assert row["state"] == "drafted"
    assert row["reference"] == "CLM-204"
    assert row["rate_discrepancy"] == rate_discrepancy["id"]
    assert row["claimed_cents"] == 47000
    assert row["filed_on"] == "2027-01-20"
    assert row["response_due_on"] == "2027-02-19"
    assert row["claim_basis"] == "contract_rate"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "overcharge_claim", row["id"], "acknowledged")
    moved = engine.transition(ACTOR, "overcharge_claim", row["id"], "filed")
    assert moved["state"] == "filed"
    with pytest.raises(DomainError):
        make(
            engine,
            "overcharge_claim",
            reference="CLM-204",
            rate_discrepancy=rate_discrepancy["id"],
            claimed_cents=47000,
            filed_on="2027-01-20",
            response_due_on="2027-02-19",
            claim_basis="contract_rate",
        )


def test_audit_saving_behaviour(engine: Engine) -> None:
    audit_case = make(engine, "audit_case")
    row = make(
        engine,
        "audit_saving",
        reference="SAV-077",
        audit_case=audit_case["id"],
        saving_kind="rate_correction",
        amount_cents=129000,
        verified_on="2027-02-02",
    )
    assert row["state"] == "identified"
    assert row["reference"] == "SAV-077"
    assert row["audit_case"] == audit_case["id"]
    assert row["saving_kind"] == "rate_correction"
    assert row["amount_cents"] == 129000
    assert row["verified_on"] == "2027-02-02"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "audit_saving", row["id"], "realised")
    moved = engine.transition(ACTOR, "audit_saving", row["id"], "verified")
    assert moved["state"] == "verified"
    with pytest.raises(DomainError):
        make(
            engine,
            "audit_saving",
            reference="SAV-077",
            audit_case=audit_case["id"],
            saving_kind="rate_correction",
            amount_cents=129000,
            verified_on="2027-02-02",
        )


def test_carrier_invoice_check_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "carrier_invoice_check",
        reference="CHK-5520",
        checked_cents=986400,
        tolerance_bp=50,
        lines_checked=18,
        checked_on="2027-01-15",
        result="overbilled",
    )
    assert row["state"] == "queued"
    assert row["reference"] == "CHK-5520"
    assert row["checked_cents"] == 986400
    assert row["tolerance_bp"] == 50
    assert row["lines_checked"] == 18
    assert row["checked_on"] == "2027-01-15"
    assert row["result"] == "overbilled"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "carrier_invoice_check", row["id"], "matched")
    moved = engine.transition(ACTOR, "carrier_invoice_check", row["id"], "checking")
    assert moved["state"] == "checking"
    with pytest.raises(DomainError):
        make(
            engine,
            "carrier_invoice_check",
            reference="CHK-5520",
            checked_cents=986400,
            tolerance_bp=50,
            lines_checked=18,
            checked_on="2027-01-15",
            result="overbilled",
        )


def test_tariff_reference_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "tariff_reference",
        code="EGALY-DEHAM-BAF",
        lane="EGALY-DEHAM",
        charge_kind="bunker",
        rate_cents=18500,
        effective_from="2027-01-01",
        effective_to="2027-03-31",
        currency="USD",
    )
    assert row["state"] == "draft"
    assert row["code"] == "EGALY-DEHAM-BAF"
    assert row["lane"] == "EGALY-DEHAM"
    assert row["charge_kind"] == "bunker"
    assert row["rate_cents"] == 18500
    assert row["effective_from"] == "2027-01-01"
    assert row["effective_to"] == "2027-03-31"
    assert row["currency"] == "USD"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "tariff_reference", row["id"], "superseded")
    moved = engine.transition(ACTOR, "tariff_reference", row["id"], "active")
    assert moved["state"] == "active"
    with pytest.raises(DomainError):
        make(
            engine,
            "tariff_reference",
            code="EGALY-DEHAM-BAF",
            lane="EGALY-DEHAM",
            charge_kind="bunker",
            rate_cents=18500,
            effective_from="2027-01-01",
            effective_to="2027-03-31",
            currency="USD",
        )


def test_audit_rule_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "audit_rule",
        code="RULE-BAF-2PCT",
        rule_kind="rate_match",
        threshold_bp=200,
        max_variance_cents=25000,
        applies_to="ocean",
    )
    assert row["state"] == "draft"
    assert row["code"] == "RULE-BAF-2PCT"
    assert row["rule_kind"] == "rate_match"
    assert row["threshold_bp"] == 200
    assert row["max_variance_cents"] == 25000
    assert row["applies_to"] == "ocean"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "audit_rule", row["id"], "suspended")
    moved = engine.transition(ACTOR, "audit_rule", row["id"], "active")
    assert moved["state"] == "active"
    with pytest.raises(DomainError):
        make(
            engine,
            "audit_rule",
            code="RULE-BAF-2PCT",
            rule_kind="rate_match",
            threshold_bp=200,
            max_variance_cents=25000,
            applies_to="ocean",
        )


def test_recovery_payment_behaviour(engine: Engine) -> None:
    overcharge_claim = make(engine, "overcharge_claim")
    row = make(
        engine,
        "recovery_payment",
        reference="REC-331",
        overcharge_claim=overcharge_claim["id"],
        amount_cents=47000,
        received_on="2027-03-04",
        method="credit_note",
        bank_reference="CN-9917",
    )
    assert row["state"] == "expected"
    assert row["reference"] == "REC-331"
    assert row["overcharge_claim"] == overcharge_claim["id"]
    assert row["amount_cents"] == 47000
    assert row["received_on"] == "2027-03-04"
    assert row["method"] == "credit_note"
    assert row["bank_reference"] == "CN-9917"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "recovery_payment", row["id"], "allocated")
    moved = engine.transition(ACTOR, "recovery_payment", row["id"], "received")
    assert moved["state"] == "received"
    with pytest.raises(DomainError):
        make(
            engine,
            "recovery_payment",
            reference="REC-331",
            overcharge_claim=overcharge_claim["id"],
            amount_cents=47000,
            received_on="2027-03-04",
            method="credit_note",
            bank_reference="CN-9917",
        )


def test_audit_recovery_position_report(engine: Engine) -> None:
    case = make(engine, "audit_case", scope="ocean")
    discrepancy = make(engine, "rate_discrepancy", audit_case=case["id"])
    settled = make(
        engine,
        "overcharge_claim",
        rate_discrepancy=discrepancy["id"],
        claimed_cents=47_000,
    )
    for target in ("filed", "acknowledged", "settled"):
        engine.transition(ACTOR, "overcharge_claim", settled["id"], target)
    make(
        engine,
        "overcharge_claim",
        rate_discrepancy=discrepancy["id"],
        claimed_cents=13_000,
    )
    make(engine, "recovery_payment", overcharge_claim=settled["id"], amount_cents=47_000)
    assert audit_recovery_position(engine, ACTOR) == {
        "claims_by_state_cents": {"settled": 47_000, "drafted": 13_000},
        "recovered_cents": 47_000,
        "recovery_payments_known": 1,
        "recovery_rate_bp": 7833,
    }


def test_audit_findings_mix_report(engine: Engine) -> None:
    case = make(engine, "audit_case")
    bunker = make(
        engine,
        "rate_discrepancy",
        audit_case=case["id"],
        charge_kind="bunker",
        billed_cents=412_000,
        contracted_cents=365_000,
    )
    engine.transition(ACTOR, "rate_discrepancy", bunker["id"], "confirmed")
    make(
        engine,
        "rate_discrepancy",
        audit_case=case["id"],
        charge_kind="terminal",
        billed_cents=80_000,
        contracted_cents=80_000,
    )
    assert audit_findings_mix(engine, ACTOR) == {
        "discrepancies_by_charge_kind": {"bunker": 1, "terminal": 1},
        "discrepancies_by_state": {"confirmed": 1, "detected": 1},
        "billed_vs_contracted_cents": {
            "billed_cents": 492_000,
            "contracted_cents": 445_000,
        },
    }


def test_audit_savings_report(engine: Engine) -> None:
    case = make(engine, "audit_case", scope="ocean")
    refund = make(
        engine,
        "audit_saving",
        audit_case=case["id"],
        saving_kind="refund",
        amount_cents=47_000,
    )
    for target in ("verified", "realised"):
        engine.transition(ACTOR, "audit_saving", refund["id"], target)
    make(
        engine,
        "audit_saving",
        audit_case=case["id"],
        saving_kind="rate_correction",
        amount_cents=129_000,
    )
    expired = make(
        engine,
        "audit_saving",
        audit_case=case["id"],
        saving_kind="waiver",
        amount_cents=5_000,
    )
    engine.transition(ACTOR, "audit_saving", expired["id"], "expired")
    assert audit_savings(engine, ACTOR) == {
        "savings_by_kind_cents": {"refund": 47_000, "rate_correction": 129_000},
        "cases_by_scope": {"ocean": 1},
    }
