"""Outcome tests for the bookings catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "booking",
        "completed>confirmed",
        {
            "reference": "BOOKING-D1",
            "mode": "sea",
            "origin": "booking origin",
            "destination": "booking destination",
            "ready_on": "2027-04-01",
            "pieces": 4,
            "gross_grams": 4613,
        },
    ),
    (
        "booking_leg",
        "departed>booked",
        {
            "origin": "booking_leg origin",
            "destination": "booking_leg destination",
            "departs_on": "2027-04-02",
            "arrives_on": "2027-04-02",
        },
    ),
    (
        "space_request",
        "waitlisted>granted",
        {"containers": 6, "requested_on": "2027-04-03", "response_on": "2027-04-03"},
    ),
    (
        "rate_quote",
        "accepted>sent",
        {
            "reference": "RATE_QUOTE-D1",
            "origin": "rate_quote origin",
            "destination": "rate_quote destination",
            "mode": "sea",
            "total_cents": 154800,
            "valid_until": "2027-04-04",
            "margin_bp": 248,
        },
    ),
    (
        "quote_line",
        "open>closed",
        {"description": "quote_line description", "amount_cents": 168500, "quantity": 8},
    ),
    (
        "booking_amendment",
        "rejected>approved",
        {
            "field_name": "booking_amendment field_name",
            "old_value": "booking_amendment old_value",
            "new_value": "booking_amendment new_value",
            "reason": "booking_amendment reason",
        },
    ),
    (
        "equipment_request",
        "rejected>allocated",
        {"equipment_type": "20gp", "quantity": 10, "needed_on": "2027-04-07"},
    ),
    (
        "cut_off",
        "waived>passed",
        {"kind": "documentation", "due_on": "2027-04-08", "met_on": "2027-04-08"},
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_bookings_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
