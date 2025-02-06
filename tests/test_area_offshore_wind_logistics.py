"""Outcome tests for the offshore_wind_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_offshore_wind_logistics import (
    offshore_wind_logistics_blade_lift_costs,
    offshore_wind_logistics_by_turbine_model,
    offshore_wind_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "offshore_wind_campaign",
        "demobilised>mobilised",
        {
            "reference": "OWC-610",
            "turbine_model": "vestas_v236",
            "site_zone": "north_sea",
            "turbine_count": 24,
            "freight_cents": 4820000,
            "sail_on": "2027-08-03",
        },
    ),
    (
        "offshore_wind_blade_lift",
        "inspected>rigged",
        {
            "code": "OWB-23",
            "crane_kind": "jackup_crane",
            "blade_length_mm": 115000,
            "lift_weight_grams": 42000000,
            "sling_count": 4,
            "lift_cents": 286000,
            "lifted_on": "2027-08-05",
        },
    ),
    (
        "offshore_wind_nacelle_delivery",
        "stored>sailed",
        {
            "code": "OWN-31",
            "deck_name": "Main deck bay 2",
            "nacelle_weight_grams": 412000000,
            "sea_fastening_count": 12,
            "delivery_cents": 534000,
            "berthed_on": "2027-08-06",
        },
    ),
    (
        "offshore_wind_foundation_install",
        "accepted>piled",
        {
            "code": "OWF-48",
            "pile_diameter_mm": 8000,
            "grout_grams": 96000000,
            "hammer_blow_count": 2840,
            "install_cents": 918000,
            "piled_on": "2027-08-07",
        },
    ),
    (
        "offshore_wind_crew_transfer_run",
        "returned>boarded",
        {
            "code": "OWT-57",
            "vessel_name": "Wave Sentinel",
            "passenger_count": 18,
            "transfer_height_mm": 4200,
            "run_cents": 64000,
            "sailed_on": "2027-08-08",
        },
    ),
    (
        "offshore_wind_cable_pull_in",
        "energised>pulled",
        {
            "code": "OWP-16",
            "cable_length_mm": 85000000,
            "conductor_count": 3,
            "armour_wire_count": 96,
            "pull_in_cents": 412000,
            "pulled_on": "2027-08-09",
        },
    ),
    (
        "offshore_wind_scour_protection",
        "verified>rock_dumped",
        {
            "code": "OWS-84",
            "rock_grams": 124000000,
            "layer_thickness_mm": 750,
            "barge_load_count": 6,
            "placement_cents": 298000,
            "dumped_on": "2027-08-10",
        },
    ),
    (
        "offshore_wind_weather_window",
        "closed>confirmed",
        {
            "code": "OWW-39",
            "limit_kind": "wave_height",
            "wave_limit_mm": 2000,
            "window_hour_count": 36,
            "standby_cents": 87000,
            "forecast_on": "2027-08-04",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_offshore_wind_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_offshore_wind_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "offshore_wind_campaign",
        {
            "reference": "OWC-610-R1",
            "turbine_model": "vestas_v236",
            "site_zone": "north_sea",
            "freight_cents": 4820000,
        },
        {
            "reference": "OWC-610-R2",
            "turbine_model": "siemens_sg14",
            "site_zone": "north_sea",
            "freight_cents": 1190000,
        },
    )
    child = seed(
        "offshore_wind_blade_lift",
        offshore_wind_campaign=pid,
        code="OWB-23-R1",
        crane_kind="jackup_crane",
        sling_count=4,
        lift_cents=286000,
    )
    engine.transition(ACTOR, "offshore_wind_blade_lift", child["id"], "rigged")
    engine.transition(ACTOR, "offshore_wind_blade_lift", child["id"], "lifted")
    engine.transition(ACTOR, "offshore_wind_blade_lift", child["id"], "bolted")
    engine.transition(ACTOR, "offshore_wind_blade_lift", child["id"], "inspected")
    seed(
        "offshore_wind_foundation_install",
        offshore_wind_campaign=pid,
        code="OWF-48-R1",
        install_cents=918000,
    )
    assert offshore_wind_logistics_pipeline(engine, ACTOR) == {
        "campaigns_by_state": {"booked": 1, "cancelled": 1},
        "offshore_wind_blade_lift_by_crane_kind": {"jackup_crane": 1},
        "offshore_wind_foundation_install_by_state": {"positioned": 1},
    }
    assert offshore_wind_logistics_by_turbine_model(engine, ACTOR) == {
        "freight_cents_by_turbine_model": {"vestas_v236": 4820000},
        "freight_total_cents": 6010000,
        "freight_known": 2,
    }
    assert offshore_wind_logistics_blade_lift_costs(engine, ACTOR) == {
        "inspected_offshore_wind_blade_lift_totals": {"lift_cents": 286000, "sling_count": 4},
        "install_cents_by_state": {"positioned": 918000},
    }
