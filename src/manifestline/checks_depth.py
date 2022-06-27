"""Additional reconciliation checks, registered into the check registry."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.checks_common import finding as _finding
from manifestline.engine import Engine


def bookings_without_shipment(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    shipped = engine.ref_set(actor, "shipment", "booking")
    return [
        _finding(
            "bookings-without-shipment",
            "booking",
            booking["id"],
            "confirmed booking has no shipment",
        )
        for booking in engine.project(actor, "booking", ("id",), {"state": "confirmed"})
        if booking["id"] not in shipped
    ]


def shipments_past_eta(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for ship in engine.project(actor, "shipment", ("id", "eta"), {"state": "in_transit"}):
        eta = ship.get("eta")
        if eta and date.fromisoformat(str(eta)) < today:
            findings.append(
                _finding(
                    "shipments-past-eta", "shipment", ship["id"], f"eta {eta} still in transit"
                )
            )
    return findings


def duty_unpaid(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding("duty-unpaid", "duty_assessment", row["id"], "assessed duty not paid")
        for row in engine.project(actor, "duty_assessment", ("id",), {"state": "assessed"})
    ]


def exams_held(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding("exams-held", "customs_exam", row["id"], "customs exam held")
        for row in engine.project(actor, "customs_exam", ("id",), {"state": "held"})
    ]


def delivery_orders_expired(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for order in engine.project(actor, "delivery_order", ("id", "expires_on"), {"state": "issued"}):
        expires = order.get("expires_on")
        if expires and date.fromisoformat(str(expires)) < today:
            findings.append(
                _finding(
                    "delivery-orders-expired", "delivery_order", order["id"], f"expired {expires}"
                )
            )
    return findings


def credit_limit_breaches(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    states = ("issued", "part_paid", "overdue")
    totals = engine.group_totals(
        actor, "invoice", "client_account", "total_cents", include_states=states
    )
    paid = engine.group_totals(
        actor, "invoice", "client_account", "paid_cents", include_states=states
    )
    findings = []
    for account in engine.project(actor, "client_account", ("id", "credit_limit_cents")):
        limit = account["credit_limit_cents"]
        if limit is None:
            continue
        outstanding = totals.get(str(account["id"]), 0) - paid.get(str(account["id"]), 0)
        if outstanding > int(limit):
            findings.append(
                _finding(
                    "credit-limit-breaches",
                    "client_account",
                    account["id"],
                    "outstanding exceeds credit limit",
                )
            )
    return findings


def dg_without_declaration(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    declared = engine.ref_set(actor, "dg_declaration", "dangerous_goods")
    return [
        _finding(
            "dg-without-declaration",
            "dangerous_goods",
            row["id"],
            "approved dangerous goods without declaration",
        )
        for row in engine.project(actor, "dangerous_goods", ("id",), {"state": "approved"})
        if row["id"] not in declared
    ]


def consolidations_stale(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for consolidation in engine.project(
        actor, "consolidation", ("id", "closes_on"), {"state": "open"}
    ):
        closes = consolidation.get("closes_on")
        if closes and date.fromisoformat(str(closes)) < today:
            findings.append(
                _finding(
                    "consolidations-stale",
                    "consolidation",
                    consolidation["id"],
                    f"closes {closes} still open",
                )
            )
    return findings


REGISTRY: dict[str, Any] = {
    "bookings-without-shipment": bookings_without_shipment,
    "shipments-past-eta": shipments_past_eta,
    "duty-unpaid": duty_unpaid,
    "exams-held": exams_held,
    "delivery-orders-expired": delivery_orders_expired,
    "credit-limit-breaches": credit_limit_breaches,
    "dg-without-declaration": dg_without_declaration,
    "consolidations-stale": consolidations_stale,
}
