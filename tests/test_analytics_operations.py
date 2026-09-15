"""Depth analytics: funnel, payload safety, duty variance, charge mix."""

from __future__ import annotations

from datetime import date

from conftest import ACTOR, make, make_shipment
from manifestline import analytics_operations, reports
from manifestline.engine import Engine


def test_quote_funnel_by_mode(engine: Engine) -> None:
    quote = make(engine, "rate_quote", mode="sea", total_cents=100_000)
    make(engine, "rate_quote", mode="sea", total_cents=50_000)
    engine.transition(ACTOR, "rate_quote", quote["id"], "sent")
    engine.transition(ACTOR, "rate_quote", quote["id"], "accepted")
    rows = analytics_operations.quote_funnel_by_mode(engine, ACTOR)
    sea = next(row for row in rows if row["mode"] == "sea")
    assert sea["quotes"] == 2
    assert sea["accepted"] == 1
    assert sea["win_rate_bp"] == 10_000
    book = reports.run_report(engine, ACTOR, "quote-funnel-book", today=date(2027, 1, 15))
    assert book["by_mode"] == rows


def test_container_payload_safety(engine: Engine) -> None:
    shipment = make_shipment(engine, gross_grams=30_000_000)
    make(
        engine,
        "container",
        shipment=shipment["id"],
        number="MSKU0000001",
        max_payload_grams=28_000_000,
    )
    result = analytics_operations.container_payload_safety(engine, ACTOR)
    assert result["checked"] == 1
    assert result["overloaded_count"] == 1
    assert result["overloaded"][0]["excess_grams"] == 2_000_000


def test_duty_variance(engine: Engine) -> None:
    declaration = make(engine, "customs_declaration", customs_value_cents=900_000)
    make(
        engine,
        "declaration_line",
        customs_declaration=declaration["id"],
        tariff_code="8471",
        value_cents=1_000_000,
        duty_bp=500,
    )
    rows = analytics_operations.duty_variance(engine, ACTOR)
    assert rows[0]["variance_cents"] == 100_000


def test_charge_mix_excludes_waived(engine: Engine) -> None:
    shipment = make_shipment(engine)
    make(
        engine,
        "charge",
        shipment=shipment["id"],
        kind="freight",
        amount_cents=100_000,
        cost_cents=80_000,
    )
    waived = make(
        engine,
        "charge",
        shipment=shipment["id"],
        kind="freight",
        amount_cents=50_000,
        cost_cents=40_000,
    )
    engine.transition(ACTOR, "charge", waived["id"], "waived")
    rows = analytics_operations.charge_mix(engine, ACTOR)
    freight = next(row for row in rows if row["kind"] == "freight")
    assert freight["charges"] == 1
    assert freight["margin_cents"] == 20_000
    assert freight["margin_bp"] == 2_000


def test_booking_lead_times(engine: Engine) -> None:
    result = analytics_operations.booking_lead_times(engine, ACTOR)
    assert result["shipments"] == 0
    assert result["mean_days"] is None


def test_booking_lead_times_joined_stats(engine: Engine) -> None:
    booking = make(engine, "booking", ready_on="2028-01-10")
    make_shipment(engine, booking=booking["id"], etd="2028-01-25")
    late = make(engine, "booking", ready_on="2028-02-10")
    make_shipment(engine, booking=late["id"], etd="2028-02-05")
    make_shipment(engine)  # no booking: excluded, never zero
    result = analytics_operations.booking_lead_times(engine, ACTOR)
    assert result == {
        "shipments": 2,
        "min_days": -5,
        "max_days": 15,
        "mean_days": 5,
        "negative": 1,
    }


def test_duty_variance_unknown_declared_and_no_lines(engine: Engine) -> None:
    make(engine, "customs_declaration", reference="DEC-UNKNOWN")
    rows = analytics_operations.duty_variance(engine, ACTOR)
    assert rows == [
        {
            "declaration": rows[0]["declaration"],
            "reference": "DEC-UNKNOWN",
            "declared_cents": None,
            "line_total_cents": 0,
            "variance_cents": None,
        }
    ]


def test_payload_safety_skips_unknown_payload(engine: Engine) -> None:
    shipment = make_shipment(engine, gross_grams=30_000_000)
    make(engine, "container", shipment=shipment["id"], number="MSKU0000002")
    result = analytics_operations.container_payload_safety(engine, ACTOR)
    assert result == {"checked": 0, "overloaded": [], "overloaded_count": 0}
