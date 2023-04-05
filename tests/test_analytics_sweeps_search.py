"""Analytics, sweeps and search outcomes."""

from datetime import date

import pytest

from conftest import ACTOR, make, make_invoice, make_shipment
from manifestline import analytics, search, services, sweeps
from manifestline.engine import Engine
from manifestline.errors import DomainError

TODAY = date(2027, 2, 15)


def test_lane_performance(engine: Engine) -> None:
    shipment = make_shipment(engine, gross_grams=1_000_000)
    engine.create(
        ACTOR,
        "charge",
        {
            "shipment": shipment["id"],
            "kind": "freight",
            "amount_cents": 240_000,
            "cost_cents": 180_000,
        },
    )
    second = make_shipment(engine, gross_grams=500_000)
    for amount in (60_000, 40_000):
        engine.create(
            ACTOR,
            "charge",
            {"shipment": second["id"], "kind": "handling", "amount_cents": amount},
        )
    waived = engine.create(
        ACTOR,
        "charge",
        {"shipment": second["id"], "kind": "other", "amount_cents": 999_000},
    )
    engine.transition(ACTOR, "charge", waived["id"], "waived")
    make_shipment(engine, origin="EGPSD", destination="NLRTM", gross_grams=250_000)
    lanes = analytics.lane_performance(engine, ACTOR)
    assert lanes == [
        {
            "origin": "EGALY",
            "destination": "DEHAM",
            "shipments": 2,
            "revenue_cents": 340_000,
            "gross_grams": 1_500_000,
        },
        {
            "origin": "EGPSD",
            "destination": "NLRTM",
            "shipments": 1,
            "revenue_cents": 0,
            "gross_grams": 250_000,
        },
    ]


def test_client_profitability(engine: Engine) -> None:
    invoice = make_invoice(engine, total_cents=300_000)
    services.issue_invoice(engine, ACTOR, invoice["id"])
    rows = analytics.client_profitability(engine, ACTOR)
    assert len(rows) == 1
    assert rows[0]["revenue_cents"] == 300_000
    assert rows[0]["margin_bp"] == 10000


def test_carrier_scorecard_and_quote_win_rate(engine: Engine) -> None:
    shipment = make_shipment(engine)
    carrier = make(engine, "carrier")
    leg = engine.create(
        ACTOR,
        "shipment_leg",
        {
            "shipment": shipment["id"],
            "carrier": carrier["id"],
            "origin": "EGALY",
            "destination": "DEHAM",
        },
    )
    engine.transition(ACTOR, "shipment_leg", leg["id"], "departed")
    engine.transition(ACTOR, "shipment_leg", leg["id"], "arrived")
    card = analytics.carrier_scorecard(engine, ACTOR)
    assert card[0]["arrival_rate_bp"] == 10000
    quote = make(engine, "rate_quote")
    engine.transition(ACTOR, "rate_quote", quote["id"], "sent")
    engine.transition(ACTOR, "rate_quote", quote["id"], "accepted")
    win = analytics.quote_win_rate(engine, ACTOR)
    assert win["win_rate_bp"] == 10000


def test_invoice_ageing_buckets(engine: Engine) -> None:
    invoice = make_invoice(engine, total_cents=100_000)
    services.issue_invoice(engine, ACTOR, invoice["id"])
    buckets = analytics.invoice_ageing_buckets(engine, ACTOR, today=TODAY)
    assert buckets["1_30"] == 100_000  # due 2027-02-01, 14 days overdue
    assert buckets["current"] == 0


def test_sweeps_idempotent(engine: Engine) -> None:
    quote = make(engine, "rate_quote", valid_until="2027-01-01")
    engine.transition(ACTOR, "rate_quote", quote["id"], "sent")
    invoice = make_invoice(engine)
    services.issue_invoice(engine, ACTOR, invoice["id"])
    shipment = make_shipment(engine)
    engine.create(
        ACTOR,
        "milestone",
        {"shipment": shipment["id"], "kind": "departed", "expected_on": "2027-01-05"},
    )
    first = sweeps.run_all(engine, ACTOR, today=TODAY)
    assert first["expired_quotes"] == [quote["id"]]
    assert first["overdue_invoices"] == [invoice["id"]]
    assert len(first["missed_milestones"]) == 1
    second = sweeps.run_all(engine, ACTOR, today=TODAY)
    assert second == {
        "expired_quotes": [],
        "overdue_invoices": [],
        "missed_milestones": [],
        "expired_permits": [],
    }
    assert engine.get(ACTOR, "invoice", invoice["id"])["state"] == "overdue"


def test_search_finds_and_escapes(engine: Engine) -> None:
    shipment = make_shipment(engine)
    result = search.search(engine, ACTOR, "EGALY")
    assert result["total"] >= 1
    assert "shipment" in result["results"]
    assert search.search(engine, ACTOR, "%")["total"] == 0
    assert search.search(engine, ACTOR, "no-such-thing")["total"] == 0
    with pytest.raises(DomainError):
        search.search(engine, ACTOR, "  ")
    with pytest.raises(DomainError):
        search.search(engine, ACTOR, "EGALY", limit=0)
    limited = search.search(engine, ACTOR, shipment["reference"], limit=1)
    assert limited["results"]["shipment"]["truncated"] is False
    make_shipment(engine)
    make_shipment(engine)
    capped = search.search(engine, ACTOR, "EGALY", limit=1)
    entry = capped["results"]["shipment"]
    assert entry["total"] == 3
    assert len(entry["records"]) == 1
    assert entry["truncated"] is True
    assert "_hits" not in entry["records"][0]
