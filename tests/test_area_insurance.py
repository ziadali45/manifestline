"""Outcome tests for the insurance catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "insurance_policy",
        "expired>active",
        {
            "number": "INSURANCE_POLICY-D1",
            "insurer": "insurance_policy insurer",
            "declared_cents": 113700,
            "premium_cents": 113700,
            "starts_on": "2027-04-01",
            "ends_on": "2027-04-01",
        },
    ),
    (
        "insurance_claim",
        "approved>assessed",
        {
            "reference": "INSURANCE_CLAIM-D1",
            "claimed_cents": 127400,
            "reported_on": "2027-04-02",
            "incident": "insurance_claim incident",
        },
    ),
    (
        "claim_assessment",
        "disputed>completed",
        {
            "assessed_cents": 141100,
            "assessor": "claim_assessment assessor",
            "assessed_on": "2027-04-03",
        },
    ),
    (
        "surveyor",
        "closed>suspended",
        {
            "code": "SURVEYOR-D1",
            "name": "surveyor name",
            "firm": "surveyor firm",
            "country": "surveyor country",
            "email": "surveyor@example.com",
        },
    ),
    (
        "survey_report",
        "superseded>issued",
        {
            "reference": "SURVEY_REPORT-D1",
            "issued_on": "2027-04-05",
            "findings": "survey_report findings",
        },
    ),
    (
        "subrogation",
        "recovered>pursuing",
        {
            "target_party": "subrogation target_party",
            "amount_cents": 182200,
            "recovered_cents": 182200,
        },
    ),
    (
        "coverage_clause",
        "active>retired",
        {
            "code": "COVERAGE_CLAUSE-D1",
            "title": "coverage_clause title",
            "wording": "coverage_clause wording",
        },
    ),
    ("deductible_record", "closed>waived", {"amount_cents": 209600}),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_insurance_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
