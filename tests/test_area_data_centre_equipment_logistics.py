"""Outcome tests for the data_centre_equipment_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("data_centre_equipment_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_data_centre_equipment_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
