"""Outcome tests for the bookings catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_booking_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "booking")


def test_booking_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "booking")


def test_booking_leg_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "booking_leg")


def test_booking_leg_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "booking_leg")


def test_space_request_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "space_request")


def test_space_request_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "space_request")


def test_rate_quote_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "rate_quote")


def test_rate_quote_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "rate_quote")


def test_quote_line_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "quote_line")


def test_quote_line_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "quote_line")


def test_booking_amendment_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "booking_amendment")


def test_booking_amendment_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "booking_amendment")


def test_equipment_request_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "equipment_request")


def test_equipment_request_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "equipment_request")


def test_cut_off_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "cut_off")


def test_cut_off_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "cut_off")
