"""Outcome tests for the lead_concentrate_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("lead_concentrate_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_lead_concentrate_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
