"""Outcome tests for the inland_container_depot catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_inland_container_depot import (
    inland_container_depot_by_container_kind,
    inland_container_depot_lift_costs,
    inland_container_depot_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "inland_depot_consignment",
        "dispatched>received",
        {
            "reference": "ICD-720",
            "container_kind": "dry",
            "transport_mode": "rail",
            "container_count": 36,
            "freight_cents": 1980000,
            "arrival_on": "2027-09-02",
        },
    ),
    (
        "inland_depot_gate_move",
        "checked_out>checked_in",
        {
            "code": "IDG-41",
            "gate_name": "Gate four",
            "slot_count": 5,
            "dwell_bp": 1860,
            "gate_cents": 26400,
            "moved_on": "2027-09-03",
        },
    ),
    (
        "inland_depot_yard_slot",
        "released>occupied",
        {
            "code": "IDY-17",
            "block_name": "Block C row nine",
            "capacity_count": 48,
            "clearance_mm": 6500,
            "slot_cents": 31200,
            "allocated_on": "2027-09-04",
        },
    ),
    (
        "inland_depot_lift",
        "completed>lifted",
        {
            "code": "IDL-58",
            "crane_kind": "reach_stacker",
            "lift_count": 12,
            "load_grams": 21600000,
            "lift_cents": 72800,
            "lifted_on": "2027-09-05",
        },
    ),
    (
        "inland_depot_customs_hold",
        "released>examined",
        {
            "code": "IDH-23",
            "hold_reason": "scanning",
            "document_count": 7,
            "examination_bp": 2500,
            "hold_cents": 44900,
            "placed_on": "2027-09-06",
        },
    ),
    (
        "inland_depot_reefer_check",
        "unplugged>plugged",
        {
            "code": "IDR-66",
            "probe_count": 4,
            "excursion_bp": 180,
            "plug_count": 9,
            "check_cents": 15800,
            "checked_on": "2027-09-07",
        },
    ),
    (
        "inland_depot_repair_estimate",
        "completed>approved",
        {
            "code": "IDE-31",
            "damage_kind": "door",
            "panel_count": 3,
            "steel_grams": 84000,
            "estimate_cents": 96700,
            "estimated_on": "2027-09-08",
        },
    ),
    (
        "inland_depot_storage_invoice",
        "paid>issued",
        {
            "code": "IDS-79",
            "storage_day_count": 17,
            "free_day_count": 5,
            "occupancy_bp": 6830,
            "storage_cents": 53400,
            "issued_on": "2027-09-09",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_inland_container_depot_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_inland_container_depot_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "inland_depot_consignment",
        {
            "reference": "ICD-720-R1",
            "container_kind": "dry",
            "transport_mode": "rail",
            "freight_cents": 1980000,
        },
        {
            "reference": "ICD-720-R2",
            "container_kind": "reefer",
            "transport_mode": "rail",
            "freight_cents": 845000,
        },
    )
    child = seed(
        "inland_depot_lift",
        inland_depot_consignment=pid,
        code="IDL-58-R1",
        crane_kind="reach_stacker",
        lift_count=12,
        lift_cents=72800,
    )
    engine.transition(ACTOR, "inland_depot_lift", child["id"], "lifted")
    engine.transition(ACTOR, "inland_depot_lift", child["id"], "placed")
    engine.transition(ACTOR, "inland_depot_lift", child["id"], "completed")
    seed(
        "inland_depot_customs_hold",
        inland_depot_consignment=pid,
        code="IDH-23-R1",
        hold_reason="scanning",
        hold_cents=44900,
    )
    assert inland_container_depot_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "inland_depot_lift_by_crane_kind": {"reach_stacker": 1},
        "inland_depot_customs_hold_by_state": {"placed": 1},
    }
    assert inland_container_depot_by_container_kind(engine, ACTOR) == {
        "freight_cents_by_container_kind": {"dry": 1980000},
        "freight_total_cents": 2825000,
        "freight_known": 2,
    }
    assert inland_container_depot_lift_costs(engine, ACTOR) == {
        "completed_inland_depot_lift_totals": {"lift_cents": 72800, "lift_count": 12},
        "hold_cents_by_state": {"placed": 44900},
    }
