"""Round-two services: exact cross-record positions."""

from datetime import date

from conftest import ACTOR, make, make_invoice
from manifestline import services, services_practice
from manifestline.engine import Engine


def test_reefer_excursion_position(engine: Engine) -> None:
    booking = make(engine, "reefer_booking", reference="RB-S1", commodity="citrus")
    make(
        engine,
        "temperature_log",
        reefer_booking=booking["id"],
        recorded_on="2027-03-02",
        supply_celsius="4.2",
        deviation_tenths=6,
    )
    flagged = make(
        engine,
        "temperature_log",
        reefer_booking=booking["id"],
        recorded_on="2027-03-03",
        supply_celsius="6.0",
        deviation_tenths=21,
    )
    engine.transition(ACTOR, "temperature_log", flagged["id"], "flagged")
    make(
        engine,
        "cold_chain_breach",
        reefer_booking=booking["id"],
        reference="CCB-S1",
        cargo_value_cents=1250000,
    )
    position = services_practice.reefer_excursion_position(engine, ACTOR, booking["id"])
    assert position["logs"] == 2
    assert position["flagged_logs"] == 1
    assert position["max_deviation_tenths"] == 21
    assert position["open_breaches"] == 1
    assert position["cargo_at_risk_cents"] == 1250000


def test_audit_recovery_position(engine: Engine) -> None:
    case = make(engine, "audit_case", reference="AUD-S1", period_start="2027-01-01")
    discrepancy = make(
        engine,
        "rate_discrepancy",
        reference="RD-S1",
        audit_case=case["id"],
        billed_cents=412000,
        contracted_cents=380000,
    )
    claim = make(
        engine,
        "overcharge_claim",
        reference="OC-S1",
        rate_discrepancy=discrepancy["id"],
        claimed_cents=24000,
    )
    for target in ("filed", "acknowledged", "settled"):
        engine.transition(ACTOR, "overcharge_claim", claim["id"], target)
    position = services_practice.audit_recovery_position(engine, ACTOR, case["id"])
    assert position["overcharged_cents"] == 32000
    assert position["recovered_cents"] == 24000
    assert position["recovery_bp"] == 7500


def test_onboarding_readiness(engine: Engine) -> None:
    case = make(engine, "onboarding_case", reference="OB-S1", opened_on="2027-03-01")
    item = make(engine, "onboarding_checklist_item", reference="CI-S1", onboarding_case=case["id"])
    document = make(engine, "kyc_document", reference="KYC-S1", onboarding_case=case["id"])
    position = services_practice.onboarding_readiness(engine, ACTOR, case["id"])
    assert position["ready"] is False
    assert position["readiness_bp"] == 0
    engine.transition(ACTOR, "onboarding_checklist_item", item["id"], "in_progress")
    engine.transition(ACTOR, "onboarding_checklist_item", item["id"], "done")
    engine.transition(ACTOR, "kyc_document", document["id"], "received")
    engine.transition(ACTOR, "kyc_document", document["id"], "verified")
    position = services_practice.onboarding_readiness(engine, ACTOR, case["id"])
    assert position["ready"] is True
    assert position["readiness_bp"] == 10000


def test_credit_exposure_position(engine: Engine) -> None:
    invoice = make_invoice(engine, total_cents=240000)
    account_id = str(invoice["client_account"])
    services.issue_invoice(engine, ACTOR, invoice["id"])
    make(
        engine,
        "credit_hold",
        reference="CH-S1",
        client_account=account_id,
        held_cents=900000,
        review_on="2027-03-01",
    )
    position = services_practice.credit_exposure_position(
        engine, ACTOR, account_id, today=date(2027, 3, 15)
    )
    assert position["outstanding_cents"] == 240000
    assert position["active_holds"] == 1
    assert position["held_cents"] == 900000
    assert position["overdue_reviews"] == 1
