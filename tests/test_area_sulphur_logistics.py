"""Outcome tests for the sulphur_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("sulphur_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_sulphur_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
