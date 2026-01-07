"""Outcome tests for the general_average_adjustment catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_general_average_adjustment import (
    general_average_adjustment_bond_costs,
    general_average_adjustment_by_casualty_kind,
    general_average_adjustment_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("general_average_adjustment")


@area_cases(BEHAVIOUR_CASES)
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
