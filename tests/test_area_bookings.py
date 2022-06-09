"""Outcome tests for the bookings catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_booking_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "booking",
        {
            "reference": "BOOKING-D1",
            "mode": "sea",
            "origin": "booking origin",
            "destination": "booking destination",
            "ready_on": "2027-04-01",
            "pieces": 4,
            "gross_grams": 4613,
        },
        invalid="completed",
        valid="confirmed",
        duplicate=True,
    )


def test_booking_leg_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "booking_leg",
        {
            "origin": "booking_leg origin",
            "destination": "booking_leg destination",
            "departs_on": "2027-04-02",
            "arrives_on": "2027-04-02",
        },
        invalid="departed",
        valid="booked",
    )


def test_space_request_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "space_request",
        {"containers": 6, "requested_on": "2027-04-03", "response_on": "2027-04-03"},
        invalid="waitlisted",
        valid="granted",
    )


def test_rate_quote_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "rate_quote",
        {
            "reference": "RATE_QUOTE-D1",
            "origin": "rate_quote origin",
            "destination": "rate_quote destination",
            "mode": "sea",
            "total_cents": 154800,
            "valid_until": "2027-04-04",
            "margin_bp": 248,
        },
        invalid="accepted",
        valid="sent",
        duplicate=True,
    )


def test_quote_line_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "quote_line",
        {"description": "quote_line description", "amount_cents": 168500, "quantity": 8},
        invalid="open",
        valid="closed",
    )


def test_booking_amendment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "booking_amendment",
        {
            "field_name": "booking_amendment field_name",
            "old_value": "booking_amendment old_value",
            "new_value": "booking_amendment new_value",
            "reason": "booking_amendment reason",
        },
        invalid="rejected",
        valid="approved",
    )


def test_equipment_request_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "equipment_request",
        {"equipment_type": "20gp", "quantity": 10, "needed_on": "2027-04-07"},
        invalid="rejected",
        valid="allocated",
    )


def test_cut_off_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "cut_off",
        {"kind": "documentation", "due_on": "2027-04-08", "met_on": "2027-04-08"},
        invalid="waived",
        valid="passed",
    )
