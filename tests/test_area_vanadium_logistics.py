"""Outcome tests for the vanadium_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("vanadium_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_vanadium_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
