"""Outcome tests for the finance_ops catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_budget_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "budget",
        {
            "period_label": "period_label value",
            "area_name": "area_name value",
            "amount_cents": 123400,
        },
        invalid="closed",
        valid="approved",
    )


def test_cost_centre_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "cost_centre",
        {"code": "COST_CENTRE-D1", "name": "name value", "manager": "manager value"},
        invalid="active",
        valid="closed",
        duplicate=True,
    )


def test_accrual_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "accrual",
        {"reference": "ACCRUAL-D1", "amount_cents": 123400, "period_label": "period_label value"},
        invalid="reversed",
        valid="posted",
        duplicate=True,
    )


def test_provision_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "provision",
        {"reference": "PROVISION-D1", "amount_cents": 123400, "reason": "reason value"},
        invalid="released",
        valid="recognised",
        duplicate=True,
    )


def test_write_off_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "write_off",
        {"amount_cents": 123400, "reason": "reason value"},
        invalid="posted",
        valid="approved",
    )


def test_bank_account_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bank_account",
        {"code": "BANK_ACCOUNT-D1", "bank_name": "bank_name value", "currency": "currency value"},
        invalid="active",
        valid="closed",
        duplicate=True,
    )


def test_bank_reconciliation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bank_reconciliation",
        {"period_label": "period_label value", "difference_cents": 123400},
        invalid="disputed",
        valid="reconciled",
    )


def test_cash_forecast_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "cash_forecast",
        {"period_label": "period_label value", "inflow_cents": 123400, "outflow_cents": 123400},
        invalid="superseded",
        valid="published",
    )
