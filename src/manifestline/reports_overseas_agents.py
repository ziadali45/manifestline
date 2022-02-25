"""Overseas-agent reports: commissions, profit share and service levels."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine


def agent_commission_position(engine: Engine, actor: str) -> dict[str, Any]:
    """Commission owed at each workflow stage, with the overall total."""
    total, known = engine.money_totals(actor, "agent_commission", "amount_cents")
    return {
        "commissions_by_state_cents": engine.group_totals(
            actor, "agent_commission", "state", "amount_cents"
        ),
        "commission_total_cents": total,
        "commissions_known": known,
    }


def agent_profit_share(engine: Engine, actor: str) -> dict[str, Any]:
    """Profit shares by state, statements outstanding and cash remitted."""
    remitted, known = engine.money_totals(actor, "remittance", "amount_cents")
    return {
        "shares_by_state_cents": engine.group_totals(actor, "profit_share", "state", "share_cents"),
        "statements_by_state": engine.group_count(actor, "agent_statement", "state"),
        "remitted_cents": remitted,
        "remittances_known": known,
    }


def agent_service_levels(engine: Engine, actor: str) -> dict[str, Any]:
    """Review outcomes and the value tied up in agent disputes."""
    return {
        "reviews_by_state": engine.group_count(actor, "service_level_review", "state"),
        "disputes_by_kind": engine.group_count(actor, "agent_dispute", "dispute_kind"),
        "disputed_cents": engine.field_totals(actor, "agent_dispute", ("amount_cents",)),
    }


REGISTRY: dict[str, Any] = {
    "agent-commission-position": agent_commission_position,
    "agent-profit-share": agent_profit_share,
    "agent-service-levels": agent_service_levels,
}
