"""Outcome tests for the finance_ops catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_budget_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "budget")


def test_budget_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "budget")


def test_cost_centre_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "cost_centre")


def test_cost_centre_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "cost_centre")


def test_accrual_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "accrual")


def test_accrual_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "accrual")


def test_provision_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "provision")


def test_provision_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "provision")


def test_write_off_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "write_off")


def test_write_off_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "write_off")


def test_bank_account_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "bank_account")


def test_bank_account_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "bank_account")


def test_bank_reconciliation_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "bank_reconciliation")


def test_bank_reconciliation_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "bank_reconciliation")


def test_cash_forecast_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "cash_forecast")


def test_cash_forecast_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "cash_forecast")
