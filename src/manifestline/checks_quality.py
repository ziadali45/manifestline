"""Project/quality/digital/finance reconciliation checks."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.checks_common import finding as _finding
from manifestline.engine import Engine


def lifts_without_permit(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    permitted = engine.ref_set(actor, "lifting_permit", "heavy_lift", state="granted")
    return [
        _finding(
            "lifts-without-permit", "heavy_lift", lift["id"], "approved lift has no granted permit"
        )
        for lift in engine.project(actor, "heavy_lift", ("id",), {"state": "approved"})
        if lift["id"] not in permitted
    ]


def nonconformances_open_high(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding(
            "nonconformances-open-high",
            "nonconformance",
            row["id"],
            f"{row['severity']} nonconformance still {row['state']}",
        )
        for row in engine.project(actor, "nonconformance", ("id", "severity", "state"))
        if row["severity"] in {"high", "critical"} and row["state"] in {"open", "investigating"}
    ]


def calibrations_expired(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    findings = []
    for record in engine.project(
        actor, "calibration_record", ("id", "expires_on"), {"state": "calibrated"}
    ):
        expires = record.get("expires_on")
        if expires and date.fromisoformat(str(expires)) < today:
            findings.append(
                _finding(
                    "calibrations-expired", "calibration_record", record["id"], f"expired {expires}"
                )
            )
    return findings


def edi_rejected(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding(
            "edi-rejected",
            "edi_message",
            row["id"],
            f"rejected {row['message_type']} for {row['partner']}",
        )
        for row in engine.project(
            actor, "edi_message", ("id", "message_type", "partner"), {"state": "rejected"}
        )
    ]


def reconciliations_disputed(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding(
            "reconciliations-disputed",
            "bank_reconciliation",
            row["id"],
            "bank reconciliation disputed",
        )
        for row in engine.project(actor, "bank_reconciliation", ("id",), {"state": "disputed"})
    ]


def accruals_stale_draft(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return [
        _finding(
            "accruals-stale-draft", "accrual", row["id"], f"draft accrual for {row['period_label']}"
        )
        for row in engine.project(actor, "accrual", ("id", "period_label"), {"state": "draft"})
    ]


REGISTRY: dict[str, Any] = {
    "lifts-without-permit": lifts_without_permit,
    "nonconformances-open-high": nonconformances_open_high,
    "calibrations-expired": calibrations_expired,
    "edi-rejected": edi_rejected,
    "reconciliations-disputed": reconciliations_disputed,
    "accruals-stale-draft": accruals_stale_draft,
}
