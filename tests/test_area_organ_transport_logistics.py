"""Outcome tests for the organ_transport_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("organ_transport_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_organ_transport_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
