"""Outcome tests for the tracking catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_milestone_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "milestone",
        {"kind": "booked", "expected_on": "2027-04-01", "reached_on": "2027-04-01"},
        invalid="expected",
        valid="reached",
    )


def test_tracking_event_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tracking_event",
        {
            "location": "location value",
            "event_on": "2027-04-01",
            "description": "description value",
        },
        invalid="corrected",
        valid="verified",
    )


def test_exception_case_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "exception_case",
        {"kind": "delay", "opened_on": "2027-04-01", "owner": "owner value", "cost_cents": 123400},
        invalid="open",
        valid="investigating",
    )


def test_arrival_notice_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "arrival_notice",
        {"sent_on": "2027-04-01", "eta": "2027-04-01"},
        invalid="acknowledged",
        valid="sent",
    )


def test_delivery_appointment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "delivery_appointment",
        {"appointment_on": "2027-04-01", "location": "location value", "contact": "contact value"},
        invalid="completed",
        valid="confirmed",
    )


def test_proof_of_delivery_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "proof_of_delivery",
        {"received_on": "2027-04-01", "signed_by": "signed_by value", "pieces": 7},
        invalid="disputed",
        valid="received",
    )


def test_delay_notice_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "delay_notice",
        {"reason": "reason value", "revised_eta": "2027-04-01", "sent_on": "2027-04-01"},
        invalid="acknowledged",
        valid="sent",
    )


def test_status_subscription_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "status_subscription",
        {"subscriber_email": "subscriber_email value", "channel": "email"},
        invalid="closed",
        valid="paused",
    )
