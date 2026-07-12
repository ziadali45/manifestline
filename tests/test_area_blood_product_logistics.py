"""Outcome tests for the blood_product_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("blood_product_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_blood_product_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
