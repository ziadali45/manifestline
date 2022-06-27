"""Outcome tests for the operations catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_job_file_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "job_file",
        {"reference": "JOB_FILE-D1", "owner": "job_file owner", "opened_on": "2027-04-01"},
        invalid="closed",
        valid="in_progress",
        duplicate=True,
    )


def test_job_note_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "job_note",
        {"author": "job_note author", "body": "job_note body", "noted_on": "2027-04-02"},
        invalid="open",
        valid="closed",
    )


def test_handover_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "handover",
        {"from_user": "handover from_user", "to_user": "handover to_user", "due_on": "2027-04-03"},
        invalid="accepted",
        valid="sent",
    )


def test_escalation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "escalation",
        {
            "subject": "escalation subject",
            "severity": "low",
            "owner": "escalation owner",
            "opened_on": "2027-04-04",
        },
        invalid="resolved",
        valid="acknowledged",
    )


def test_sla_breach_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "sla_breach",
        {"sla_name": "sla_breach sla_name", "breached_on": "2027-04-05", "credit_cents": 168500},
        invalid="credited",
        valid="explained",
    )


def test_service_incident_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "service_incident",
        {
            "title": "service_incident title",
            "severity": "low",
            "opened_on": "2027-04-06",
            "owner": "service_incident owner",
        },
        invalid="resolved",
        valid="investigating",
    )


def test_corrective_action_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "corrective_action",
        {
            "action": "corrective_action action",
            "owner": "corrective_action owner",
            "due_on": "2027-04-07",
        },
        invalid="done",
        valid="in_progress",
    )


def test_operations_review_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "operations_review",
        {
            "period_label": "operations_review period_label",
            "held_on": "2027-04-08",
            "chair": "operations_review chair",
            "decisions": "operations_review decisions",
        },
        invalid="actions_open",
        valid="held",
    )
