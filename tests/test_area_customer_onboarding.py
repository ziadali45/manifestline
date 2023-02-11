"""Outcome tests for the customer_onboarding catalogue area."""

import pytest

from conftest import ACTOR, refuses
from manifestline import reports_customer_onboarding
from manifestline.engine import Engine
from manifestline.errors import DomainError


def _refused(engine: Engine, entity: str, record_id: str, target: str) -> None:
    with refuses("invalid_transition"):
        engine.transition(ACTOR, entity, record_id, target)


def test_onboarding_case_approved_after_documents(engine: Engine, seed) -> None:
    case = seed(
        "onboarding_case",
        reference="ONB-1",
        applicant_name="Nile Trading",
        applicant_kind="shipper",
        country_code="EG",
        expected_monthly_cents=900_000,
        risk_bp=1_200,
    )
    _refused(engine, "onboarding_case", case["id"], "approved")
    engine.transition(ACTOR, "onboarding_case", case["id"], "documents_pending")
    engine.transition(ACTOR, "onboarding_case", case["id"], "under_review")
    approved = engine.transition(ACTOR, "onboarding_case", case["id"], "approved")
    assert approved["expected_monthly_cents"] == 900_000
    with refuses("unique_violation"):
        seed("onboarding_case", reference="ONB-1")


def test_kyc_document_verified_then_expires(engine: Engine, seed) -> None:
    document = seed(
        "kyc_document",
        reference="KYC-1",
        doc_kind="trade_licence",
        issued_on="2026-06-01",
        expires_on="2027-06-01",
        pages_count=4,
        verification_cents=1_500,
    )
    _refused(engine, "kyc_document", document["id"], "verified")
    engine.transition(ACTOR, "kyc_document", document["id"], "received")
    engine.transition(ACTOR, "kyc_document", document["id"], "verified")
    expired = engine.transition(ACTOR, "kyc_document", document["id"], "expired")
    assert expired["doc_kind"] == "trade_licence"
    with pytest.raises(DomainError):
        seed("kyc_document", reference="KYC-1")


def test_beneficial_owner_pep_flag_and_majority_share(engine: Engine, seed) -> None:
    owner = seed(
        "beneficial_owner",
        code="BO-1",
        owner_name="Majority Owner",
        nationality_code="EG",
        ownership_bp=6_000,
        is_pep=True,
    )
    assert owner["is_pep"] == 1
    assert owner["ownership_bp"] > 5_000
    _refused(engine, "beneficial_owner", owner["id"], "verified")
    engine.transition(ACTOR, "beneficial_owner", owner["id"], "identity_checked")
    verified = engine.transition(ACTOR, "beneficial_owner", owner["id"], "verified")
    assert verified["state"] == "verified"
    with pytest.raises(DomainError):
        seed("beneficial_owner", code="BO-1")


def test_credit_assessment_approved_limit_then_expires(engine: Engine, seed) -> None:
    assessment = seed(
        "credit_assessment",
        reference="CRA-1",
        score_bp=7_800,
        recommended_limit_cents=2_500_000,
        bureau_name="Example Bureau",
    )
    _refused(engine, "credit_assessment", assessment["id"], "approved")
    engine.transition(ACTOR, "credit_assessment", assessment["id"], "scored")
    engine.transition(ACTOR, "credit_assessment", assessment["id"], "approved")
    expired = engine.transition(ACTOR, "credit_assessment", assessment["id"], "expired")
    assert expired["recommended_limit_cents"] == 2_500_000
    with pytest.raises(DomainError):
        seed("credit_assessment", reference="CRA-1")


def test_checklist_item_blocked_then_done(engine: Engine, seed) -> None:
    item = seed(
        "onboarding_checklist_item",
        reference="CHK-1",
        item_kind="bank_details",
        owner_name="Onboarding Desk",
        due_on="2027-02-01",
        estimated_minutes=45,
    )
    _refused(engine, "onboarding_checklist_item", item["id"], "done")
    engine.transition(ACTOR, "onboarding_checklist_item", item["id"], "blocked")
    engine.transition(ACTOR, "onboarding_checklist_item", item["id"], "in_progress")
    done = engine.transition(ACTOR, "onboarding_checklist_item", item["id"], "done")
    assert done["item_kind"] == "bank_details"
    with pytest.raises(DomainError):
        seed("onboarding_checklist_item", reference="CHK-1")


