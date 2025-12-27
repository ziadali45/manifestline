"""Outcome tests for the millet_trade_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("millet_trade_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_millet_trade_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
