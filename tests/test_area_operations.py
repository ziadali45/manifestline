"""Outcome tests for the operations catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_job_file_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "job_file",
        {"reference": "JOB_FILE-D1", "owner": "owner value", "opened_on": "2027-04-01"},
        invalid="closed",
        valid="in_progress",
        duplicate=True,
    )


def test_job_note_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "job_note",
        {"author": "author value", "body": "body value", "noted_on": "2027-04-01"},
        invalid="open",
        valid="closed",
    )


def test_handover_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "handover",
        {"from_user": "from_user value", "to_user": "to_user value", "due_on": "2027-04-01"},
        invalid="accepted",
        valid="sent",
    )


def test_escalation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "escalation",
        {
            "subject": "subject value",
            "severity": "low",
            "owner": "owner value",
            "opened_on": "2027-04-01",
        },
        invalid="resolved",
        valid="acknowledged",
    )


def test_sla_breach_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "sla_breach",
        {"sla_name": "sla_name value", "breached_on": "2027-04-01", "credit_cents": 123400},
        invalid="credited",
        valid="explained",
    )


def test_service_incident_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "service_incident",
        {
            "title": "title value",
            "severity": "low",
            "opened_on": "2027-04-01",
            "owner": "owner value",
        },
        invalid="resolved",
        valid="investigating",
    )


def test_corrective_action_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "corrective_action",
        {"action": "action value", "owner": "owner value", "due_on": "2027-04-01"},
        invalid="done",
        valid="in_progress",
    )


def test_operations_review_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "operations_review",
        {
            "period_label": "period_label value",
            "held_on": "2027-04-01",
            "chair": "chair value",
            "decisions": "decisions value",
        },
        invalid="actions_open",
        valid="held",
    )
