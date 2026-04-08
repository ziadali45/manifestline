"""Outcome tests for the pineapple_export_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("pineapple_export_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_pineapple_export_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
