"""Round-two reconciliation checks over the new practice areas."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.checks_common import finding as _finding
from manifestline.engine import Engine


def reefer_alarms_escalated(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding(
            "reefer-alarms-escalated",
            "reefer_alarm",
            row["id"],
            f"{row['severity']} alarm escalated",
        )
        for row in engine.project(actor, "reefer_alarm", ("id", "severity"), {"state": "escalated"})
    ]


def cold_chain_breaches_open(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding(
            "cold-chain-breaches-open",
            "cold_chain_breach",
            row["id"],
            f"breach {row['reference']} still {state}",
        )
        for state in ("detected", "investigating")
        for row in engine.project(actor, "cold_chain_breach", ("id", "reference"), {"state": state})
    ]


def export_licences_expired_granted(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    findings = []
    for row in engine.project(
        actor, "export_licence", ("id", "number", "valid_to"), {"state": "granted"}
    ):
        valid_to = row.get("valid_to")
        if valid_to and date.fromisoformat(str(valid_to)) < today:
            findings.append(
                _finding(
                    "export-licences-expired-granted",
                    "export_licence",
                    row["id"],
                    f"licence {row['number']} expired {valid_to} still granted",
                )
            )
    return findings


def credit_holds_past_review(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for state in ("placed", "under_review", "escalated"):
        for row in engine.project(
            actor, "credit_hold", ("id", "reference", "review_on"), {"state": state}
        ):
            review = row.get("review_on")
            if review and date.fromisoformat(str(review)) < today:
                findings.append(
                    _finding(
                        "credit-holds-past-review",
                        "credit_hold",
                        row["id"],
                        f"hold {row['reference']} review due {review}",
                    )
                )
    return findings


def fx_deals_unsettled_past_value(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for state in ("quoted", "booked"):
        for row in engine.project(
            actor, "fx_deal", ("id", "reference", "value_on"), {"state": state}
        ):
            value_on = row.get("value_on")
            if value_on and date.fromisoformat(str(value_on)) < today:
                findings.append(
                    _finding(
                        "fx-deals-unsettled-past-value",
                        "fx_deal",
                        row["id"],
                        f"deal {row['reference']} value date {value_on} still {state}",
                    )
                )
    return findings


def onboarding_cases_stale(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for state in ("opened", "documents_pending", "under_review"):
        for row in engine.project(
            actor, "onboarding_case", ("id", "reference", "opened_on"), {"state": state}
        ):
            opened = row.get("opened_on")
            if opened and (today - date.fromisoformat(str(opened))).days > 30:
                findings.append(
                    _finding(
                        "onboarding-cases-stale",
                        "onboarding_case",
                        row["id"],
                        f"case {row['reference']} open since {opened}",
                    )
                )
    return findings


def leases_expired_active(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for row in engine.project(
        actor, "lease_agreement", ("id", "reference", "ends_on"), {"state": "active"}
    ):
        ends = row.get("ends_on")
        if ends and date.fromisoformat(str(ends)) < today:
            findings.append(
                _finding(
                    "leases-expired-active",
                    "lease_agreement",
                    row["id"],
                    f"lease {row['reference']} ended {ends} still active",
                )
            )
    return findings


def fumigation_overdue(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for state in ("booked", "scheduled"):
        for row in engine.project(
            actor, "fumigation_order", ("id", "reference", "treatment_on"), {"state": state}
        ):
            treatment = row.get("treatment_on")
            if treatment and date.fromisoformat(str(treatment)) < today:
                findings.append(
                    _finding(
                        "fumigation-overdue",
                        "fumigation_order",
                        row["id"],
                        f"order {row['reference']} treatment {treatment} still {state}",
                    )
                )
    return findings


REGISTRY: dict[str, Any] = {
    "reefer-alarms-escalated": reefer_alarms_escalated,
    "cold-chain-breaches-open": cold_chain_breaches_open,
    "export-licences-expired-granted": export_licences_expired_granted,
    "credit-holds-past-review": credit_holds_past_review,
    "fx-deals-unsettled-past-value": fx_deals_unsettled_past_value,
    "onboarding-cases-stale": onboarding_cases_stale,
    "leases-expired-active": leases_expired_active,
    "fumigation-overdue": fumigation_overdue,
}
