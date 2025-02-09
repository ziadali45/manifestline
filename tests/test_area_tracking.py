"""Outcome tests for the tracking catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "milestone",
        "expected>reached",
        {"kind": "booked", "expected_on": "2027-04-01", "reached_on": "2027-04-01"},
    ),
    (
        "tracking_event",
        "corrected>verified",
        {
            "location": "tracking_event location",
            "event_on": "2027-04-02",
            "description": "tracking_event description",
        },
    ),
    (
        "exception_case",
        "open>investigating",
        {
            "kind": "delay",
            "opened_on": "2027-04-03",
            "owner": "exception_case owner",
            "cost_cents": 141100,
        },
    ),
    ("arrival_notice", "acknowledged>sent", {"sent_on": "2027-04-04", "eta": "2027-04-04"}),
    (
        "delivery_appointment",
        "completed>confirmed",
        {
            "appointment_on": "2027-04-05",
            "location": "delivery_appointment location",
            "contact": "delivery_appointment contact",
        },
    ),
    (
        "proof_of_delivery",
        "disputed>received",
        {"received_on": "2027-04-06", "signed_by": "proof_of_delivery signed_by", "pieces": 9},
    ),
    (
        "delay_notice",
        "acknowledged>sent",
        {"reason": "delay_notice reason", "revised_eta": "2027-04-07", "sent_on": "2027-04-07"},
    ),
    (
        "status_subscription",
        "closed>paused",
        {"subscriber_email": "status_subscription subscriber_email", "channel": "email"},
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_tracking_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
