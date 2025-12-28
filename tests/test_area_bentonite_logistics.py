"""Outcome tests for the bentonite_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("bentonite_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_bentonite_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
