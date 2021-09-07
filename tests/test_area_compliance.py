"""Outcome tests for the compliance catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_screening_check_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "screening_check")


def test_screening_check_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "screening_check")


def test_sanction_hit_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "sanction_hit")


def test_sanction_hit_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "sanction_hit")


def test_restricted_party_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "restricted_party")


def test_restricted_party_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "restricted_party")


def test_export_control_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "export_control")


def test_export_control_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "export_control")


def test_dangerous_goods_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "dangerous_goods")


def test_dangerous_goods_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "dangerous_goods")


def test_dg_declaration_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "dg_declaration")


def test_dg_declaration_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "dg_declaration")


def test_compliance_case_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "compliance_case")


def test_compliance_case_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "compliance_case")


def test_compliance_finding_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "compliance_finding")


def test_compliance_finding_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "compliance_finding")
