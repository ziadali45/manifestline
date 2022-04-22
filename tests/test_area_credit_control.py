"""Outcome tests for the credit_control catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline import reports_credit_control
from manifestline.engine import Engine
from manifestline.errors import DomainError


def _refused(engine: Engine, entity: str, record_id: str, target: str) -> None:
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, entity, record_id, target)
    assert caught.value.code == "invalid_transition"


def test_credit_limit_review_applied_after_approval(engine: Engine) -> None:
    review = make(
        engine,
        "credit_limit_review",
        reference="CLR-1",
        current_limit_cents=1_000_000,
        proposed_limit_cents=1_500_000,
        utilisation_bp=8_200,
    )
    assert review["proposed_limit_cents"] > review["current_limit_cents"]
    _refused(engine, "credit_limit_review", review["id"], "applied")
    engine.transition(ACTOR, "credit_limit_review", review["id"], "analysed")
    engine.transition(ACTOR, "credit_limit_review", review["id"], "approved")
    applied = engine.transition(ACTOR, "credit_limit_review", review["id"], "applied")
    assert applied["utilisation_bp"] == 8_200
    with pytest.raises(DomainError) as caught:
        make(engine, "credit_limit_review", reference="CLR-1")
    assert caught.value.code == "unique_violation"


def test_dunning_letter_escalates_after_sending(engine: Engine) -> None:
    letter = make(
        engine,
        "dunning_letter",
        reference="DUN-1",
        stage="final_notice",
        amount_cents=340_000,
        sent_on="2027-02-01",
        due_on="2027-02-08",
    )
    _refused(engine, "dunning_letter", letter["id"], "escalated")
    engine.transition(ACTOR, "dunning_letter", letter["id"], "sent")
    escalated = engine.transition(ACTOR, "dunning_letter", letter["id"], "escalated")
    assert escalated["stage"] == "final_notice"
    with pytest.raises(DomainError):
        make(engine, "dunning_letter", reference="DUN-1")


def test_payment_promise_renegotiated_then_kept(engine: Engine) -> None:
    promise = make(
        engine,
        "payment_promise",
        reference="PRM-1",
        promised_cents=170_000,
        promised_on="2027-02-15",
        contact_name="Accounts Payable",
        instalments_count=2,
    )
    assert promise["promised_cents"] // promise["instalments_count"] == 85_000
    engine.transition(ACTOR, "payment_promise", promise["id"], "renegotiated")
    kept = engine.transition(ACTOR, "payment_promise", promise["id"], "kept")
    assert kept["state"] == "kept"
    _refused(engine, "payment_promise", promise["id"], "broken")
    with pytest.raises(DomainError):
        make(engine, "payment_promise", reference="PRM-1")


def test_credit_hold_escalates_then_releases(engine: Engine) -> None:
    hold = make(
        engine,
        "credit_hold",
        reference="CHD-1",
        reason="overdue_balance",
        held_cents=520_000,
        placed_on="2027-02-01",
        review_on="2027-02-15",
    )
    _refused(engine, "credit_hold", hold["id"], "escalated")
    engine.transition(ACTOR, "credit_hold", hold["id"], "under_review")
    engine.transition(ACTOR, "credit_hold", hold["id"], "escalated")
    released = engine.transition(ACTOR, "credit_hold", hold["id"], "released")
    assert released["held_cents"] == 520_000
    with pytest.raises(DomainError):
        make(engine, "credit_hold", reference="CHD-1")


def test_collection_case_legal_action_settles(engine: Engine) -> None:
    case = make(
        engine,
        "collection_case",
        reference="COL-1",
        claim_cents=800_000,
        recovered_cents=650_000,
        agency_name="Recovery Partners",
    )
    _refused(engine, "collection_case", case["id"], "settled")
    engine.transition(ACTOR, "collection_case", case["id"], "legal_action")
    settled = engine.transition(ACTOR, "collection_case", case["id"], "settled")
    assert settled["recovered_cents"] < settled["claim_cents"]
    with pytest.raises(DomainError):
        make(engine, "collection_case", reference="COL-1")


def test_bad_debt_provision_posted_then_released(engine: Engine) -> None:
    provision = make(
        engine,
        "bad_debt_provision",
        reference="BDP-1",
        provision_bp=4_000,
        amount_cents=320_000,
        period_label="2027-Q1",
    )
    _refused(engine, "bad_debt_provision", provision["id"], "posted")
    engine.transition(ACTOR, "bad_debt_provision", provision["id"], "approved")
    engine.transition(ACTOR, "bad_debt_provision", provision["id"], "posted")
    released = engine.transition(ACTOR, "bad_debt_provision", provision["id"], "released")
    assert released["period_label"] == "2027-Q1"
    with pytest.raises(DomainError):
        make(engine, "bad_debt_provision", reference="BDP-1")


def test_credit_insurance_limit_active_then_expires(engine: Engine) -> None:
    limit = make(
        engine,
        "credit_insurance_limit",
        code="CIL-1",
        insurer_name="Example Insurer",
        insured_limit_cents=5_000_000,
        premium_cents=75_000,
        cover_bp=9_000,
        valid_until="2027-12-31",
    )
    _refused(engine, "credit_insurance_limit", limit["id"], "active")
    engine.transition(ACTOR, "credit_insurance_limit", limit["id"], "approved")
    engine.transition(ACTOR, "credit_insurance_limit", limit["id"], "active")
    expired = engine.transition(ACTOR, "credit_insurance_limit", limit["id"], "expired")
    assert expired["cover_bp"] == 9_000
    with pytest.raises(DomainError):
        make(engine, "credit_insurance_limit", code="CIL-1")


def test_payment_behaviour_watchlist_improves(engine: Engine) -> None:
    behaviour = make(
        engine,
        "payment_behaviour",
        code="PB-2027-01",
        period_label="2027-01",
        invoices_count=20,
        paid_on_time_count=11,
        average_days_late=9,
        on_time_bp=5_500,
    )
    assert behaviour["paid_on_time_count"] * 10_000 // behaviour["invoices_count"] == 5_500
    _refused(engine, "payment_behaviour", behaviour["id"], "watchlisted")
    engine.transition(ACTOR, "payment_behaviour", behaviour["id"], "scored")
    engine.transition(ACTOR, "payment_behaviour", behaviour["id"], "watchlisted")
    improved = engine.transition(ACTOR, "payment_behaviour", behaviour["id"], "improved")
    assert improved["average_days_late"] == 9
    with pytest.raises(DomainError):
        make(engine, "payment_behaviour", code="PB-2027-01")


def test_credit_exposure_report(engine: Engine) -> None:
    make(engine, "credit_hold", reason="overdue_balance", held_cents=520_000)
    released = make(engine, "credit_hold", reason="dispute", held_cents=100_000)
    engine.transition(ACTOR, "credit_hold", released["id"], "released")
    limit = make(engine, "credit_insurance_limit", insured_limit_cents=5_000_000)
    make(engine, "credit_insurance_limit", insured_limit_cents=1_000_000)
    engine.transition(ACTOR, "credit_insurance_limit", limit["id"], "approved")
    engine.transition(ACTOR, "credit_insurance_limit", limit["id"], "active")
    result = reports_credit_control.credit_exposure(engine, ACTOR)
    assert result["holds_by_reason"] == {"overdue_balance": 1, "dispute": 1}
    assert result["held_by_reason_cents"] == {"overdue_balance": 520_000}
    assert result["held_total"] == "5200.00"
    assert result["insured_limit_cents"] == 5_000_000


def test_dunning_outcomes_report(engine: Engine) -> None:
    sent = make(engine, "dunning_letter", stage="reminder", amount_cents=50_000)
    make(engine, "dunning_letter", stage="final_notice", amount_cents=340_000)
    engine.transition(ACTOR, "dunning_letter", sent["id"], "sent")
    kept = make(engine, "payment_promise", promised_cents=170_000)
    broken = make(engine, "payment_promise", promised_cents=90_000)
    engine.transition(ACTOR, "payment_promise", kept["id"], "kept")
    engine.transition(ACTOR, "payment_promise", broken["id"], "broken")
    result = reports_credit_control.dunning_outcomes(engine, ACTOR)
    assert result["letters_by_stage"] == {"reminder": 1, "final_notice": 1}
    assert result["chased_by_stage_cents"] == {"reminder": 50_000}
    assert result["kept_cents"] == 170_000
    assert result["kept_rate_bp"] == 5_000


def test_collections_position_report(engine: Engine) -> None:
    negotiating = make(engine, "collection_case", claim_cents=800_000, recovered_cents=200_000)
    settled = make(engine, "collection_case", claim_cents=200_000, recovered_cents=200_000)
    make(engine, "collection_case", claim_cents=999_000, recovered_cents=0)
    engine.transition(ACTOR, "collection_case", negotiating["id"], "negotiating")
    engine.transition(ACTOR, "collection_case", settled["id"], "negotiating")
    engine.transition(ACTOR, "collection_case", settled["id"], "settled")
    make(engine, "bad_debt_provision", amount_cents=320_000)
    result = reports_credit_control.collections_position(engine, ACTOR)
    assert result["cases_by_state"] == {"negotiating": 1, "settled": 1, "opened": 1}
    assert result["claim_cents"] == 1_000_000
    assert result["recovered_cents"] == 400_000
    assert result["recovery_rate_bp"] == 4_000
    assert result["provision_cents"] == 320_000
    assert result["provision_known"] == 1
