"""Outcome tests for the rail_rolling_stock_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("rail_rolling_stock_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_rail_rolling_stock_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
