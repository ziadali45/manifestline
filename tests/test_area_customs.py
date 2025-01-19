"""Outcome tests for the customs catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "customs_declaration",
        "accepted>submitted",
        {
            "reference": "CUSTOMS_DECLARATION-D1",
            "regime": "import",
            "submitted_on": "2027-04-01",
            "customs_value_cents": 113700,
        },
    ),
    (
        "declaration_line",
        "open>closed",
        {
            "tariff_code": "declaration_line tariff_code",
            "description": "declaration_line description",
            "quantity": 5,
            "value_cents": 127400,
            "duty_bp": 174,
        },
    ),
    (
        "tariff_code",
        "active>retired",
        {
            "code": "TARIFF_CODE-D1",
            "description": "tariff_code description",
            "duty_bp": 211,
            "vat_bp": 211,
            "requires_licence": True,
        },
    ),
    (
        "duty_assessment",
        "disputed>paid",
        {
            "duty_cents": 154800,
            "vat_cents": 154800,
            "assessed_on": "2027-04-04",
            "paid_on": "2027-04-04",
        },
    ),
    (
        "customs_exam",
        "cleared>in_progress",
        {
            "exam_type": "documentary",
            "ordered_on": "2027-04-05",
            "cleared_on": "2027-04-05",
            "cost_cents": 168500,
        },
    ),
    (
        "permit",
        "expired>granted",
        {
            "reference": "PERMIT-D1",
            "permit_type": "permit permit_type",
            "issued_on": "2027-04-06",
            "expires_on": "2027-04-06",
        },
    ),
    (
        "licence",
        "expired>granted",
        {
            "reference": "LICENCE-D1",
            "holder": "licence holder",
            "scope": "licence scope",
            "issued_on": "2027-04-07",
            "expires_on": "2027-04-07",
        },
    ),
    (
        "clearance_instruction",
        "acknowledged>sent",
        {"instruction": "clearance_instruction instruction", "due_on": "2027-04-08"},
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_customs_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
