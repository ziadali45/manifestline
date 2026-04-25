"""Outcome tests for the wind_turbine_component_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("wind_turbine_component_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_wind_turbine_component_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
