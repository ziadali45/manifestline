"""Outcome tests for the aircraft_engines catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_aircraft_engines import (
    aircraft_engines_by_family,
    aircraft_engines_pipeline,
    aircraft_engines_stand_costs,
)

BEHAVIOUR_CASES = (
    (
        "aero_engine_consignment",
        "delivered>prepared",
        {
            "reference": "AE-720",
            "engine_family": "turbofan",
            "thrust_class": "narrowbody",
            "module_count": 5,
            "dry_weight_grams": 2400000,
            "freight_cents": 2750000,
            "ships_on": "2027-11-08",
        },
    ),
    (
        "aero_engine_stand_allocation",
        "returned>allocated",
        {
            "code": "AES-14",
            "stand_type": "transport_stand",
            "stand_weight_grams": 1450000,
            "caster_count": 4,
            "stand_cents": 390000,
            "allocated_on": "2027-11-03",
        },
    ),
    (
        "aero_engine_borescope_report",
        "accepted>scoped",
        {
            "code": "AEB-28",
            "inspection_stage": "pre_dispatch",
            "blade_defect_count": 2,
            "ports_inspected": 18,
            "borescope_cents": 265000,
            "scoped_on": "2027-11-01",
        },
    ),
    (
        "aero_engine_preservation_record",
        "expired>inhibited",
        {
            "code": "AEP-61",
            "method": "oil_inhibition",
            "humidity_bp": 3200,
            "desiccant_bags": 40,
            "preservation_cents": 118000,
            "preserved_on": "2027-11-05",
        },
    ),
    (
        "aero_engine_export_clearance",
        "expired>screened",
        {
            "code": "AEC-37",
            "control_regime": "dual_use",
            "licence_valid_days": 365,
            "screening_hits": 0,
            "clearance_cents": 94000,
            "licensed_on": "2027-10-27",
        },
    ),
    (
        "aero_engine_shock_monitor",
        "downloaded>armed",
        {
            "code": "AEM-83",
            "device_type": "shock_tilt",
            "tilt_threshold_bp": 4500,
            "battery_bp": 9600,
            "monitor_cents": 47500,
            "fitted_on": "2027-11-07",
        },
    ),
    (
        "aero_engine_test_cell_slot",
        "passed>booked",
        {
            "code": "AET-19",
            "test_type": "acceptance",
            "run_minutes": 95,
            "fuel_burn_grams": 1850000,
            "test_cents": 1240000,
            "tested_on": "2027-11-15",
        },
    ),
    (
        "aero_engine_release_note",
        "superseded>signed",
        {
            "code": "AER-46",
            "release_form": "dual_release",
            "certifying_staff": "J. Okafor",
            "page_count": 12,
            "release_cents": 28500,
            "issued_on": "2027-11-16",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_aircraft_engines_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_aircraft_engines_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "aero_engine_consignment",
        {
            "reference": "AE-R1",
            "engine_family": "turbofan",
            "thrust_class": "narrowbody",
            "freight_cents": 2750000,
        },
        {
            "reference": "AE-R2",
            "engine_family": "turboprop",
            "thrust_class": "regional",
            "freight_cents": 1680000,
        },
    )
    child = seed(
        "aero_engine_stand_allocation",
        aero_engine_consignment=pid,
        code="AES-R1",
        stand_type="transport_stand",
        caster_count=4,
        stand_cents=390000,
    )
    engine.transition(ACTOR, "aero_engine_stand_allocation", child["id"], "allocated")
    engine.transition(ACTOR, "aero_engine_stand_allocation", child["id"], "inspected")
    engine.transition(ACTOR, "aero_engine_stand_allocation", child["id"], "in_use")
    seed(
        "aero_engine_test_cell_slot",
        aero_engine_consignment=pid,
        code="AET-R1",
        test_type="acceptance",
        test_cents=1240000,
    )
    assert aircraft_engines_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "stands_by_type": {"transport_stand": 1},
        "test_slots_by_state": {"requested": 1},
    }
    assert aircraft_engines_by_family(engine, ACTOR) == {
        "freight_cents_by_family": {"turbofan": 2750000},
        "freight_total_cents": 4430000,
        "freight_known": 2,
    }
    assert aircraft_engines_stand_costs(engine, ACTOR) == {
        "in_use_stand_totals": {"stand_cents": 390000, "caster_count": 4},
        "test_cents_by_state": {"requested": 1240000},
    }
