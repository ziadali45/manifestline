"""Outcome tests for the satellite_freight catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_satellite_freight import (
    satellite_freight_by_mission_class,
    satellite_freight_launch_slot_costs,
    satellite_freight_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "satellite_consignment",
        "launched>cleanroom_packed",
        {
            "reference": "SAT-220",
            "mission_class": "leo",
            "payload_kind": "satellite",
            "module_count": 3,
            "freight_cents": 48600000,
            "ship_on": "2027-10-04",
        },
    ),
    (
        "satellite_cleanroom_pack",
        "opened>purged",
        {
            "code": "SCP-11",
            "cleanliness": "iso6",
            "bag_count": 5,
            "humidity_bp": 3200,
            "pack_cents": 915000,
            "sealed_on": "2027-10-02",
        },
    ),
    (
        "satellite_shock_logger",
        "archived>recording",
        {
            "code": "SSL-28",
            "logger_position": "base ring aft face",
            "sample_count": 86400,
            "alarm_count": 2,
            "logger_cents": 184000,
            "armed_on": "2027-10-03",
        },
    ),
    (
        "satellite_propellant_drum",
        "returned>filled",
        {
            "code": "SPD-36",
            "propellant": "xenon",
            "drum_count": 2,
            "drum_weight_grams": 84000,
            "propellant_cents": 3375000,
            "certified_on": "2027-09-27",
        },
    ),
    (
        "satellite_ground_kit",
        "commissioned>tested",
        {
            "code": "SGK-44",
            "kit_kind": "antenna",
            "antenna_diameter_mm": 7400,
            "crate_count": 7,
            "kit_cents": 2680000,
            "installed_on": "2027-10-11",
        },
    ),
    (
        "satellite_launch_slot",
        "released>confirmed",
        {
            "code": "SLS-63",
            "vehicle": "rideshare",
            "mass_grams": 485000,
            "fairing_diameter_mm": 2600,
            "slot_cents": 19500000,
            "launch_on": "2027-11-18",
        },
    ),
    (
        "satellite_thermal_cover",
        "stored>fitted",
        {
            "code": "STC-17",
            "material": "mli",
            "panel_count": 24,
            "thickness_mm": 12,
            "cover_cents": 1260000,
            "fitted_on": "2027-09-30",
        },
    ),
    (
        "satellite_recovery_plan",
        "closed>approved",
        {
            "code": "SRP-52",
            "scenario": "transport_accident",
            "crew_count": 9,
            "response_minutes": 45,
            "plan_cents": 390000,
            "exercised_on": "2027-09-24",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_satellite_freight_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_satellite_freight_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "satellite_consignment",
        {
            "reference": "SAT-220-R1",
            "mission_class": "leo",
            "payload_kind": "satellite",
            "freight_cents": 48600000,
        },
        {
            "reference": "SAT-220-R2",
            "mission_class": "geo",
            "payload_kind": "satellite",
            "freight_cents": 12400000,
        },
    )
    child = seed(
        "satellite_launch_slot",
        satellite_consignment=pid,
        code="SLS-63-R1",
        vehicle="rideshare",
        mass_grams=485000,
        slot_cents=19500000,
    )
    engine.transition(ACTOR, "satellite_launch_slot", child["id"], "confirmed")
    engine.transition(ACTOR, "satellite_launch_slot", child["id"], "manifested")
    seed(
        "satellite_cleanroom_pack",
        satellite_consignment=pid,
        code="SCP-11-R1",
        cleanliness="iso6",
        pack_cents=915000,
    )
    assert satellite_freight_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "satellite_launch_slot_by_vehicle": {"rideshare": 1},
        "satellite_cleanroom_pack_by_state": {"prepared": 1},
    }
    assert satellite_freight_by_mission_class(engine, ACTOR) == {
        "freight_cents_by_mission_class": {"leo": 48600000},
        "freight_total_cents": 61000000,
        "freight_known": 2,
    }
    assert satellite_freight_launch_slot_costs(engine, ACTOR) == {
        "manifested_satellite_launch_slot_totals": {"slot_cents": 19500000, "mass_grams": 485000},
        "pack_cents_by_state": {"prepared": 915000},
    }
