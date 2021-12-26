"""Exact numeric parsing: fractional cents refused, unknown stays unknown."""

import pytest

from manifestline.errors import DomainError
from manifestline.validation import (
    apply_bp,
    format_bp,
    format_cents,
    parse_bp,
    parse_cents,
    parse_date,
    parse_int,
    ratio_bp,
    require_text,
)


@pytest.mark.parametrize(
    ("text", "cents"),
    [("0", 0), ("1", 100), ("12.34", 1234), ("-5.50", -550), (" 7.5 ", 750)],
)
def test_parse_cents_exact(text: str, cents: int) -> None:
    assert parse_cents(text) == cents


@pytest.mark.parametrize("text", ["1.234", "abc", "", "1,000.00"])
def test_parse_cents_refuses(text: str) -> None:
    with pytest.raises(DomainError) as caught:
        parse_cents(text)
    assert caught.value.code == "bad_value"


def test_format_cents_round_trip_and_unknown() -> None:
    assert format_cents(1234) == "12.34"
    assert format_cents(-550) == "-5.50"
    assert format_cents(5) == "0.05"
    assert format_cents(None) == "unknown"
    assert parse_cents(format_cents(98765)) == 98765


def test_parse_bp_and_format() -> None:
    assert parse_bp("12.5", field="duty") == 1250
    assert parse_bp("0", field="duty") == 0
    assert format_bp(1250) == "12.50%"
    assert format_bp(None) == "unknown"
    with pytest.raises(DomainError):
        parse_bp("1.234", field="duty")


def test_parse_int_and_date() -> None:
    assert parse_int("42", field="pieces") == 42
    with pytest.raises(DomainError):
        parse_int("4.2", field="pieces")
    assert parse_date("2027-01-15", field="eta") == "2027-01-15"
    with pytest.raises(DomainError):
        parse_date("15/01/2027", field="eta")


def test_apply_bp_half_up() -> None:
    assert apply_bp(10_000, 500) == 500
    assert apply_bp(101, 5000) == 51
    assert apply_bp(-101, 5000) == -51
    assert apply_bp(0, 9999) == 0


def test_ratio_bp_unknown_denominator() -> None:
    assert ratio_bp(1, 4) == 2500
    assert ratio_bp(5, 0) is None
    assert ratio_bp(5, -1) is None


def test_require_text() -> None:
    assert require_text("  hello ", field="name") == "hello"
    with pytest.raises(DomainError) as caught:
        require_text("   ", field="name")
    assert caught.value.code == "missing_field"
