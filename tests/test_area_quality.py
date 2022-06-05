"""Outcome tests for the quality catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_quality_audit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "quality_audit",
        {
            "reference": "QUALITY_AUDIT-D1",
            "scope": "scope value",
            "auditor": "auditor value",
            "scheduled_on": "2027-04-01",
        },
        invalid="reported",
        valid="in_progress",
        duplicate=True,
    )


def test_nonconformance_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "nonconformance",
        {
            "reference": "NONCONFORMANCE-D1",
            "description": "description value",
            "severity": "low",
            "opened_on": "2027-04-01",
        },
        invalid="corrected",
        valid="investigating",
        duplicate=True,
    )


def test_supplier_evaluation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "supplier_evaluation",
        {
            "supplier_name": "supplier_name value",
            "score_bp": 250,
            "evaluated_on": "2027-04-01",
            "evaluator": "evaluator value",
        },
        invalid="approved",
        valid="scored",
    )


def test_process_deviation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "process_deviation",
        {
            "process_name": "process_name value",
            "reason": "reason value",
            "expires_on": "2027-04-01",
        },
        invalid="rejected",
        valid="approved",
    )


def test_calibration_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "calibration_record",
        {
            "equipment_label": "equipment_label value",
            "calibrated_on": "2027-04-01",
            "expires_on": "2027-04-01",
        },
        invalid="expired",
        valid="calibrated",
    )


def test_document_control_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "document_control",
        {
            "code": "DOCUMENT_CONTROL-D1",
            "title": "title value",
            "version_label": "version_label value",
            "effective_on": "2027-04-01",
        },
        invalid="effective",
        valid="approved",
        duplicate=True,
    )


def test_training_need_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "training_need",
        {"team_name": "team_name value", "topic": "topic value", "due_on": "2027-04-01"},
        invalid="delivered",
        valid="planned",
    )


def test_improvement_action_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "improvement_action",
        {
            "title": "title value",
            "owner": "owner value",
            "due_on": "2027-04-01",
            "saving_cents": 123400,
        },
        invalid="done",
        valid="in_progress",
    )
