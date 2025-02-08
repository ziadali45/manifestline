"""Outcome tests for the rail_wagon_leasing catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_rail_wagon_leasing import (
    rail_wagon_leasing_by_wagon_kind,
    rail_wagon_leasing_maintenance_costs,
    rail_wagon_leasing_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "rail_wagon_lease",
        "returned>inspected",
        {
            "reference": "RWL-190",
            "wagon_kind": "tank",
            "lease_term": "annual",
            "wagon_count": 36,
            "freight_cents": 4860000,
            "ship_on": "2027-11-15",
        },
    ),
    (
        "rail_wagon_inspection",
        "passed>inspected",
        {
            "code": "RWI-44",
            "depot_name": "North yard depot",
            "bogie_count": 72,
            "defect_count": 5,
            "inspection_cents": 286000,
            "inspected_on": "2027-11-12",
        },
    ),
    (
        "rail_wagon_maintenance_job",
        "completed>in_workshop",
        {
            "code": "RWM-71",
            "job_kind": "brake",
            "parts_count": 148,
            "maintenance_cents": 612000,
            "started_on": "2027-11-13",
        },
    ),
    (
        "rail_wagon_hire_invoice",
        "paid>issued",
        {
            "code": "RWH-26",
            "billing_period": "2027-11",
            "hire_day_count": 1080,
            "invoice_cents": 1944000,
            "issued_on": "2027-11-30",
        },
    ),
    (
        "rail_wagon_relocation",
        "uncoupled>coupled",
        {
            "code": "RWR-58",
            "route_name": "North yard to port siding",
            "shunting_count": 9,
            "relocation_cents": 338000,
            "moved_on": "2027-11-16",
        },
    ),
    (
        "rail_wagon_damage_report",
        "repaired>assessed",
        {
            "code": "RWD-83",
            "cause": "loading",
            "damage_count": 3,
            "repair_cents": 425000,
            "reported_on": "2027-11-17",
        },
    ),
    (
        "rail_wagon_cleaning_certificate",
        "certified>cleaned",
        {
            "code": "RWC-37",
            "cleaning_kind": "steam",
            "residue_bp": 45,
            "cleaning_cents": 198000,
            "cleaned_on": "2027-11-14",
        },
    ),
    (
        "rail_wagon_availability_slot",
        "confirmed>reserved",
        {
            "code": "RWA-65",
            "slot_count": 12,
            "idle_day_count": 84,
            "reservation_cents": 96000,
            "offered_on": "2027-11-18",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_rail_wagon_leasing_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_rail_wagon_leasing_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "rail_wagon_lease",
        {
            "reference": "RWL-190-R1",
            "wagon_kind": "tank",
            "lease_term": "annual",
            "freight_cents": 4860000,
        },
        {
            "reference": "RWL-190-R2",
            "wagon_kind": "hopper",
            "lease_term": "annual",
            "freight_cents": 2940000,
        },
    )
    child = seed(
        "rail_wagon_maintenance_job",
        rail_wagon_lease=pid,
        code="RWM-71-R1",
        job_kind="brake",
        parts_count=148,
        maintenance_cents=612000,
    )
    engine.transition(ACTOR, "rail_wagon_maintenance_job", child["id"], "in_workshop")
    engine.transition(ACTOR, "rail_wagon_maintenance_job", child["id"], "completed")
    seed(
        "rail_wagon_inspection",
        rail_wagon_lease=pid,
        code="RWI-44-R1",
        depot_name="North yard depot",
        inspection_cents=286000,
    )
    assert rail_wagon_leasing_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "rail_wagon_maintenance_job_by_job_kind": {"brake": 1},
        "rail_wagon_inspection_by_state": {"scheduled": 1},
    }
    assert rail_wagon_leasing_by_wagon_kind(engine, ACTOR) == {
        "freight_cents_by_wagon_kind": {"tank": 4860000},
        "freight_total_cents": 7800000,
        "freight_known": 2,
    }
    assert rail_wagon_leasing_maintenance_costs(engine, ACTOR) == {
        "completed_rail_wagon_maintenance_job_totals": {
            "maintenance_cents": 612000,
            "parts_count": 148,
        },
        "inspection_cents_by_state": {"scheduled": 286000},
    }
