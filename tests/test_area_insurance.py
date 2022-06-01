"""Outcome tests for the insurance catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_insurance_policy_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "insurance_policy",
        {
            "number": "INSURANCE_POLICY-D1",
            "insurer": "insurer value",
            "declared_cents": 123400,
            "premium_cents": 123400,
            "starts_on": "2027-04-01",
            "ends_on": "2027-04-01",
        },
        invalid="expired",
        valid="active",
        duplicate=True,
    )


def test_insurance_claim_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "insurance_claim",
        {
            "reference": "INSURANCE_CLAIM-D1",
            "claimed_cents": 123400,
            "reported_on": "2027-04-01",
            "incident": "incident value",
        },
        invalid="approved",
        valid="assessed",
        duplicate=True,
    )


def test_claim_assessment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "claim_assessment",
        {"assessed_cents": 123400, "assessor": "assessor value", "assessed_on": "2027-04-01"},
        invalid="disputed",
        valid="completed",
    )


def test_surveyor_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "surveyor",
        {
            "code": "SURVEYOR-D1",
            "name": "name value",
            "firm": "firm value",
            "country": "country value",
            "email": "surveyor@example.com",
        },
        invalid="closed",
        valid="suspended",
        duplicate=True,
    )


def test_survey_report_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "survey_report",
        {"reference": "SURVEY_REPORT-D1", "issued_on": "2027-04-01", "findings": "findings value"},
        invalid="superseded",
        valid="issued",
        duplicate=True,
    )


def test_subrogation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "subrogation",
        {"target_party": "target_party value", "amount_cents": 123400, "recovered_cents": 123400},
        invalid="recovered",
        valid="pursuing",
    )


def test_coverage_clause_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "coverage_clause",
        {"code": "COVERAGE_CLAUSE-D1", "title": "title value", "wording": "wording value"},
        invalid="active",
        valid="retired",
        duplicate=True,
    )


def test_deductible_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine, "deductible_record", {"amount_cents": 123400}, invalid="closed", valid="waived"
    )
