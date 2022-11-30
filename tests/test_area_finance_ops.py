"""Outcome tests for the finance_ops catalogue area."""


def test_budget_behaviour(behaviour) -> None:
    behaviour(
        "budget",
        "closed>approved",
        period_label="budget period_label",
        area_name="budget area_name",
        amount_cents=113700,
    )


def test_cost_centre_behaviour(behaviour) -> None:
    behaviour(
        "cost_centre",
        "active>closed",
        code="COST_CENTRE-D1",
        name="cost_centre name",
        manager="cost_centre manager",
    )


def test_accrual_behaviour(behaviour) -> None:
    behaviour(
        "accrual",
        "reversed>posted",
        reference="ACCRUAL-D1",
        amount_cents=141100,
        period_label="accrual period_label",
    )


def test_provision_behaviour(behaviour) -> None:
    behaviour(
        "provision",
        "released>recognised",
        reference="PROVISION-D1",
        amount_cents=154800,
        reason="provision reason",
    )


def test_write_off_behaviour(behaviour) -> None:
    behaviour("write_off", "posted>approved", amount_cents=168500, reason="write_off reason")


def test_bank_account_behaviour(behaviour) -> None:
    behaviour(
        "bank_account",
        "active>closed",
        code="BANK_ACCOUNT-D1",
        bank_name="bank_account bank_name",
        currency="bank_account currency",
    )


def test_bank_reconciliation_behaviour(behaviour) -> None:
    behaviour(
        "bank_reconciliation",
        "disputed>reconciled",
        period_label="bank_reconciliation period_label",
        difference_cents=195900,
    )


def test_cash_forecast_behaviour(behaviour) -> None:
    behaviour(
        "cash_forecast",
        "superseded>published",
        period_label="cash_forecast period_label",
        inflow_cents=209600,
        outflow_cents=209600,
    )
