"""Outcome tests for the iron_ore_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("iron_ore_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_iron_ore_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
