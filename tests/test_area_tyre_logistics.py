"""Outcome tests for the tyre_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_tyre_logistics import (
    tyre_logistics_by_tyre_class,
    tyre_logistics_inspection_costs,
    tyre_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "tyre_consignment",
        "delivered>loaded",
        {
            "reference": "TYR-710",
            "tyre_class": "passenger",
            "season": "all_season",
            "pallet_count": 26,
            "freight_cents": 1240000,
            "ship_on": "2027-08-03",
        },
    ),
    (
        "tyre_batch_inspection",
        "passed>inspected",
        {
            "code": "TBI-41",
            "method": "shearography",
            "sample_count": 120,
            "tread_depth_mm": 8,
            "defect_count": 3,
            "inspection_cents": 92000,
            "inspected_on": "2027-08-01",
        },
    ),
    (
        "tyre_retread_run",
        "dispatched>buffed",
        {
            "code": "TRR-18",
            "casing_count": 340,
            "tread_rubber_grams": 2850000,
            "reject_bp": 180,
            "retread_cents": 410000,
            "cured_on": "2027-08-05",
        },
    ),
    (
        "tyre_warehouse_allocation",
        "shipped>reserved",
        {
            "code": "TWA-27",
            "warehouse_name": "Northgate tyre depot",
            "bay_count": 14,
            "pallet_positions": 86,
            "occupancy_bp": 7400,
            "allocation_cents": 67000,
            "allocated_on": "2027-08-02",
        },
    ),
    (
        "tyre_disposal_certificate",
        "recycled>certified",
        {
            "code": "TDC-09",
            "recycler_name": "Circular Rubber Recovery",
            "scrap_grams": 9200000,
            "recovery_bp": 8600,
            "disposal_cents": 135000,
            "certified_on": "2027-08-07",
        },
    ),
    (
        "tyre_pressure_sensor_batch",
        "shipped>paired",
        {
            "code": "TPS-63",
            "valve_kind": "metal",
            "sensor_count": 480,
            "battery_bp": 9200,
            "sensor_cents": 154000,
            "tested_on": "2027-08-04",
        },
    ),
    (
        "tyre_fleet_fitting",
        "invoiced>fitted",
        {
            "code": "TFF-52",
            "fleet_name": "Harbour Logistics fleet",
            "wheel_count": 64,
            "stud_count": 640,
            "fitting_cents": 88000,
            "fitted_on": "2027-08-06",
        },
    ),
    (
        "tyre_warranty_claim",
        "paid>assessed",
        {
            "code": "TWC-34",
            "claim_kind": "treadwear",
            "claimed_count": 12,
            "wear_bp": 6800,
            "claim_cents": 46000,
            "filed_on": "2027-08-08",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_tyre_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_tyre_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "tyre_consignment",
        {
            "reference": "TYR-710-R1",
            "tyre_class": "passenger",
            "season": "all_season",
            "freight_cents": 1240000,
        },
        {
            "reference": "TYR-710-R2",
            "tyre_class": "truck",
            "season": "winter",
            "freight_cents": 486000,
        },
    )
    child = seed(
        "tyre_batch_inspection",
        tyre_consignment=pid,
        code="TBI-41-R1",
        method="shearography",
        sample_count=120,
        inspection_cents=92000,
    )
    engine.transition(ACTOR, "tyre_batch_inspection", child["id"], "inspected")
    engine.transition(ACTOR, "tyre_batch_inspection", child["id"], "passed")
    seed(
        "tyre_warranty_claim",
        tyre_consignment=pid,
        code="TWC-34-R1",
        claim_kind="treadwear",
        claim_cents=46000,
    )
    assert tyre_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "tyre_batch_inspection_by_method": {"shearography": 1},
        "tyre_warranty_claim_by_state": {"filed": 1},
    }
    assert tyre_logistics_by_tyre_class(engine, ACTOR) == {
        "freight_cents_by_tyre_class": {"passenger": 1240000},
        "freight_total_cents": 1726000,
        "freight_known": 2,
    }
    assert tyre_logistics_inspection_costs(engine, ACTOR) == {
        "passed_tyre_batch_inspection_totals": {"inspection_cents": 92000, "sample_count": 120},
        "claim_cents_by_state": {"filed": 46000},
    }
