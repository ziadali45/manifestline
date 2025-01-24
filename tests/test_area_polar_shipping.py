"""Outcome tests for the polar_shipping catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_polar_shipping import (
    polar_shipping_by_vessel_class,
    polar_shipping_kit_costs,
    polar_shipping_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "polar_voyage",
        "arrived>provisioned",
        {
            "reference": "POL-940",
            "vessel_class": "pc5",
            "route_zone": "northeast_passage",
            "container_count": 420,
            "freight_cents": 23800000,
            "sail_on": "2027-11-02",
        },
    ),
    (
        "polar_ice_escort",
        "released>assigned",
        {
            "code": "PIE-26",
            "escort_vessel": "Northern Light",
            "ice_thickness_mm": 1800,
            "channel_width_mm": 45000,
            "escort_cents": 684000,
            "escorted_on": "2027-11-05",
        },
    ),
    (
        "polar_cold_weather_kit",
        "returned>checked",
        {
            "code": "PCK-37",
            "kit_kind": "survival",
            "suit_count": 28,
            "kit_weight_grams": 1840000,
            "kit_cents": 92000,
            "packed_on": "2027-11-01",
        },
    ),
    (
        "polar_ice_chart_briefing",
        "acknowledged>reviewed",
        {
            "code": "PIC-49",
            "chart_count": 14,
            "concentration_bp": 7200,
            "briefing_cents": 31000,
            "issued_on": "2027-11-03",
        },
    ),
    (
        "polar_fuel_cache",
        "verified>inspected",
        {
            "code": "PFC-53",
            "fuel_grams": 480000000,
            "drum_count": 240,
            "cache_cents": 356000,
            "staged_on": "2027-11-04",
        },
    ),
    (
        "polar_crew_medical_screen",
        "cleared>screened",
        {
            "code": "PCM-61",
            "clinic_name": "Tromso maritime clinic",
            "crew_count": 26,
            "screening_cents": 54000,
            "screened_on": "2027-10-30",
        },
    ),
    (
        "polar_resupply_drop",
        "confirmed>loaded",
        {
            "code": "PRD-72",
            "drop_weight_grams": 3200000,
            "pallet_count": 6,
            "drop_cents": 148000,
            "dropped_on": "2027-11-07",
        },
    ),
    (
        "polar_hull_ice_inspection",
        "passed>inspected",
        {
            "code": "PHI-85",
            "plate_count": 132,
            "coating_thickness_mm": 2,
            "inspection_cents": 117000,
            "inspected_on": "2027-10-31",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_polar_shipping_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_polar_shipping_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "polar_voyage",
        {
            "reference": "POL-940-R1",
            "vessel_class": "pc5",
            "route_zone": "northeast_passage",
            "freight_cents": 23800000,
        },
        {
            "reference": "POL-940-R2",
            "vessel_class": "pc7",
            "route_zone": "northeast_passage",
            "freight_cents": 7600000,
        },
    )
    child = seed(
        "polar_cold_weather_kit",
        polar_voyage=pid,
        code="PCK-37-R1",
        kit_kind="survival",
        suit_count=28,
        kit_cents=92000,
    )
    engine.transition(ACTOR, "polar_cold_weather_kit", child["id"], "checked")
    engine.transition(ACTOR, "polar_cold_weather_kit", child["id"], "loaded")
    engine.transition(ACTOR, "polar_cold_weather_kit", child["id"], "deployed")
    seed(
        "polar_fuel_cache",
        polar_voyage=pid,
        code="PFC-53-R1",
        cache_cents=356000,
    )
    assert polar_shipping_pipeline(engine, ACTOR) == {
        "voyages_by_state": {"booked": 1, "cancelled": 1},
        "polar_cold_weather_kit_by_kit_kind": {"survival": 1},
        "polar_fuel_cache_by_state": {"staged": 1},
    }
    assert polar_shipping_by_vessel_class(engine, ACTOR) == {
        "freight_cents_by_vessel_class": {"pc5": 23800000},
        "freight_total_cents": 31400000,
        "freight_known": 2,
    }
    assert polar_shipping_kit_costs(engine, ACTOR) == {
        "deployed_polar_cold_weather_kit_totals": {"kit_cents": 92000, "suit_count": 28},
        "cache_cents_by_state": {"staged": 356000},
    }
