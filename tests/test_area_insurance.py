"""Outcome tests for the insurance catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_insurance_policy_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "insurance_policy")


def test_insurance_policy_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "insurance_policy")


def test_insurance_claim_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "insurance_claim")


def test_insurance_claim_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "insurance_claim")


def test_claim_assessment_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "claim_assessment")


def test_claim_assessment_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "claim_assessment")


def test_surveyor_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "surveyor")


def test_surveyor_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "surveyor")


def test_survey_report_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "survey_report")


def test_survey_report_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "survey_report")


def test_subrogation_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "subrogation")


def test_subrogation_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "subrogation")


def test_coverage_clause_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "coverage_clause")


def test_coverage_clause_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "coverage_clause")


def test_deductible_record_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "deductible_record")


def test_deductible_record_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "deductible_record")
