"""Outcome tests for the staffing catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_staff_member_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "staff_member")


def test_staff_member_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "staff_member")


def test_team_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "team")


def test_team_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "team")


def test_role_grant_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "role_grant")


def test_role_grant_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "role_grant")


def test_training_record_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "training_record")


def test_training_record_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "training_record")


def test_absence_record_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "absence_record")


def test_absence_record_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "absence_record")


def test_performance_review_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "performance_review")


def test_performance_review_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "performance_review")


def test_delegation_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "delegation")


def test_delegation_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "delegation")


def test_on_call_rota_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "on_call_rota")


def test_on_call_rota_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "on_call_rota")
