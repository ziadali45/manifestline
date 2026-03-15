"""Outcome tests for the flax_fibre_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("flax_fibre_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_flax_fibre_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
