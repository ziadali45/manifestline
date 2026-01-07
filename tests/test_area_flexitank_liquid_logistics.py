"""Outcome tests for the flexitank_liquid_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_flexitank_liquid_logistics import (
    flexitank_liquid_logistics_by_liquid_kind,
    flexitank_liquid_logistics_disposal_costs,
    flexitank_liquid_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("flexitank_liquid_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_flexitank_liquid_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_flexitank_liquid_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "flexitank_shipment",
        {
            "reference": "FLX-267-R1",
            "liquid_kind": "base_oil",
            "freight_cents": 1970000,
        },
        {
            "reference": "FLX-267-R2",
            "liquid_kind": "latex",
            "freight_cents": 1430000,
        },
    )
    child = seed(
        "flexitank_disposal_certificate",
        flexitank_shipment=pid,
        code="FTDC-63-R1",
        disposal_kind="recycled",
        tank_count=36,
        disposal_cents=76000,
    )
    engine.transition(ACTOR, "flexitank_disposal_certificate", child["id"], "recycled")
    engine.transition(ACTOR, "flexitank_disposal_certificate", child["id"], "certified")
    seed(
        "flexitank_container_suitability_check",
        flexitank_shipment=pid,
        code="FTCS-36-R1",
        check_cents=57000,
    )
    assert flexitank_liquid_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "cancelled": 1},
        "flexitank_disposal_certificate_by_disposal_kind": {"recycled": 1},
        "flexitank_container_suitability_check_by_state": {"scheduled": 1},
    }
    assert flexitank_liquid_logistics_by_liquid_kind(engine, ACTOR) == {
        "freight_cents_by_liquid_kind": {"base_oil": 1970000},
        "freight_total_cents": 3400000,
        "freight_known": 2,
    }
    assert flexitank_liquid_logistics_disposal_costs(engine, ACTOR) == {
        "certified_flexitank_disposal_certificate_totals": {
            "disposal_cents": 76000,
            "tank_count": 36,
        },
        "check_cents_by_state": {"scheduled": 57000},
    }
