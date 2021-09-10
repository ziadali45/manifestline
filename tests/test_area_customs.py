"""Outcome tests for the customs catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_customs_declaration_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "customs_declaration")


def test_customs_declaration_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "customs_declaration")


def test_declaration_line_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "declaration_line")


def test_declaration_line_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "declaration_line")


def test_tariff_code_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "tariff_code")


def test_tariff_code_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "tariff_code")


def test_duty_assessment_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "duty_assessment")


def test_duty_assessment_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "duty_assessment")


def test_customs_exam_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "customs_exam")


def test_customs_exam_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "customs_exam")


def test_permit_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "permit")


def test_permit_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "permit")


def test_licence_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "licence")


def test_licence_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "licence")


def test_clearance_instruction_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "clearance_instruction")


def test_clearance_instruction_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "clearance_instruction")
