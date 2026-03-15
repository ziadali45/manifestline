"""Outcome tests for the chickpea_trade_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("chickpea_trade_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_chickpea_trade_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
