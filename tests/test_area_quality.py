"""Outcome tests for the quality catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "quality_audit",
        "reported>in_progress",
        {
            "reference": "QUALITY_AUDIT-D1",
            "scope": "quality_audit scope",
            "auditor": "quality_audit auditor",
            "scheduled_on": "2027-04-01",
        },
    ),
    (
        "nonconformance",
        "corrected>investigating",
        {
            "reference": "NONCONFORMANCE-D1",
            "description": "nonconformance description",
            "severity": "low",
            "opened_on": "2027-04-02",
        },
    ),
    (
        "supplier_evaluation",
        "approved>scored",
        {
            "supplier_name": "supplier_evaluation supplier_name",
            "score_bp": 211,
            "evaluated_on": "2027-04-03",
            "evaluator": "supplier_evaluation evaluator",
        },
    ),
    (
        "process_deviation",
        "rejected>approved",
        {
            "process_name": "process_deviation process_name",
            "reason": "process_deviation reason",
            "expires_on": "2027-04-04",
        },
    ),
    (
        "calibration_record",
        "expired>calibrated",
        {
            "equipment_label": "calibration_record equipment_label",
            "calibrated_on": "2027-04-05",
            "expires_on": "2027-04-05",
        },
    ),
    (
        "document_control",
        "effective>approved",
        {
            "code": "DOCUMENT_CONTROL-D1",
            "title": "document_control title",
            "version_label": "document_control version_label",
            "effective_on": "2027-04-06",
        },
    ),
    (
        "training_need",
        "delivered>planned",
        {
            "team_name": "training_need team_name",
            "topic": "training_need topic",
            "due_on": "2027-04-07",
        },
    ),
    (
        "improvement_action",
        "done>in_progress",
        {
            "title": "improvement_action title",
            "owner": "improvement_action owner",
            "due_on": "2027-04-08",
            "saving_cents": 209600,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_quality_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
