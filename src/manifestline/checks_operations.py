"""Operations reconciliation checks, registered into the check registry."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.checks_common import check_registry
from manifestline.checks_common import finding as _finding
from manifestline.engine import Engine

SPECS = (
    (
        "missing_ref",
        "bookings-without-shipment",
        "booking",
        ("confirmed",),
        "shipment",
        "booking",
        "confirmed booking has no shipment",
    ),
    (
        "stale",
        "shipments-past-eta",
        "shipment",
        ("in_transit",),
        "eta",
        "eta {eta} still in transit",
        (),
        0,
    ),
    ("state", "duty-unpaid", "duty_assessment", ("assessed",), "assessed duty not paid", ()),
    ("state", "exams-held", "customs_exam", ("held",), "customs exam held", ()),
    (
        "stale",
        "delivery-orders-expired",
        "delivery_order",
        ("issued",),
        "expires_on",
        "expired {expires_on}",
        (),
        0,
    ),
    (
        "missing_ref",
        "dg-without-declaration",
        "dangerous_goods",
        ("approved",),
        "dg_declaration",
        "dangerous_goods",
        "approved dangerous goods without declaration",
    ),
    (
        "stale",
        "consolidations-stale",
        "consolidation",
        ("open",),
        "closes_on",
        "closes {closes_on} still open",
        (),
        0,
    ),
)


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


REGISTRY: dict[str, Any] = {
    **check_registry(SPECS),
    "credit-limit-breaches": credit_limit_breaches,
}
