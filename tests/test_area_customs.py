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
            "customs_value_cents": 123400,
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
            "tariff_code": "tariff_code value",
            "description": "description value",
            "quantity": 7,
            "value_cents": 123400,
            "duty_bp": 250,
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
            "description": "description value",
            "duty_bp": 250,
            "vat_bp": 250,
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
            "duty_cents": 123400,
            "vat_cents": 123400,
            "assessed_on": "2027-04-01",
            "paid_on": "2027-04-01",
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
            "ordered_on": "2027-04-01",
            "cleared_on": "2027-04-01",
            "cost_cents": 123400,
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
            "permit_type": "permit_type value",
            "issued_on": "2027-04-01",
            "expires_on": "2027-04-01",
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
            "holder": "holder value",
            "scope": "scope value",
            "issued_on": "2027-04-01",
            "expires_on": "2027-04-01",
        },
        invalid="expired",
        valid="granted",
        duplicate=True,
    )


def test_clearance_instruction_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "clearance_instruction",
        {"instruction": "instruction value", "due_on": "2027-04-01"},
        invalid="acknowledged",
        valid="sent",
    )
