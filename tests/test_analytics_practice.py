"""Round-two analytics: exact modal, audit, onboarding, credit, lease."""

from conftest import ACTOR, make
from manifestline import analytics_practice
from manifestline.engine import Engine


def test_modal_mix(engine: Engine) -> None:
    make(engine, "reefer_booking", reference="RB-A1")
    make(engine, "air_waybill", number="157-A1")
    make(engine, "rail_consignment", reference="RC-A1")
    mix = analytics_practice.modal_mix(engine, ACTOR)
    assert mix["reefer_bookings"] == {"requested": 1}
    assert mix["air_waybills"] == {"issued": 1}
    assert mix["rail_consignments"] == {"booked": 1}
    assert mix["haulage_orders"] == {}


def test_audit_recovery_by_scope(engine: Engine) -> None:
    case = make(engine, "audit_case", reference="AUD-A1", scope="ocean", period_start="2027-01-01")
    make(
        engine,
        "rate_discrepancy",
        reference="RD-A1",
        audit_case=case["id"],
        billed_cents=412000,
        contracted_cents=380000,
    )
    make(
        engine,
        "rate_discrepancy",
        reference="RD-A2",
        audit_case=case["id"],
        billed_cents=100000,
        contracted_cents=90000,
    )
    rows = analytics_practice.audit_recovery_by_scope(engine, ACTOR)
    assert rows == [{"scope": "ocean", "discrepancies": 2, "overcharged_cents": 42000}]


def test_onboarding_funnel(engine: Engine) -> None:
    approved = make(engine, "onboarding_case", reference="OB-A1", country_code="EG")
    rejected = make(engine, "onboarding_case", reference="OB-A2", country_code="DE")
    make(engine, "onboarding_case", reference="OB-A3", country_code="EG")
    for target in ("documents_pending", "under_review", "approved"):
        engine.transition(ACTOR, "onboarding_case", approved["id"], target)
    for target in ("documents_pending", "under_review", "rejected"):
        engine.transition(ACTOR, "onboarding_case", rejected["id"], target)
    funnel = analytics_practice.onboarding_funnel(engine, ACTOR)
    assert funnel["decided"] == 2
    assert funnel["approval_rate_bp"] == 5000
    assert funnel["by_country"] == {"EG": 2, "DE": 1}


def test_credit_hold_exposure(engine: Engine) -> None:
    make(engine, "credit_hold", reference="CH-A1", reason="overdue_balance", held_cents=500000)
    released = make(engine, "credit_hold", reference="CH-A2", reason="dispute", held_cents=200000)
    engine.transition(ACTOR, "credit_hold", released["id"], "under_review")
    engine.transition(ACTOR, "credit_hold", released["id"], "released")
    exposure = analytics_practice.credit_hold_exposure(engine, ACTOR)
    assert exposure["held_total_cents"] == 500000
    assert exposure["held_by_reason_cents"] == {"overdue_balance": 500000}


def test_lease_portfolio(engine: Engine) -> None:
    lease = make(engine, "lease_agreement", reference="LS-A1", units=12, monthly_rate_cents=540000)
    engine.transition(ACTOR, "lease_agreement", lease["id"], "signed")
    engine.transition(ACTOR, "lease_agreement", lease["id"], "active")
    portfolio = analytics_practice.lease_portfolio(engine, ACTOR)
    assert portfolio["active_units"] == 12
    assert portfolio["active_monthly_cents"] == 540000
    assert portfolio["agreements_by_state"] == {"active": 1}
