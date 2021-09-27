"""Outcome tests for the tracking catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_milestone_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "milestone")


def test_milestone_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "milestone")


def test_tracking_event_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "tracking_event")


def test_tracking_event_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "tracking_event")


def test_exception_case_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "exception_case")


def test_exception_case_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "exception_case")


def test_arrival_notice_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "arrival_notice")


def test_arrival_notice_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "arrival_notice")


def test_delivery_appointment_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "delivery_appointment")


def test_delivery_appointment_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "delivery_appointment")


def test_proof_of_delivery_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "proof_of_delivery")


def test_proof_of_delivery_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "proof_of_delivery")


def test_delay_notice_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "delay_notice")


def test_delay_notice_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "delay_notice")


def test_status_subscription_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "status_subscription")


def test_status_subscription_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "status_subscription")
