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
            "location": "tracking_event location",
            "event_on": "2027-04-02",
            "description": "tracking_event description",
        },
        invalid="corrected",
        valid="verified",
    )


def test_exception_case_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "exception_case",
        {
            "kind": "delay",
            "opened_on": "2027-04-03",
            "owner": "exception_case owner",
            "cost_cents": 141100,
        },
        invalid="open",
        valid="investigating",
    )


def test_arrival_notice_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "arrival_notice",
        {"sent_on": "2027-04-04", "eta": "2027-04-04"},
        invalid="acknowledged",
        valid="sent",
    )


def test_delivery_appointment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "delivery_appointment",
        {
            "appointment_on": "2027-04-05",
            "location": "delivery_appointment location",
            "contact": "delivery_appointment contact",
        },
        invalid="completed",
        valid="confirmed",
    )


def test_proof_of_delivery_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "proof_of_delivery",
        {"received_on": "2027-04-06", "signed_by": "proof_of_delivery signed_by", "pieces": 9},
        invalid="disputed",
        valid="received",
    )


def test_delay_notice_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "delay_notice",
        {"reason": "delay_notice reason", "revised_eta": "2027-04-07", "sent_on": "2027-04-07"},
        invalid="acknowledged",
        valid="sent",
    )


def test_status_subscription_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "status_subscription",
        {"subscriber_email": "status_subscription subscriber_email", "channel": "email"},
        invalid="closed",
        valid="paused",
    )