def test_sanctions_clearance_hit_confirmed_branch(engine: Engine, seed) -> None:
    clearance = seed(
        "sanctions_clearance",
        reference="SAN-1",
        screened_name="Nile Trading",
        list_kind="ofac",
        screened_on="2027-01-15",
        match_count=1,
        screening_cents=800,
    )
    _refused(engine, "sanctions_clearance", clearance["id"], "cleared")
    engine.transition(ACTOR, "sanctions_clearance", clearance["id"], "screened")
    hit = engine.transition(ACTOR, "sanctions_clearance", clearance["id"], "hit_confirmed")
    assert hit["match_count"] == 1
    with pytest.raises(DomainError):
        seed("sanctions_clearance", reference="SAN-1")


def test_account_activation_suspends_and_reactivates(engine: Engine, seed) -> None:
    activation = seed(
        "account_activation",
        code="ACT-1",
        currency="USD",
        credit_limit_cents=2_500_000,
        users_count=4,
    )
    _refused(engine, "account_activation", activation["id"], "suspended")
    engine.transition(ACTOR, "account_activation", activation["id"], "activated")
    engine.transition(ACTOR, "account_activation", activation["id"], "suspended")
    back = engine.transition(ACTOR, "account_activation", activation["id"], "activated")
    assert back["credit_limit_cents"] == 2_500_000
    with pytest.raises(DomainError):
        seed("account_activation", code="ACT-1")


def test_periodic_review_overdue_then_completed(engine: Engine, seed) -> None:
    review = seed(
        "periodic_review",
        reference="REV-1",
        review_kind="annual",
        due_on="2027-01-31",
        findings_count=2,
        review_cents=15_000,
    )
    _refused(engine, "periodic_review", review["id"], "completed")
    engine.transition(ACTOR, "periodic_review", review["id"], "overdue")
    engine.transition(ACTOR, "periodic_review", review["id"], "in_review")
    completed = engine.transition(ACTOR, "periodic_review", review["id"], "completed")
    assert completed["findings_count"] == 2
    with pytest.raises(DomainError):
        seed("periodic_review", reference="REV-1")


def test_onboarding_pipeline_report(engine: Engine, seed) -> None:
    approved = seed(
        "onboarding_case",
        applicant_kind="shipper",
        expected_monthly_cents=900_000,
    )
    seed("onboarding_case", applicant_kind="shipper", expected_monthly_cents=100_000)
    rejected = seed("onboarding_case", applicant_kind="trader", expected_monthly_cents=500_000)
    engine.transition(ACTOR, "onboarding_case", approved["id"], "under_review")
    engine.transition(ACTOR, "onboarding_case", approved["id"], "approved")
    engine.transition(ACTOR, "onboarding_case", rejected["id"], "under_review")
    engine.transition(ACTOR, "onboarding_case", rejected["id"], "rejected")
    result = reports_customer_onboarding.onboarding_pipeline(engine, ACTOR)
    assert result["cases_by_state"] == {"approved": 1, "opened": 1, "rejected": 1}
    assert result["expected_monthly_by_kind_cents"] == {"shipper": 1_000_000}
    assert result["expected_monthly_total"] == "10000.00"
    assert result["approval_rate_bp"] == 5_000


def test_onboarding_kyc_report(engine: Engine, seed) -> None:
    seed("kyc_document", doc_kind="trade_licence")
    seed("kyc_document", doc_kind="passport")
    cleared = seed("sanctions_clearance", list_kind="eu", match_count=0)
    hit = seed("sanctions_clearance", list_kind="ofac", match_count=2)
    for row, target in ((cleared, "cleared"), (hit, "hit_confirmed")):
        engine.transition(ACTOR, "sanctions_clearance", row["id"], "screened")
        engine.transition(ACTOR, "sanctions_clearance", row["id"], target)
    result = reports_customer_onboarding.onboarding_kyc(engine, ACTOR)
    assert result["documents_by_kind"] == {"trade_licence": 1, "passport": 1}
    assert result["clearances_by_state"] == {"cleared": 1, "hit_confirmed": 1}
    assert result["screened_match_count"] == 2


def test_onboarding_credit_report(engine: Engine, seed) -> None:
    approved = seed("credit_assessment", score_bp=7_800, recommended_limit_cents=2_500_000)
    seed("credit_assessment", score_bp=3_000, recommended_limit_cents=100_000)
    engine.transition(ACTOR, "credit_assessment", approved["id"], "scored")
    engine.transition(ACTOR, "credit_assessment", approved["id"], "approved")
    activation = seed("account_activation", currency="USD", credit_limit_cents=2_500_000)
    seed("account_activation", currency="EUR", credit_limit_cents=700_000)
    engine.transition(ACTOR, "account_activation", activation["id"], "activated")
    result = reports_customer_onboarding.onboarding_credit(engine, ACTOR)
    assert result["assessments_by_state"] == {"approved": 1, "requested": 1}
    assert result["approved_limit_cents"] == 2_500_000
    assert result["activated_limit_by_currency_cents"] == {"USD": 2_500_000}
