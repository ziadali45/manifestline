"""Freight analytics derivations over operational records."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def lane_performance(engine: Engine, actor: str) -> list[dict[str, Any]]:
    """Shipment count and charge revenue per origin-destination lane."""
    rows = engine.pair_totals(
        actor,
        "shipment",
        ("origin", "destination"),
        "charge",
        "shipment",
        "amount_cents",
        "gross_grams",
        exclude_child_states=("waived",),
    )
    lanes = [
        {
            "origin": str(row["first_key"]),
            "destination": str(row["second_key"]),
            "shipments": int(row["parents"]),
            "revenue_cents": int(row["child_total"]),
            "gross_grams": int(row["parent_total"]),
        }
        for row in rows
    ]
    return sorted(lanes, key=lambda item: -int(item["revenue_cents"]))


def client_profitability(engine: Engine, actor: str) -> list[dict[str, Any]]:
    """Invoice revenue minus charge cost per client account."""
    revenue = engine.group_totals(
        actor,
        "invoice",
        "client_account",
        "total_cents",
        include_states=("issued", "part_paid", "overdue", "paid"),
    )
    cost = engine.chain_totals(
        actor,
        "charge",
        "shipment",
        "shipment",
        "shipper",
        "client_account",
        "shipper",
        "cost_cents",
    )
    rows = []
    for account_id in sorted(set(revenue) | set(cost)):
        rev, cst = revenue.get(account_id, 0), cost.get(account_id, 0)
        rows.append(
            {
                "client_account": account_id,
                "revenue_cents": rev,
                "cost_cents": cst,
                "margin_cents": rev - cst,
                "margin_bp": ratio_bp(rev - cst, rev),
            }
        )
    return rows


def carrier_scorecard(engine: Engine, actor: str) -> list[dict[str, Any]]:
    """Legs, exceptions and on-time arrivals per carrier."""
    legs = engine.group_count(actor, "shipment_leg", "carrier")
    arrived = engine.group_count(actor, "shipment_leg", "carrier", include_states=("arrived",))
    exception_legs = engine.group_count_where_ref_in(
        actor, "shipment_leg", "carrier", "shipment", "exception_case", "shipment"
    )
    legs = {("unknown" if key == "None" else key): value for key, value in legs.items()}
    arrived = {("unknown" if key == "None" else key): value for key, value in arrived.items()}
    exception_legs = {
        ("unknown" if key == "None" else key): value for key, value in exception_legs.items()
    }
    return [
        {
            "carrier": carrier,
            "legs": count,
            "arrived": arrived.get(carrier, 0),
            "exception_legs": exception_legs.get(carrier, 0),
            "arrival_rate_bp": ratio_bp(arrived.get(carrier, 0), count),
        }
        for carrier, count in sorted(legs.items())
    ]


def invoice_ageing_buckets(engine: Engine, actor: str, *, today: date) -> dict[str, int]:
    """Outstanding cents by days-overdue bucket."""
    return engine.ageing_buckets(
        actor,
        "invoice",
        "due_on",
        "total_cents",
        "paid_cents",
        ("issued", "part_paid", "overdue"),
        today.isoformat(),
    )


def quote_win_rate(engine: Engine, actor: str) -> dict[str, Any]:
    by_state = engine.group_count(actor, "rate_quote", "state")
    decided = sum(by_state.get(state, 0) for state in ("accepted", "expired", "rejected"))
    return {
        "by_state": by_state,
        "decided": decided,
        "win_rate_bp": ratio_bp(by_state.get("accepted", 0), decided),
    }
