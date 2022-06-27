"""Demurrage reports, registered into the report registry."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.validation import format_cents, ratio_bp


def demurrage_exposure(engine: Engine, actor: str) -> dict[str, Any]:
    by_kind = engine.group_totals(
        actor, "demurrage_case", "charge_kind", "accrued_cents", exclude_states=("settled",)
    )
    total = sum(by_kind.values())
    return {
        "cases_by_state": engine.group_count(actor, "demurrage_case", "state"),
        "accrued_by_kind_cents": by_kind,
        "accrued_total_cents": total,
        "accrued_total": format_cents(total),
    }


def demurrage_waivers(engine: Engine, actor: str) -> dict[str, Any]:
    granted = engine.group_totals(
        actor,
        "waiver_request",
        "reason",
        "amount_cents",
        include_states=("approved", "applied"),
    )
    by_state = engine.group_count(actor, "waiver_request", "state")
    decided = sum(by_state.get(state, 0) for state in ("approved", "applied", "rejected"))
    approved = by_state.get("approved", 0) + by_state.get("applied", 0)
    return {
        "requests_by_state": by_state,
        "granted_by_reason_cents": granted,
        "approval_rate_bp": ratio_bp(approved, decided),
    }


def detention_billing(engine: Engine, actor: str) -> dict[str, Any]:
    billed_total, billed_known = engine.money_totals(actor, "detention_invoice", "total_cents")
    open_totals = engine.field_totals(
        actor, "detention_invoice", ("total_cents",), include_states=("issued",)
    )
    return {
        "invoices_by_state": engine.group_count(actor, "detention_invoice", "state"),
        "billed_cents": billed_total,
        "billed_known": billed_known,
        "outstanding_cents": open_totals["total_cents"],
        "disputed_by_grounds_cents": engine.group_totals(
            actor,
            "demurrage_dispute",
            "grounds",
            "disputed_cents",
            exclude_states=("withdrawn", "rejected"),
        ),
    }


REGISTRY: dict[str, Any] = {
    "demurrage-exposure": demurrage_exposure,
    "demurrage-waivers": demurrage_waivers,
    "detention-billing": detention_billing,
}
