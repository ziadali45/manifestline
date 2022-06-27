"""Electronic bill of lading reports, registered into the report registry."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.validation import format_cents


def ebl_issuance(engine: Engine, actor: str) -> dict[str, Any]:
    freight_total, freight_known = engine.money_totals(actor, "ebl_record", "freight_cents")
    return {
        "records_by_state": engine.group_count(actor, "ebl_record", "state"),
        "freight_by_platform_cents": engine.group_totals(
            actor, "ebl_record", "platform_code", "freight_cents", exclude_states=("void",)
        ),
        "freight_cents": freight_total,
        "freight_known": freight_known,
        "freight_total": format_cents(freight_total),
    }


def ebl_transfers(engine: Engine, actor: str) -> dict[str, Any]:
    surrendered = engine.field_totals(
        actor, "ebl_surrender", ("surrender_fee_cents",), include_states=("surrendered",)
    )
    return {
        "transfers_by_kind": engine.group_count(actor, "ebl_transfer", "transfer_kind"),
        "transfers_by_state": engine.group_count(actor, "ebl_transfer", "state"),
        "surrenders_by_state": engine.group_count(actor, "ebl_surrender", "state"),
        "surrender_fees_cents": surrendered["surrender_fee_cents"],
    }


def ebl_platform(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "enrolments_by_party_kind": engine.group_count(actor, "platform_enrolment", "party_kind"),
        "annual_fees_by_party_kind_cents": engine.group_totals(
            actor,
            "platform_enrolment",
            "party_kind",
            "annual_fee_cents",
            include_states=("active",),
        ),
        "signatures_by_state": engine.group_count(actor, "digital_signature", "state"),
        "audit_events_by_severity": engine.group_count(actor, "ebl_audit_event", "severity"),
    }


REGISTRY: dict[str, Any] = {
    "ebl-issuance": ebl_issuance,
    "ebl-transfers": ebl_transfers,
    "ebl-platform": ebl_platform,
}
