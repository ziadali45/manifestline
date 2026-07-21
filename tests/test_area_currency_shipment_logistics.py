"""Outcome tests for the currency_shipment_logistics catalogue area."""

from conftest import area_cases, guide_behaviour_cases

BEHAVIOUR_CASES = guide_behaviour_cases("currency_shipment_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_currency_shipment_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
