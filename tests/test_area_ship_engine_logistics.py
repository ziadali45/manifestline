"""Outcome tests for the ship_engine_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("ship_engine_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_ship_engine_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
