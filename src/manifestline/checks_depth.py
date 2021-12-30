"""Additional reconciliation checks, registered into the check registry."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline import services
from manifestline.checks_common import finding as _finding
from manifestline.engine import Engine


def bookings_without_shipment(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    shipped = {
        str(row["booking"]) for row in engine.list_rows(actor, "shipment") if row.get("booking")
    }
    return [
        _finding(
            "bookings-without-shipment",
            "booking",
            booking["id"],
            "confirmed booking has no shipment",
        )
        for booking in engine.list_rows(actor, "booking", {"state": "confirmed"})
        if booking["id"] not in shipped
    ]


def shipments_past_eta(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for ship in engine.list_rows(actor, "shipment", {"state": "in_transit"}):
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
        for row in engine.list_rows(actor, "duty_assessment", {"state": "assessed"})
    ]


def exams_held(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding("exams-held", "customs_exam", row["id"], "customs exam held")
        for row in engine.list_rows(actor, "customs_exam", {"state": "held"})
    ]


def delivery_orders_expired(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for order in engine.list_rows(actor, "delivery_order", {"state": "issued"}):
        expires = order.get("expires_on")
        if expires and date.fromisoformat(str(expires)) < today:
            findings.append(
                _finding(
                    "delivery-orders-expired", "delivery_order", order["id"], f"expired {expires}"
                )
            )
    return findings


def credit_limit_breaches(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for account in engine.list_rows(actor, "client_account"):
        position = services.credit_position(engine, actor, str(account["id"]))
        headroom = position["headroom_cents"]
        if headroom is not None and headroom < 0:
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
    declared = {str(row["dangerous_goods"]) for row in engine.list_rows(actor, "dg_declaration")}
    return [
        _finding(
            "dg-without-declaration",
            "dangerous_goods",
            row["id"],
            "approved dangerous goods without declaration",
        )
        for row in engine.list_rows(actor, "dangerous_goods", {"state": "approved"})
        if row["id"] not in declared
    ]


def consolidations_stale(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for consolidation in engine.list_rows(actor, "consolidation", {"state": "open"}):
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
