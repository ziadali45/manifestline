"""Outcome tests for the hydrogen_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_hydrogen_logistics import (
    hydrogen_logistics_bundle_costs,
    hydrogen_logistics_by_carrier_form,
    hydrogen_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "hydrogen_consignment",
        "delivered>filled",
        {
            "reference": "HYD-610",
            "carrier_form": "compressed_gas",
            "end_use": "refuelling",
            "vessel_count": 18,
            "freight_cents": 1860000,
            "ship_on": "2027-07-12",
        },
    ),
    (
        "hydrogen_tube_trailer_inspection",
        "passed>inspected",
        {
            "code": "HTT-23",
            "tube_count": 9,
            "wall_thickness_mm": 18,
            "defect_count": 1,
            "inspection_cents": 174000,
            "inspected_on": "2027-07-08",
        },
    ),
    (
        "hydrogen_liquefaction_batch",
        "dispatched>liquefied",
        {
            "code": "HLB-31",
            "feed_grams": 4200000,
            "boiloff_bp": 35,
            "tank_count": 2,
            "liquefaction_cents": 693000,
            "liquefied_on": "2027-07-10",
        },
    ),
    (
        "hydrogen_refuelling_delivery",
        "invoiced>routed",
        {
            "code": "HRD-48",
            "station_name": "Harbour Road refuelling station",
            "dispensed_grams": 380000,
            "hose_count": 2,
            "delivery_cents": 129000,
            "delivered_on": "2027-07-13",
        },
    ),
    (
        "hydrogen_leak_test",
        "passed>pressurised",
        {
            "code": "HLT-57",
            "method": "helium_sniffer",
            "joint_count": 42,
            "leak_rate_bp": 2,
            "test_cents": 86000,
            "tested_on": "2027-07-09",
        },
    ),
    (
        "hydrogen_boiloff_record",
        "closed>vented",
        {
            "code": "HBR-16",
            "vented_grams": 12500,
            "recovery_bp": 8800,
            "vent_count": 3,
            "handling_cents": 41000,
            "recorded_on": "2027-07-14",
        },
    ),
    (
        "hydrogen_cylinder_bundle",
        "returned>filled",
        {
            "code": "HCB-84",
            "valve_kind": "cga350",
            "cylinder_count": 16,
            "bundle_weight_grams": 960000,
            "bundle_cents": 238000,
            "filled_on": "2027-07-11",
        },
    ),
    (
        "hydrogen_purity_certificate",
        "certified>analysed",
        {
            "code": "HPC-39",
            "grade": "fuel_cell",
            "sample_count": 4,
            "impurity_bp": 5,
            "certificate_cents": 62000,
            "sampled_on": "2027-07-09",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_hydrogen_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_hydrogen_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "hydrogen_consignment",
        {
            "reference": "HYD-610-R1",
            "carrier_form": "compressed_gas",
            "end_use": "refuelling",
            "freight_cents": 1860000,
        },
        {
            "reference": "HYD-610-R2",
            "carrier_form": "liquid",
            "end_use": "refuelling",
            "freight_cents": 735000,
        },
    )
    child = seed(
        "hydrogen_cylinder_bundle",
        hydrogen_consignment=pid,
        code="HCB-84-R1",
        valve_kind="cga350",
        cylinder_count=16,
        bundle_cents=238000,
    )
    engine.transition(ACTOR, "hydrogen_cylinder_bundle", child["id"], "filled")
    engine.transition(ACTOR, "hydrogen_cylinder_bundle", child["id"], "valved")
    engine.transition(ACTOR, "hydrogen_cylinder_bundle", child["id"], "shipped")
    seed(
        "hydrogen_leak_test",
        hydrogen_consignment=pid,
        code="HLT-57-R1",
        method="helium_sniffer",
        test_cents=86000,
    )
    assert hydrogen_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "hydrogen_cylinder_bundle_by_valve_kind": {"cga350": 1},
        "hydrogen_leak_test_by_state": {"prepared": 1},
    }
    assert hydrogen_logistics_by_carrier_form(engine, ACTOR) == {
        "freight_cents_by_carrier_form": {"compressed_gas": 1860000},
        "freight_total_cents": 2595000,
        "freight_known": 2,
    }
    assert hydrogen_logistics_bundle_costs(engine, ACTOR) == {
        "shipped_hydrogen_cylinder_bundle_totals": {"bundle_cents": 238000, "cylinder_count": 16},
        "test_cents_by_state": {"prepared": 86000},
    }
