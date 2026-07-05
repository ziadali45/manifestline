"""Outcome tests for the vaccine_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("vaccine_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_vaccine_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
