"""Outcome tests for the dry_dock_operations catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_dry_dock_operations import (
    dry_dock_operations_by_vessel_kind,
    dry_dock_operations_coating_costs,
    dry_dock_operations_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "drydock_booking",
        "departed>surveyed",
        {
            "reference": "DDO-150",
            "vessel_kind": "bulk_carrier",
            "dock_kind": "graving",
            "displacement_grams": 42000000000,
            "freight_cents": 8450000,
            "dock_on": "2027-10-04",
        },
    ),
    (
        "drydock_blocking_plan",
        "removed>placed",
        {
            "code": "DDB-12",
            "block_count": 84,
            "block_height_mm": 1800,
            "timber_grams": 9600000,
            "blocking_cents": 412000,
            "placed_on": "2027-10-05",
        },
    ),
    (
        "drydock_hull_survey",
        "passed>surveyed",
        {
            "code": "DDH-47",
            "plate_count": 132,
            "wastage_bp": 640,
            "reading_count": 480,
            "survey_cents": 286000,
            "surveyed_on": "2027-10-06",
        },
    ),
    (
        "drydock_coating_run",
        "cured>blasted",
        {
            "code": "DDC-29",
            "coating_kind": "antifouling",
            "panel_count": 58,
            "paint_grams": 1240000,
            "coating_cents": 693000,
            "coated_on": "2027-10-07",
        },
    ),
    (
        "drydock_propeller_repair",
        "refitted>inspected",
        {
            "code": "DDP-73",
            "blade_count": 5,
            "pitch_mm": 6200,
            "bronze_grams": 380000,
            "repair_cents": 518000,
            "removed_on": "2027-10-08",
        },
    ),
    (
        "drydock_ballast_discharge",
        "discharged>pumped",
        {
            "code": "DDA-36",
            "tank_count": 11,
            "discharge_grams": 890000000,
            "treatment_bp": 9650,
            "discharge_cents": 174000,
            "pumped_on": "2027-10-09",
        },
    ),
    (
        "drydock_scaffold_permit",
        "closed>inspected",
        {
            "code": "DDS-64",
            "bay_count": 26,
            "platform_height_mm": 14500,
            "tie_count": 140,
            "permit_cents": 92000,
            "issued_on": "2027-10-10",
        },
    ),
    (
        "drydock_refloat_check",
        "passed>flooded",
        {
            "code": "DDR-85",
            "gate_count": 2,
            "leak_bp": 45,
            "pump_count": 6,
            "check_cents": 137000,
            "checked_on": "2027-10-11",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_dry_dock_operations_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_dry_dock_operations_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "drydock_booking",
        {
            "reference": "DDO-150-R1",
            "vessel_kind": "bulk_carrier",
            "dock_kind": "graving",
            "freight_cents": 8450000,
        },
        {
            "reference": "DDO-150-R2",
            "vessel_kind": "tanker",
            "dock_kind": "graving",
            "freight_cents": 3920000,
        },
    )
    child = seed(
        "drydock_coating_run",
        drydock_booking=pid,
        code="DDC-29-R1",
        coating_kind="antifouling",
        panel_count=58,
        coating_cents=693000,
    )
    engine.transition(ACTOR, "drydock_coating_run", child["id"], "blasted")
    engine.transition(ACTOR, "drydock_coating_run", child["id"], "primed")
    engine.transition(ACTOR, "drydock_coating_run", child["id"], "coated")
    engine.transition(ACTOR, "drydock_coating_run", child["id"], "cured")
    seed(
        "drydock_hull_survey",
        drydock_booking=pid,
        code="DDH-47-R1",
        survey_cents=286000,
    )
    assert dry_dock_operations_pipeline(engine, ACTOR) == {
        "bookings_by_state": {"booked": 1, "cancelled": 1},
        "drydock_coating_run_by_coating_kind": {"antifouling": 1},
        "drydock_hull_survey_by_state": {"scheduled": 1},
    }
    assert dry_dock_operations_by_vessel_kind(engine, ACTOR) == {
        "freight_cents_by_vessel_kind": {"bulk_carrier": 8450000},
        "freight_total_cents": 12370000,
        "freight_known": 2,
    }
    assert dry_dock_operations_coating_costs(engine, ACTOR) == {
        "cured_drydock_coating_run_totals": {"coating_cents": 693000, "panel_count": 58},
        "survey_cents_by_state": {"scheduled": 286000},
    }
