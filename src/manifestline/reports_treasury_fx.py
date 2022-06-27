"""Treasury and FX reports, registered into the report registry."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.validation import format_cents


def fx_deal_book(engine: Engine, actor: str) -> dict[str, Any]:
    sell_total, sell_known = engine.money_totals(actor, "fx_deal", "sell_cents")
    return {
        "deals_by_kind": engine.group_count(actor, "fx_deal", "deal_kind"),
        "buy_by_kind_cents": engine.group_totals(
            actor, "fx_deal", "deal_kind", "buy_cents", exclude_states=("cancelled",)
        ),
        "sell_cents": sell_total,
        "sell_known": sell_known,
        "hedges_by_state": engine.group_count(actor, "hedging_contract", "state"),
    }


def currency_exposure(engine: Engine, actor: str) -> dict[str, Any]:
    open_position = engine.field_totals(
        actor,
        "currency_position",
        ("receivable_cents", "payable_cents"),
        include_states=("open", "revalued", "hedged"),
    )
    gain_total, gain_known = engine.money_totals(actor, "fx_revaluation", "gain_cents")
    return {
        "position_by_currency_cents": engine.group_totals(
            actor, "currency_position", "currency", "position_cents", exclude_states=("closed",)
        ),
        "receivable_cents": open_position["receivable_cents"],
        "payable_cents": open_position["payable_cents"],
        "revaluation_gain_cents": gain_total,
        "revaluation_gain_known": gain_known,
        "rate_tables_by_state": engine.group_count(actor, "fx_rate_table", "state"),
    }


def treasury_liquidity(engine: Engine, actor: str) -> dict[str, Any]:
    balances = engine.group_totals(
        actor,
        "bank_account_record",
        "currency",
        "balance_cents",
        include_states=("active", "dormant"),
    )
    forecast = engine.field_totals(
        actor,
        "treasury_cash_forecast",
        ("inflow_cents", "outflow_cents"),
        include_states=("published",),
    )
    return {
        "balance_by_currency_cents": balances,
        "balance_total": format_cents(sum(balances.values())),
        "payment_runs_by_state": engine.group_count(actor, "payment_run", "state"),
        "forecast_inflow_cents": forecast["inflow_cents"],
        "forecast_outflow_cents": forecast["outflow_cents"],
        "forecast_net_cents": forecast["inflow_cents"] - forecast["outflow_cents"],
    }


REGISTRY: dict[str, Any] = {
    "fx-deal-book": fx_deal_book,
    "currency-exposure": currency_exposure,
    "treasury-liquidity": treasury_liquidity,
}
