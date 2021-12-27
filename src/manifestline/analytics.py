"""Freight analytics derivations over operational records."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def lane_performance(engine: Engine, actor: str) -> list[dict[str, Any]]:
    """Shipment count and charge revenue per origin-destination lane."""
    revenue_by_shipment = engine.group_totals(
        actor, "charge", "shipment", "amount_cents", exclude_states=("waived",)
    )
    lanes: dict[tuple[str, str], dict[str, Any]] = {}
    for shipment in engine.project(
        actor, "shipment", ("id", "origin", "destination", "gross_grams")
    ):
        lane_key = (str(shipment["origin"]), str(shipment["destination"]))
        lane = lanes.setdefault(
            lane_key,
            {
                "origin": lane_key[0],
                "destination": lane_key[1],
                "shipments": 0,
                "revenue_cents": 0,
                "gross_grams": 0,
            },
        )
        lane["shipments"] += 1
        lane["revenue_cents"] += revenue_by_shipment.get(str(shipment["id"]), 0)
        lane["gross_grams"] += int(shipment["gross_grams"] or 0)
    return sorted(lanes.values(), key=lambda item: -int(item["revenue_cents"]))


def client_profitability(engine: Engine, actor: str) -> list[dict[str, Any]]:
    """Invoice revenue minus charge cost per client account."""
    revenue = engine.group_totals(
        actor,
        "invoice",
        "client_account",
        "total_cents",
        include_states=("issued", "part_paid", "overdue", "paid"),
    )
    cost_by_shipment = engine.group_totals(actor, "charge", "shipment", "cost_cents")
    shipper_of = {
        str(row["id"]): str(row["shipper"])
        for row in engine.project(actor, "shipment", ("id", "shipper"))
    }
    account_of_shipper = {
        str(row["shipper"]): str(row["id"])
        for row in engine.project(actor, "client_account", ("id", "shipper"))
    }
    cost: dict[str, int] = {}
    for shipment_id, cents in cost_by_shipment.items():
        account_id = account_of_shipper.get(shipper_of.get(shipment_id, ""))
        if account_id is not None:
            cost[account_id] = cost.get(account_id, 0) + cents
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
    exception_shipments = engine.ref_set(actor, "exception_case", "shipment")
    by_carrier: dict[str, dict[str, Any]] = {}
    for leg in engine.project(actor, "shipment_leg", ("carrier", "state", "shipment")):
        carrier = str(leg.get("carrier") or "unknown")
        entry = by_carrier.setdefault(
            carrier,
            {"carrier": carrier, "legs": 0, "arrived": 0, "exception_legs": 0},
        )
        entry["legs"] += 1
        if leg["state"] == "arrived":
            entry["arrived"] += 1
        if str(leg["shipment"]) in exception_shipments:
            entry["exception_legs"] += 1
    for entry in by_carrier.values():
        entry["arrival_rate_bp"] = ratio_bp(int(entry["arrived"]), int(entry["legs"]))
    return sorted(by_carrier.values(), key=lambda item: str(item["carrier"]))


def invoice_ageing_buckets(engine: Engine, actor: str, *, today: date) -> dict[str, int]:
    """Outstanding cents by days-overdue bucket."""
    buckets = {"current": 0, "1_30": 0, "31_60": 0, "61_90": 0, "over_90": 0}
    for state in ("issued", "part_paid", "overdue"):
        rows = engine.project(
            actor,
            "invoice",
            ("due_on", "total_cents", "paid_cents"),
            {"state": state},
        )
        for invoice in rows:
            outstanding = int(invoice["total_cents"] or 0) - int(invoice["paid_cents"] or 0)
            due = invoice.get("due_on")
            days = (today - date.fromisoformat(str(due))).days if due else 0
            if days <= 0:
                buckets["current"] += outstanding
            elif days <= 30:
                buckets["1_30"] += outstanding
            elif days <= 60:
                buckets["31_60"] += outstanding
            elif days <= 90:
                buckets["61_90"] += outstanding
            else:
                buckets["over_90"] += outstanding
    return buckets


def quote_win_rate(engine: Engine, actor: str) -> dict[str, Any]:
    by_state = engine.group_count(actor, "rate_quote", "state")
    decided = sum(by_state.get(state, 0) for state in ("accepted", "expired", "rejected"))
    return {
        "by_state": by_state,
        "decided": decided,
        "win_rate_bp": ratio_bp(by_state.get("accepted", 0), decided),
    }
