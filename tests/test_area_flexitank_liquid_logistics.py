"""Outcome tests for the flexitank_liquid_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_flexitank_liquid_logistics import (
    flexitank_liquid_logistics_by_liquid_kind,
    flexitank_liquid_logistics_disposal_costs,
    flexitank_liquid_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "flexitank_shipment",
        "discharged>fitted",
        {
            "reference": "FLX-267",
            "liquid_kind": "base_oil",
            "tank_count": 36,
            "freight_cents": 1970000,
            "load_on": "2028-08-07",
        },
    ),
    (
        "flexitank_installation",
        "approved>fitted",
        {
            "code": "FTI-18",
            "container_count": 36,
            "bulkhead_fitted": True,
            "installation_cents": 162000,
            "fitted_on": "2028-08-05",
        },
    ),
    (
        "flexitank_loading_record",
        "sealed>loading",
        {
            "code": "FTLR-27",
            "loaded_grams": 864000000,
            "fill_share_bp": 9650,
            "loading_cents": 148000,
            "loaded_on": "2028-08-07",
        },
    ),
    (
        "flexitank_container_suitability_check",
        "repaired>checked",
        {
            "code": "FTCS-36",
            "checked_count": 36,
            "defect_count": 2,
            "check_cents": 57000,
            "checked_on": "2028-08-04",
        },
    ),
    (
        "flexitank_heating_pad_order",
        "completed>fitted",
        {
            "code": "FTHP-45",
            "pad_count": 36,
            "target_temp_c": 55,
            "heating_cents": 99000,
            "ordered_on": "2028-08-06",
        },
    ),
    (
        "flexitank_discharge_record",
        "heel_measured>discharging",
        {
            "code": "FTDR-54",
            "discharged_grams": 851000000,
            "heel_grams": 13000000,
            "discharge_cents": 121000,
            "discharged_on": "2028-09-02",
        },
    ),
    (
        "flexitank_disposal_certificate",
        "rejected>recycled",
        {
            "code": "FTDC-63",
            "disposal_kind": "recycled",
            "tank_count": 36,
            "disposal_cents": 76000,
            "collected_on": "2028-09-03",
        },
    ),
    (
        "flexitank_leak_incident",
        "escalated>contained",
        {
            "code": "FTLI-72",
            "leaked_grams": 420000,
            "cleanup_cents": 88000,
            "reported_on": "2028-08-19",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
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
