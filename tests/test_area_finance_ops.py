"""Outcome tests for the finance_ops catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_budget_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "budget",
        {
            "period_label": "budget period_label",
            "area_name": "budget area_name",
            "amount_cents": 113700,
        },
        invalid="closed",
        valid="approved",
    )


def test_cost_centre_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "cost_centre",
        {"code": "COST_CENTRE-D1", "name": "cost_centre name", "manager": "cost_centre manager"},
        invalid="active",
        valid="closed",
        duplicate=True,
    )


def test_accrual_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "accrual",
        {"reference": "ACCRUAL-D1", "amount_cents": 141100, "period_label": "accrual period_label"},
        invalid="reversed",
        valid="posted",
        duplicate=True,
    )


def test_provision_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "provision",
        {"reference": "PROVISION-D1", "amount_cents": 154800, "reason": "provision reason"},
        invalid="released",
        valid="recognised",
        duplicate=True,
    )


def test_write_off_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "write_off",
        {"amount_cents": 168500, "reason": "write_off reason"},
        invalid="posted",
        valid="approved",
    )


def test_bank_account_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bank_account",
        {
            "code": "BANK_ACCOUNT-D1",
            "bank_name": "bank_account bank_name",
            "currency": "bank_account currency",
        },
        invalid="active",
        valid="closed",
        duplicate=True,
    )


def test_bank_reconciliation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bank_reconciliation",
        {"period_label": "bank_reconciliation period_label", "difference_cents": 195900},
        invalid="disputed",
        valid="reconciled",
    )


def test_cash_forecast_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "cash_forecast",
        {
            "period_label": "cash_forecast period_label",
            "inflow_cents": 209600,
            "outflow_cents": 209600,
        },
        invalid="superseded",
        valid="published",
    )
