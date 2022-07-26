"""Depth analytics: funnel, payload safety, duty variance, charge mix."""

from __future__ import annotations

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
    book = reports.run_report(engine, ACTOR, "quote-funnel-book")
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
