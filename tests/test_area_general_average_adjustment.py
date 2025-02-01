"""Outcome tests for the general_average_adjustment catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_general_average_adjustment import (
    general_average_adjustment_bond_costs,
    general_average_adjustment_by_casualty_kind,
    general_average_adjustment_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "general_average_case",
        "settled>adjusting",
        {
            "reference": "GAA-104",
            "casualty_kind": "fire",
            "vessel_name": "MV Coral Trader",
            "bill_count": 842,
            "freight_cents": 4860000,
            "declared_on": "2028-10-02",
        },
    ),
    (
        "general_average_bond",
        "released>received",
        {
            "code": "GAB-21",
            "bond_kind": "insurer_guarantee",
            "contributory_value_cents": 125000000,
            "bond_cents": 94000,
            "received_on": "2028-10-09",
        },
    ),
    (
        "general_average_expenditure",
        "allowed>examined",
        {
            "code": "GAE-30",
            "expense_kind": "salvage",
            "claimed_cents": 28400000,
            "allowed_cents": 26100000,
            "claimed_on": "2028-10-16",
        },
    ),
    (
        "general_average_contribution",
        "written_off>invoiced",
        {
            "code": "GAC-39",
            "contributor_kind": "cargo",
            "contribution_bp": 812,
            "contribution_cents": 3840000,
            "assessed_on": "2029-01-15",
        },
    ),
    (
        "general_average_salvage_award",
        "paid>arbitrated",
        {
            "code": "GASA-48",
            "salvor_name": "Ocean rescue consortium",
            "salved_value_cents": 640000000,
            "award_cents": 51200000,
            "awarded_on": "2028-12-11",
        },
    ),
    (
        "general_average_cargo_valuation",
        "revalued>valued",
        {
            "code": "GACV-57",
            "invoice_count": 842,
            "valued_cents": 1985000000,
            "valuation_cents": 176000,
            "valued_on": "2028-11-20",
        },
    ),
    (
        "general_average_adjustment_statement",
        "superseded>reviewed",
        {
            "code": "GAAS-66",
            "adjuster_name": "Harbour average adjusters",
            "page_count": 214,
            "statement_cents": 428000,
            "issued_on": "2029-01-10",
        },
    ),
    (
        "general_average_cash_deposit",
        "applied>received",
        {
            "code": "GACD-75",
            "deposit_cents": 9600000,
            "interest_bp": 240,
            "handling_cents": 38000,
            "received_on": "2028-10-12",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_general_average_adjustment_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_general_average_adjustment_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "general_average_case",
        {
            "reference": "GAA-104-R1",
            "casualty_kind": "fire",
            "freight_cents": 4860000,
        },
        {
            "reference": "GAA-104-R2",
            "casualty_kind": "grounding",
            "freight_cents": 3520000,
        },
    )
    child = seed(
        "general_average_bond",
        general_average_case=pid,
        code="GAB-21-R1",
        bond_kind="insurer_guarantee",
        contributory_value_cents=125000000,
        bond_cents=94000,
    )
    engine.transition(ACTOR, "general_average_bond", child["id"], "received")
    engine.transition(ACTOR, "general_average_bond", child["id"], "verified")
    engine.transition(ACTOR, "general_average_bond", child["id"], "released")
    seed(
        "general_average_expenditure",
        general_average_case=pid,
        code="GAE-30-R1",
        claimed_cents=28400000,
    )
    assert general_average_adjustment_pipeline(engine, ACTOR) == {
        "cases_by_state": {"declared": 1, "cancelled": 1},
        "general_average_bond_by_bond_kind": {"insurer_guarantee": 1},
        "general_average_expenditure_by_state": {"claimed": 1},
    }
    assert general_average_adjustment_by_casualty_kind(engine, ACTOR) == {
        "freight_cents_by_casualty_kind": {"fire": 4860000},
        "freight_total_cents": 8380000,
        "freight_known": 2,
    }
    assert general_average_adjustment_bond_costs(engine, ACTOR) == {
        "released_general_average_bond_totals": {
            "bond_cents": 94000,
            "contributory_value_cents": 125000000,
        },
        "claimed_cents_by_state": {"claimed": 28400000},
    }
