"""Outcome tests for the crane_hire catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_crane_hire import (
    crane_hire_by_class,
    crane_hire_operator_costs,
    crane_hire_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "crane_hire_booking",
        "off_hired>quoted",
        {
            "reference": "CH-305",
            "crane_class": "mobile",
            "capacity_grams": 130000000,
            "boom_length_mm": 60000,
            "hire_cents": 4850000,
            "starts_on": "2027-12-06",
        },
    ),
    (
        "crane_hire_site_assessment",
        "approved>surveyed",
        {
            "code": "CHS-22",
            "access_route": "north gate, hardstanding B",
            "ground_pressure_kpa": 180,
            "overhead_obstructions": 2,
            "assessment_cents": 165000,
            "surveyed_on": "2027-11-29",
        },
    ),
    (
        "crane_hire_operator_assignment",
        "completed>assigned",
        {
            "code": "CHO-58",
            "operator_name": "D. Murphy",
            "licence_class": "cpcs_blue",
            "shift_hours": 10,
            "operator_cents": 68500,
            "shift_on": "2027-12-06",
        },
    ),
    (
        "crane_hire_ground_check",
        "passed>tested",
        {
            "code": "CHG-31",
            "mat_type": "steel_plate",
            "mat_count": 6,
            "settlement_mm": 4,
            "ground_cents": 92000,
            "checked_on": "2027-12-03",
        },
    ),
    (
        "crane_hire_rigging_kit",
        "returned>inspected",
        {
            "code": "CHR-74",
            "sling_type": "chain",
            "sling_count": 4,
            "rated_load_grams": 20000000,
            "rigging_cents": 54000,
            "issued_on": "2027-12-06",
        },
    ),
    (
        "crane_hire_exclusion_zone",
        "lifted>marked",
        {
            "code": "CHZ-17",
            "zone_radius_mm": 35000,
            "barrier_count": 42,
            "marshal_count": 3,
            "zone_cents": 38500,
            "marked_on": "2027-12-06",
        },
    ),
    (
        "crane_hire_wind_watch",
        "closed>monitoring",
        {
            "code": "CHW-40",
            "anemometer_height_mm": 52000,
            "gust_limit_kmh": 38,
            "peak_gust_kmh": 29,
            "watch_cents": 24000,
            "watched_on": "2027-12-06",
        },
    ),
    (
        "crane_hire_offhire_record",
        "closed>inspected",
        {
            "code": "CHD-66",
            "damage_items": 1,
            "fuel_bp": 6400,
            "overtime_hours": 3,
            "offhire_cents": 127500,
            "returned_on": "2027-12-11",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_crane_hire_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_crane_hire_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "crane_hire_booking",
        {"reference": "CH-R1", "crane_class": "mobile", "hire_cents": 4850000},
        {"reference": "CH-R2", "crane_class": "tower", "hire_cents": 9200000},
    )
    child = seed(
        "crane_hire_operator_assignment",
        crane_hire_booking=pid,
        code="CHO-R1",
        operator_name="D. Murphy",
        licence_class="cpcs_blue",
        shift_hours=10,
        operator_cents=68500,
    )
    engine.transition(ACTOR, "crane_hire_operator_assignment", child["id"], "assigned")
    engine.transition(ACTOR, "crane_hire_operator_assignment", child["id"], "briefed")
    engine.transition(ACTOR, "crane_hire_operator_assignment", child["id"], "on_shift")
    seed(
        "crane_hire_rigging_kit",
        crane_hire_booking=pid,
        code="CHR-R1",
        sling_type="chain",
        rigging_cents=54000,
    )
    assert crane_hire_pipeline(engine, ACTOR) == {
        "bookings_by_state": {"enquired": 1, "cancelled": 1},
        "rigging_kits_by_type": {"chain": 1},
        "operator_assignments_by_state": {"on_shift": 1},
    }
    assert crane_hire_by_class(engine, ACTOR) == {
        "hire_cents_by_class": {"mobile": 4850000},
        "hire_total_cents": 14050000,
        "hire_known": 2,
    }
    assert crane_hire_operator_costs(engine, ACTOR) == {
        "on_shift_totals": {"operator_cents": 68500, "shift_hours": 10},
        "rigging_cents_by_state": {"requested": 54000},
    }
