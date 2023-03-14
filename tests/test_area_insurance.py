"""Outcome tests for the insurance catalogue area."""


def test_insurance_policy_behaviour(behaviour) -> None:
    behaviour(
        "insurance_policy",
        "expired>active",
        number="INSURANCE_POLICY-D1",
        insurer="insurance_policy insurer",
        declared_cents=113700,
        premium_cents=113700,
        starts_on="2027-04-01",
        ends_on="2027-04-01",
    )


def test_insurance_claim_behaviour(behaviour) -> None:
    behaviour(
        "insurance_claim",
        "approved>assessed",
        reference="INSURANCE_CLAIM-D1",
        claimed_cents=127400,
        reported_on="2027-04-02",
        incident="insurance_claim incident",
    )


def test_claim_assessment_behaviour(behaviour) -> None:
    behaviour(
        "claim_assessment",
        "disputed>completed",
        assessed_cents=141100,
        assessor="claim_assessment assessor",
        assessed_on="2027-04-03",
    )


def test_surveyor_behaviour(behaviour) -> None:
    behaviour(
        "surveyor",
        "closed>suspended",
        code="SURVEYOR-D1",
        name="surveyor name",
        firm="surveyor firm",
        country="surveyor country",
        email="surveyor@example.com",
    )


def test_survey_report_behaviour(behaviour) -> None:
    behaviour(
        "survey_report",
        "superseded>issued",
        reference="SURVEY_REPORT-D1",
        issued_on="2027-04-05",
        findings="survey_report findings",
    )


def test_subrogation_behaviour(behaviour) -> None:
    behaviour(
        "subrogation",
        "recovered>pursuing",
        target_party="subrogation target_party",
        amount_cents=182200,
        recovered_cents=182200,
    )


def test_coverage_clause_behaviour(behaviour) -> None:
    behaviour(
        "coverage_clause",
        "active>retired",
        code="COVERAGE_CLAUSE-D1",
        title="coverage_clause title",
        wording="coverage_clause wording",
    )


def test_deductible_record_behaviour(behaviour) -> None:
    behaviour("deductible_record", "closed>waived", amount_cents=209600)
