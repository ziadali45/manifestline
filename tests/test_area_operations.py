"""Outcome tests for the operations catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "job_file",
        "closed>in_progress",
        {"reference": "JOB_FILE-D1", "owner": "job_file owner", "opened_on": "2027-04-01"},
    ),
    (
        "job_note",
        "open>closed",
        {"author": "job_note author", "body": "job_note body", "noted_on": "2027-04-02"},
    ),
    (
        "handover",
        "accepted>sent",
        {"from_user": "handover from_user", "to_user": "handover to_user", "due_on": "2027-04-03"},
    ),
    (
        "escalation",
        "resolved>acknowledged",
        {
            "subject": "escalation subject",
            "severity": "low",
            "owner": "escalation owner",
            "opened_on": "2027-04-04",
        },
    ),
    (
        "sla_breach",
        "credited>explained",
        {"sla_name": "sla_breach sla_name", "breached_on": "2027-04-05", "credit_cents": 168500},
    ),
    (
        "service_incident",
        "resolved>investigating",
        {
            "title": "service_incident title",
            "severity": "low",
            "opened_on": "2027-04-06",
            "owner": "service_incident owner",
        },
    ),
    (
        "corrective_action",
        "done>in_progress",
        {
            "action": "corrective_action action",
            "owner": "corrective_action owner",
            "due_on": "2027-04-07",
        },
    ),
    (
        "operations_review",
        "actions_open>held",
        {
            "period_label": "operations_review period_label",
            "held_on": "2027-04-08",
            "chair": "operations_review chair",
            "decisions": "operations_review decisions",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_operations_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
