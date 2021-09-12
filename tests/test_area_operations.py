"""Outcome tests for the operations catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_job_file_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "job_file")


def test_job_file_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "job_file")


def test_job_note_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "job_note")


def test_job_note_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "job_note")


def test_handover_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "handover")


def test_handover_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "handover")


def test_escalation_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "escalation")


def test_escalation_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "escalation")


def test_sla_breach_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "sla_breach")


def test_sla_breach_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "sla_breach")


def test_service_incident_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "service_incident")


def test_service_incident_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "service_incident")


def test_corrective_action_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "corrective_action")


def test_corrective_action_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "corrective_action")


def test_operations_review_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "operations_review")


def test_operations_review_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "operations_review")
