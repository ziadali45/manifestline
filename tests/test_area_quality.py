"""Outcome tests for the quality catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_quality_audit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "quality_audit",
        "reported",
        "in_progress",
        True,
        reference="QUALITY_AUDIT-D1",
        scope="quality_audit scope",
        auditor="quality_audit auditor",
        scheduled_on="2027-04-01",
    )


def test_nonconformance_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "nonconformance",
        "corrected",
        "investigating",
        True,
        reference="NONCONFORMANCE-D1",
        description="nonconformance description",
        severity="low",
        opened_on="2027-04-02",
    )


def test_supplier_evaluation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "supplier_evaluation",
        "approved",
        "scored",
        supplier_name="supplier_evaluation supplier_name",
        score_bp=211,
        evaluated_on="2027-04-03",
        evaluator="supplier_evaluation evaluator",
    )


def test_process_deviation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "process_deviation",
        "rejected",
        "approved",
        process_name="process_deviation process_name",
        reason="process_deviation reason",
        expires_on="2027-04-04",
    )


def test_calibration_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "calibration_record",
        "expired",
        "calibrated",
        equipment_label="calibration_record equipment_label",
        calibrated_on="2027-04-05",
        expires_on="2027-04-05",
    )


def test_document_control_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "document_control",
        "effective",
        "approved",
        True,
        code="DOCUMENT_CONTROL-D1",
        title="document_control title",
        version_label="document_control version_label",
        effective_on="2027-04-06",
    )


def test_training_need_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "training_need",
        "delivered",
        "planned",
        team_name="training_need team_name",
        topic="training_need topic",
        due_on="2027-04-07",
    )


def test_improvement_action_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "improvement_action",
        "done",
        "in_progress",
        title="improvement_action title",
        owner="improvement_action owner",
        due_on="2027-04-08",
        saving_cents=209600,
    )
