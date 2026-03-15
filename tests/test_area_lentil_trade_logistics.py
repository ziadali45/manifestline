"""Outcome tests for the lentil_trade_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("lentil_trade_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_lentil_trade_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
