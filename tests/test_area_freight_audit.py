"""Outcome tests for the freight_audit catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_freight_audit import (
    audit_findings_mix,
    audit_recovery_position,
    audit_savings,
)


def test_audit_case_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "audit_case",
        {
            "reference": "AUD-2027-014",
            "scope": "ocean",
            "period_start": "2026-07-01",
            "period_end": "2026-12-31",
            "invoices_in_scope": 342,
            "potential_saving_cents": 1845000,
            "auditor": "M. Haddad",
        },
        invalid="findings_issued",
        valid="in_review",
        duplicate=True,
    )


def test_rate_discrepancy_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "rate_discrepancy",
        {
            "reference": "RD-881",
            "charge_kind": "bunker",
            "billed_cents": 412000,
            "contracted_cents": 365000,
            "variance_bp": 1288,
            "detected_on": "2027-01-12",
        },
        invalid="disputed",
        valid="confirmed",
        duplicate=True,
    )


def test_overcharge_claim_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "overcharge_claim",
        {
            "reference": "CLM-204",
            "claimed_cents": 47000,
            "filed_on": "2027-01-20",
            "response_due_on": "2027-02-19",
            "claim_basis": "contract_rate",
        },
        invalid="acknowledged",
        valid="filed",
        duplicate=True,
    )


def test_audit_saving_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "audit_saving",
        {
            "reference": "SAV-077",
            "saving_kind": "rate_correction",
            "amount_cents": 129000,
            "verified_on": "2027-02-02",
        },
        invalid="realised",
        valid="verified",
        duplicate=True,
    )


def test_carrier_invoice_check_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "carrier_invoice_check",
        {
            "reference": "CHK-5520",
            "checked_cents": 986400,
            "tolerance_bp": 50,
            "lines_checked": 18,
            "checked_on": "2027-01-15",
            "result": "overbilled",
        },
        invalid="matched",
        valid="checking",
        duplicate=True,
    )


def test_tariff_reference_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tariff_reference",
        {
            "code": "EGALY-DEHAM-BAF",
            "lane": "EGALY-DEHAM",
            "charge_kind": "bunker",
            "rate_cents": 18500,
            "effective_from": "2027-01-01",
            "effective_to": "2027-03-31",
            "currency": "USD",
        },
        invalid="superseded",
        valid="active",
        duplicate=True,
    )


def test_audit_rule_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "audit_rule",
        {
            "code": "RULE-BAF-2PCT",
            "rule_kind": "rate_match",
            "threshold_bp": 200,
            "max_variance_cents": 25000,
            "applies_to": "ocean",
        },
        invalid="suspended",
        valid="active",
        duplicate=True,
    )


def test_recovery_payment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "recovery_payment",
        {
            "reference": "REC-331",
            "amount_cents": 47000,
            "received_on": "2027-03-04",
            "method": "credit_note",
            "bank_reference": "CN-9917",
        },
        invalid="allocated",
        valid="received",
        duplicate=True,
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
