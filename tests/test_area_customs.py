"""Outcome tests for the customs catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_customs_declaration_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "customs_declaration",
        {
            "reference": "CUSTOMS_DECLARATION-D1",
            "regime": "import",
            "submitted_on": "2027-04-01",
            "customs_value_cents": 113700,
        },
        invalid="accepted",
        valid="submitted",
        duplicate=True,
    )


def test_declaration_line_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "declaration_line",
        {
            "tariff_code": "declaration_line tariff_code",
            "description": "declaration_line description",
            "quantity": 5,
            "value_cents": 127400,
            "duty_bp": 174,
        },
        invalid="open",
        valid="closed",
    )


def test_tariff_code_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tariff_code",
        {
            "code": "TARIFF_CODE-D1",
            "description": "tariff_code description",
            "duty_bp": 211,
            "vat_bp": 211,
            "requires_licence": True,
        },
        invalid="active",
        valid="retired",
        duplicate=True,
    )


def test_duty_assessment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "duty_assessment",
        {
            "duty_cents": 154800,
            "vat_cents": 154800,
            "assessed_on": "2027-04-04",
            "paid_on": "2027-04-04",
        },
        invalid="disputed",
        valid="paid",
    )


def test_customs_exam_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "customs_exam",
        {
            "exam_type": "documentary",
            "ordered_on": "2027-04-05",
            "cleared_on": "2027-04-05",
            "cost_cents": 168500,
        },
        invalid="cleared",
        valid="in_progress",
    )


def test_permit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "permit",
        {
            "reference": "PERMIT-D1",
            "permit_type": "permit permit_type",
            "issued_on": "2027-04-06",
            "expires_on": "2027-04-06",
        },
        invalid="expired",
        valid="granted",
        duplicate=True,
    )


def test_licence_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "licence",
        {
            "reference": "LICENCE-D1",
            "holder": "licence holder",
            "scope": "licence scope",
            "issued_on": "2027-04-07",
            "expires_on": "2027-04-07",
        },
        invalid="expired",
        valid="granted",
        duplicate=True,
    )


def test_clearance_instruction_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "clearance_instruction",
        {"instruction": "clearance_instruction instruction", "due_on": "2027-04-08"},
        invalid="acknowledged",
        valid="sent",
    )
