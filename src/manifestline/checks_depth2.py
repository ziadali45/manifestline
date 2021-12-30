"""Insurance/trade-finance/sustainability/pricing reconciliation checks."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.checks_common import finding as _finding
from manifestline.engine import Engine


def claims_unassessed(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    assessed = {str(row["insurance_claim"]) for row in engine.list_rows(actor, "claim_assessment")}
    return [
        _finding(
            "claims-unassessed", "insurance_claim", claim["id"], "reported claim has no assessment"
        )
        for claim in engine.list_rows(actor, "insurance_claim", {"state": "reported"})
        if claim["id"] not in assessed
    ]


def policies_expiring(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for policy in engine.list_rows(actor, "insurance_policy", {"state": "active"}):
        ends = policy.get("ends_on")
        if ends and date.fromisoformat(str(ends)) < today:
            findings.append(
                _finding(
                    "policies-expiring",
                    "insurance_policy",
                    policy["id"],
                    f"ended {ends} still active",
                )
            )
    return findings


def letters_of_credit_expiring(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for lc in engine.list_rows(actor, "letter_of_credit"):
        expiry = lc.get("expiry_on")
        if (
            lc["state"] in {"issued", "amended"}
            and expiry
            and date.fromisoformat(str(expiry)) < today
        ):
            findings.append(
                _finding(
                    "letters-of-credit-expiring", "letter_of_credit", lc["id"], f"expired {expiry}"
                )
            )
    return findings


def loans_overdue(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for loan in engine.list_rows(actor, "trade_loan", {"state": "disbursed"}):
        due = loan.get("due_on")
        if due and date.fromisoformat(str(due)) < today:
            findings.append(
                _finding("loans-overdue", "trade_loan", loan["id"], f"due {due} still disbursed")
            )
    return findings


def shipments_without_emissions(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    recorded = {str(row["shipment"]) for row in engine.list_rows(actor, "emission_record")}
    return [
        _finding(
            "shipments-without-emissions",
            "shipment",
            ship["id"],
            "delivered shipment has no emission record",
        )
        for ship in engine.list_rows(actor, "shipment", {"state": "delivered"})
        if ship["id"] not in recorded
    ]


def surcharges_expired_active(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for surcharge in engine.list_rows(actor, "surcharge", {"state": "active"}):
        until = surcharge.get("valid_until")
        if until and date.fromisoformat(str(until)) < today:
            findings.append(
                _finding(
                    "surcharges-expired-active",
                    "surcharge",
                    surcharge["id"],
                    f"valid until {until}",
                )
            )
    return findings


REGISTRY: dict[str, Any] = {
    "claims-unassessed": claims_unassessed,
    "policies-expiring": policies_expiring,
    "letters-of-credit-expiring": letters_of_credit_expiring,
    "loans-overdue": loans_overdue,
    "shipments-without-emissions": shipments_without_emissions,
    "surcharges-expired-active": surcharges_expired_active,
}
