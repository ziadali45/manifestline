"""Outcome tests for the tracking catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_milestone_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "milestone",
        "expected",
        "reached",
        kind="booked",
        expected_on="2027-04-01",
        reached_on="2027-04-01",
    )


def test_tracking_event_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tracking_event",
        "corrected",
        "verified",
        location="tracking_event location",
        event_on="2027-04-02",
        description="tracking_event description",
    )


def test_exception_case_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "exception_case",
        "open",
        "investigating",
        kind="delay",
        opened_on="2027-04-03",
        owner="exception_case owner",
        cost_cents=141100,
    )


def test_arrival_notice_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine, "arrival_notice", "acknowledged", "sent", sent_on="2027-04-04", eta="2027-04-04"
    )


def test_delivery_appointment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "delivery_appointment",
        "completed",
        "confirmed",
        appointment_on="2027-04-05",
        location="delivery_appointment location",
        contact="delivery_appointment contact",
    )


def test_proof_of_delivery_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "proof_of_delivery",
        "disputed",
        "received",
        received_on="2027-04-06",
        signed_by="proof_of_delivery signed_by",
        pieces=9,
    )


def test_delay_notice_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "delay_notice",
        "acknowledged",
        "sent",
        reason="delay_notice reason",
        revised_eta="2027-04-07",
        sent_on="2027-04-07",
    )


def test_status_subscription_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "status_subscription",
        "closed",
        "paused",
        subscriber_email="status_subscription subscriber_email",
        channel="email",
    )
