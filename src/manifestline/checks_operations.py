"""Operations reconciliation checks, registered into the check registry."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.checks_common import check_registry
from manifestline.checks_common import finding as _finding
from manifestline.engine import Engine

SPECS = (
    "bookings-without-shipment=missing_ref:booking(confirmed)>shipment.booking:"
    "confirmed booking has no shipment",
    "shipments-past-eta=stale:shipment(in_transit)@eta+0:eta {eta} still in transit",
    "duty-unpaid=state:duty_assessment(assessed):assessed duty not paid",
    "exams-held=state:customs_exam(held):customs exam held",
    "delivery-orders-expired=stale:delivery_order(issued)@expires_on+0:expired {expires_on}",
    "dg-without-declaration=missing_ref:dangerous_goods(approved)>dg_declaration.dangerous_goods:"
    "approved dangerous goods without declaration",
    "consolidations-stale=stale:consolidation(open)@closes_on+0:closes {closes_on} still open",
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
