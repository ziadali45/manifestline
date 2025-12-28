"""Outcome tests for the silica_sand_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("silica_sand_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_silica_sand_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
