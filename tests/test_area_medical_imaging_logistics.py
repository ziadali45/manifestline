"""Outcome tests for the medical_imaging_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("medical_imaging_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_medical_imaging_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
