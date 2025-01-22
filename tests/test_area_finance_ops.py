"""Outcome tests for the finance_ops catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "budget",
        "closed>approved",
        {
            "period_label": "budget period_label",
            "area_name": "budget area_name",
            "amount_cents": 113700,
        },
    ),
    (
        "cost_centre",
        "active>closed",
        {"code": "COST_CENTRE-D1", "name": "cost_centre name", "manager": "cost_centre manager"},
    ),
    (
        "accrual",
        "reversed>posted",
        {"reference": "ACCRUAL-D1", "amount_cents": 141100, "period_label": "accrual period_label"},
    ),
    (
        "provision",
        "released>recognised",
        {"reference": "PROVISION-D1", "amount_cents": 154800, "reason": "provision reason"},
    ),
    ("write_off", "posted>approved", {"amount_cents": 168500, "reason": "write_off reason"}),
    (
        "bank_account",
        "active>closed",
        {
            "code": "BANK_ACCOUNT-D1",
            "bank_name": "bank_account bank_name",
            "currency": "bank_account currency",
        },
    ),
    (
        "bank_reconciliation",
        "disputed>reconciled",
        {"period_label": "bank_reconciliation period_label", "difference_cents": 195900},
    ),
    (
        "cash_forecast",
        "superseded>published",
        {
            "period_label": "cash_forecast period_label",
            "inflow_cents": 209600,
            "outflow_cents": 209600,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_finance_ops_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
