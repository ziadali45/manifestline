"""Outcome tests for the sisal_fibre_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("sisal_fibre_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_sisal_fibre_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
