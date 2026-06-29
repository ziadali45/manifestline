"""Outcome tests for the bitumen_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("bitumen_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_bitumen_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
