"""Outcome tests for the pallet_pooling catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_pallet_pooling import (
    pallet_pooling_deposits_by_kind,
    pallet_pooling_flows,
    pallet_pooling_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "pallet_pool_account",
        "closed>active",
        {
            "reference": "PPA-1101",
            "customer_name": "Delta Foods Egypt",
            "pallet_kind": "euro",
            "balance_count": 1450,
            "deposit_cents": 21750000,
            "opened_on": "2027-07-10",
        },
    ),
    (
        "pallet_issue",
        "delivered>issued",
        {
            "code": "PIS-318",
            "issued_count": 420,
            "issue_on": "2027-07-12",
            "issue_cents": 1890000,
            "depot_name": "6th of October pallet depot",
        },
    ),
    (
        "pallet_return",
        "credited>collected",
        {
            "reference": "PRT-271",
            "returned_count": 386,
            "damaged_count": 11,
            "return_on": "2027-07-20",
            "credit_cents": 1737000,
        },
    ),
    (
        "pallet_repair_batch",
        "returned_to_pool>repairing",
        {
            "code": "PRB-58",
            "repair_count": 140,
            "board_count": 390,
            "repaired_on": "2027-07-22",
            "repair_cents": 462000,
        },
    ),
    (
        "pallet_loss_claim",
        "settled>investigating",
        {
            "reference": "PLC-17",
            "lost_count": 64,
            "claim_cents": 960000,
            "raised_on": "2027-07-25",
            "evidence": "gate logs and driver signatures",
        },
    ),
    (
        "pallet_stocktake",
        "closed>counting",
        {
            "code": "PST-9",
            "depot_name": "6th of October pallet depot",
            "counted_count": 28420,
            "variance_count": 37,
            "counted_on": "2027-07-31",
            "stocktake_cents": 240000,
        },
    ),
    (
        "pallet_hire_invoice_line",
        "paid>issued",
        {
            "reference": "PHI-1101-1",
            "pallet_count": 1450,
            "hire_days": 31,
            "amount_cents": 2022750,
            "issued_on": "2027-08-01",
        },
    ),
    (
        "pallet_quality_grade",
        "released>graded",
        {
            "code": "PQG-44",
            "grade_kind": "a_grade",
            "sample_count": 200,
            "graded_on": "2027-07-18",
            "grading_cents": 88000,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_pallet_pooling_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_pallet_pooling_reports_exact(engine: Engine, seed) -> None:
    account = seed(
        "pallet_pool_account",
        reference="PPA-R1",
        customer_name="Delta Foods Egypt",
        pallet_kind="euro",
        deposit_cents=21750000,
    )
    engine.transition(ACTOR, "pallet_pool_account", account["id"], "active")
    closed = seed(
        "pallet_pool_account",
        reference="PPA-R2",
        customer_name="Cairo Plastics",
        pallet_kind="plastic",
        deposit_cents=8400000,
    )
    engine.transition(ACTOR, "pallet_pool_account", closed["id"], "active")
    engine.transition(ACTOR, "pallet_pool_account", closed["id"], "closed")
    returned = seed(
        "pallet_return",
        pallet_pool_account=account["id"],
        reference="PRT-R1",
        returned_count=386,
        credit_cents=1737000,
    )
    engine.transition(ACTOR, "pallet_return", returned["id"], "collected")
    engine.transition(ACTOR, "pallet_return", returned["id"], "inspected")
    engine.transition(ACTOR, "pallet_return", returned["id"], "credited")
    claim = seed(
        "pallet_loss_claim",
        pallet_pool_account=account["id"],
        reference="PLC-R1",
        lost_count=64,
        claim_cents=960000,
    )
    engine.transition(ACTOR, "pallet_loss_claim", claim["id"], "investigating")
    assert pallet_pooling_pipeline(engine, ACTOR) == {
        "accounts_by_state": {"active": 1, "closed": 1},
        "issues_by_state": {},
        "returns_by_state": {"credited": 1},
    }
    assert pallet_pooling_deposits_by_kind(engine, ACTOR) == {
        "deposit_cents_by_kind": {"euro": 21750000},
        "deposit_total_cents": 30150000,
        "deposit_known": 2,
    }
    assert pallet_pooling_flows(engine, ACTOR) == {
        "credited_return_totals": {"credit_cents": 1737000, "returned_count": 386},
        "loss_claim_cents_by_state": {"investigating": 960000},
    }
