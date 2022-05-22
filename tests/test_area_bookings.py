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
            "origin": "origin value",
            "destination": "destination value",
            "ready_on": "2027-04-01",
            "pieces": 7,
            "gross_grams": 5000,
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
            "origin": "origin value",
            "destination": "destination value",
            "departs_on": "2027-04-01",
            "arrives_on": "2027-04-01",
        },
        invalid="departed",
        valid="booked",
    )


def test_space_request_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "space_request",
        {"containers": 7, "requested_on": "2027-04-01", "response_on": "2027-04-01"},
        invalid="waitlisted",
        valid="granted",
    )


def test_rate_quote_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "rate_quote",
        {
            "reference": "RATE_QUOTE-D1",
            "origin": "origin value",
            "destination": "destination value",
            "mode": "sea",
            "total_cents": 123400,
            "valid_until": "2027-04-01",
            "margin_bp": 250,
        },
        invalid="accepted",
        valid="sent",
        duplicate=True,
    )


def test_quote_line_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "quote_line",
        {"description": "description value", "amount_cents": 123400, "quantity": 7},
        invalid="open",
        valid="closed",
    )


def test_booking_amendment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "booking_amendment",
        {
            "field_name": "field_name value",
            "old_value": "old_value value",
            "new_value": "new_value value",
            "reason": "reason value",
        },
        invalid="rejected",
        valid="approved",
    )


def test_equipment_request_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "equipment_request",
        {"equipment_type": "20gp", "quantity": 7, "needed_on": "2027-04-01"},
        invalid="rejected",
        valid="allocated",
    )


def test_cut_off_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "cut_off",
        {"kind": "documentation", "due_on": "2027-04-01", "met_on": "2027-04-01"},
        invalid="waived",
        valid="passed",
    )
