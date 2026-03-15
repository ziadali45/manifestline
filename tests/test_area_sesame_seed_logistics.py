"""Outcome tests for the sesame_seed_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("sesame_seed_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_sesame_seed_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
