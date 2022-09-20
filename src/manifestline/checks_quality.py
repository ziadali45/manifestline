"""Project, quality, digital and finance reconciliation checks."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.checks_common import check_registry
from manifestline.checks_common import finding as _finding
from manifestline.engine import Engine

SPECS = (
    (
        "missing_ref",
        "lifts-without-permit",
        "heavy_lift",
        ("approved",),
        "lifting_permit",
        "heavy_lift",
        "approved lift has no granted permit",
        "granted",
    ),
    (
        "stale",
        "calibrations-expired",
        "calibration_record",
        ("calibrated",),
        "expires_on",
        "expired {expires_on}",
        (),
        0,
    ),
    (
        "state",
        "edi-rejected",
        "edi_message",
        ("rejected",),
        "rejected {message_type} for {partner}",
        ("message_type", "partner"),
    ),
    (
        "state",
        "reconciliations-disputed",
        "bank_reconciliation",
        ("disputed",),
        "bank reconciliation disputed",
        (),
    ),
    (
        "state",
        "accruals-stale-draft",
        "accrual",
        ("draft",),
        "draft accrual for {period_label}",
        ("period_label",),
    ),
)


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


REGISTRY: dict[str, Any] = {
    **check_registry(SPECS),
    "nonconformances-open-high": nonconformances_open_high,
}
