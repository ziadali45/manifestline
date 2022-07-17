"""Insurance, trade-finance, sustainability and pricing reports."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.validation import format_cents, ratio_bp


def claims_pipeline(engine: Engine, actor: str) -> dict[str, Any]:
    by_state = engine.group_count(actor, "insurance_claim", "state")
    claimed, known = engine.money_totals(actor, "insurance_claim", "claimed_cents")
    return {"by_state": by_state, "claimed": format_cents(claimed), "claims_known": known}


def policy_book(engine: Engine, actor: str) -> dict[str, Any]:
    premium, _ = engine.money_totals(actor, "insurance_policy", "premium_cents")
    declared, _ = engine.money_totals(actor, "insurance_policy", "declared_cents")
    return {
        "by_state": engine.group_count(actor, "insurance_policy", "state"),
        "premium": format_cents(premium),
        "declared": format_cents(declared),
        "premium_rate_bp": ratio_bp(premium, declared),
    }


def trade_finance_book(engine: Engine, actor: str) -> dict[str, Any]:
    lc_total, _ = engine.money_totals(actor, "letter_of_credit", "amount_cents")
    loan_total, _ = engine.money_totals(actor, "trade_loan", "principal_cents")
    return {
        "letters_of_credit_by_state": engine.group_count(actor, "letter_of_credit", "state"),
        "lc_amount": format_cents(lc_total),
        "loans_by_state": engine.group_count(actor, "trade_loan", "state"),
        "loan_principal": format_cents(loan_total),
    }


def emissions_summary(engine: Engine, actor: str) -> dict[str, Any]:
    total, known = engine.money_totals(actor, "emission_record", "co2_grams")
    offsets, _ = engine.money_totals(actor, "offset_purchase", "co2_grams")
    return {
        "by_method": engine.group_count(actor, "emission_record", "method"),
        "total_co2_grams": total,
        "records_known": known,
        "offset_co2_grams": offsets,
        "net_co2_grams": total - offsets,
    }


def pricing_book(engine: Engine, actor: str) -> dict[str, Any]:
    surcharge_total, _ = engine.money_totals(actor, "surcharge", "amount_cents")
    rebate_total, _ = engine.money_totals(actor, "rebate", "amount_cents")
    return {
        "contracts_by_state": engine.group_count(actor, "pricing_contract", "state"),
        "surcharges_by_state": engine.group_count(actor, "surcharge", "state"),
        "surcharge_total": format_cents(surcharge_total),
        "rebates_by_state": engine.group_count(actor, "rebate", "state"),
        "rebate_total": format_cents(rebate_total),
    }


REGISTRY: dict[str, Any] = {
    "claims-pipeline": claims_pipeline,
    "policy-book": policy_book,
    "trade-finance-book": trade_finance_book,
    "emissions-summary": emissions_summary,
    "pricing-book": pricing_book,
}
