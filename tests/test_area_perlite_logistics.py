"""Outcome tests for the perlite_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("perlite_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_perlite_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
