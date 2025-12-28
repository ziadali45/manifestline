"""Outcome tests for the kaolin_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("kaolin_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_kaolin_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
