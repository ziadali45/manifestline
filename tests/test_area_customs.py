"""Outcome tests for the customs catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_customs_declaration_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "customs_declaration",
        "accepted",
        "submitted",
        True,
        reference="CUSTOMS_DECLARATION-D1",
        regime="import",
        submitted_on="2027-04-01",
        customs_value_cents=113700,
    )


def test_declaration_line_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "declaration_line",
        "open",
        "closed",
        tariff_code="declaration_line tariff_code",
        description="declaration_line description",
        quantity=5,
        value_cents=127400,
        duty_bp=174,
    )


def test_tariff_code_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tariff_code",
        "active",
        "retired",
        True,
        code="TARIFF_CODE-D1",
        description="tariff_code description",
        duty_bp=211,
        vat_bp=211,
        requires_licence=True,
    )


def test_duty_assessment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "duty_assessment",
        "disputed",
        "paid",
        duty_cents=154800,
        vat_cents=154800,
        assessed_on="2027-04-04",
        paid_on="2027-04-04",
    )


def test_customs_exam_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "customs_exam",
        "cleared",
        "in_progress",
        exam_type="documentary",
        ordered_on="2027-04-05",
        cleared_on="2027-04-05",
        cost_cents=168500,
    )


def test_permit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "permit",
        "expired",
        "granted",
        True,
        reference="PERMIT-D1",
        permit_type="permit permit_type",
        issued_on="2027-04-06",
        expires_on="2027-04-06",
    )


def test_licence_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "licence",
        "expired",
        "granted",
        True,
        reference="LICENCE-D1",
        holder="licence holder",
        scope="licence scope",
        issued_on="2027-04-07",
        expires_on="2027-04-07",
    )


def test_clearance_instruction_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "clearance_instruction",
        "acknowledged",
        "sent",
        instruction="clearance_instruction instruction",
        due_on="2027-04-08",
    )
