"""Outcome tests for the quality catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_quality_audit_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "quality_audit")


def test_quality_audit_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "quality_audit")


def test_nonconformance_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "nonconformance")


def test_nonconformance_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "nonconformance")


def test_supplier_evaluation_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "supplier_evaluation")


def test_supplier_evaluation_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "supplier_evaluation")


def test_process_deviation_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "process_deviation")


def test_process_deviation_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "process_deviation")


def test_calibration_record_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "calibration_record")


def test_calibration_record_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "calibration_record")


def test_document_control_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "document_control")


def test_document_control_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "document_control")


def test_training_need_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "training_need")


def test_training_need_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "training_need")


def test_improvement_action_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "improvement_action")


def test_improvement_action_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "improvement_action")
