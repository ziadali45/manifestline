"""Outcome tests for the livestock_shipping catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_livestock_shipping import (
    livestock_shipping_by_species,
    livestock_shipping_deck_costs,
    livestock_shipping_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "livestock_consignment",
        "delivered>loaded",
        {
            "reference": "LV-730",
            "species": "cattle",
            "route_mode": "sea",
            "head_count": 840,
            "freight_cents": 4825000,
            "load_on": "2027-09-06",
        },
    ),
    (
        "livestock_health_certificate",
        "issued>examined",
        {
            "code": "LHC-41",
            "vet_name": "Dr. M. Okafor",
            "animal_count": 840,
            "vaccination_bp": 9850,
            "certificate_cents": 126000,
            "examined_on": "2027-09-03",
        },
    ),
    (
        "livestock_deck_plan",
        "loaded>fitted",
        {
            "code": "LDP-18",
            "deck_count": 6,
            "pen_count": 84,
            "bedding_grams": 12600000,
            "fitting_cents": 894000,
            "fitted_on": "2027-09-05",
        },
    ),
    (
        "livestock_feed_reserve",
        "depleted>stored",
        {
            "code": "LFR-27",
            "feed_kind": "hay",
            "reserve_grams": 42000000,
            "daily_ration_grams": 1800000,
            "reserve_cents": 735000,
            "stored_on": "2027-09-04",
        },
    ),
    (
        "livestock_welfare_inspection",
        "passed>inspected",
        {
            "code": "LWI-63",
            "inspector_name": "S. Hartley",
            "mortality_bp": 12,
            "injury_count": 3,
            "inspection_cents": 148000,
            "inspected_on": "2027-09-07",
        },
    ),
    (
        "livestock_quarantine_hold",
        "released>observed",
        {
            "code": "LQH-09",
            "station_name": "Northport animal station",
            "hold_days": 14,
            "tested_count": 840,
            "vet_present": True,
            "hold_cents": 962000,
            "imposed_on": "2027-09-13",
        },
    ),
    (
        "livestock_watering_log",
        "closed>filled",
        {
            "code": "LWL-35",
            "tank_count": 12,
            "water_grams": 96000000,
            "chlorination_bp": 50,
            "watering_cents": 214000,
            "logged_on": "2027-09-08",
        },
    ),
    (
        "livestock_disembarkation_record",
        "completed>unloading",
        {
            "code": "LDR-52",
            "berth_name": "Berth 7 livestock ramp",
            "landed_count": 837,
            "short_count": 3,
            "handling_cents": 386000,
            "landed_on": "2027-09-18",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_livestock_shipping_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_livestock_shipping_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "livestock_consignment",
        {
            "reference": "LV-730-R1",
            "species": "cattle",
            "route_mode": "sea",
            "freight_cents": 4825000,
        },
        {
            "reference": "LV-730-R2",
            "species": "sheep",
            "route_mode": "sea",
            "freight_cents": 1960000,
        },
    )
    child = seed(
        "livestock_deck_plan",
        livestock_consignment=pid,
        code="LDP-18-R1",
        pen_count=84,
        fitting_cents=894000,
    )
    engine.transition(ACTOR, "livestock_deck_plan", child["id"], "fitted")
    engine.transition(ACTOR, "livestock_deck_plan", child["id"], "inspected")
    engine.transition(ACTOR, "livestock_deck_plan", child["id"], "loaded")
    seed(
        "livestock_welfare_inspection",
        livestock_consignment=pid,
        code="LWI-63-R1",
        inspector_name="S. Hartley",
        inspection_cents=148000,
    )
    seed(
        "livestock_feed_reserve",
        livestock_consignment=pid,
        code="LFR-27-R1",
        feed_kind="hay",
    )
    assert livestock_shipping_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "livestock_feed_reserve_by_feed_kind": {"hay": 1},
        "livestock_welfare_inspection_by_state": {"scheduled": 1},
    }
    assert livestock_shipping_by_species(engine, ACTOR) == {
        "freight_cents_by_species": {"cattle": 4825000},
        "freight_total_cents": 6785000,
        "freight_known": 2,
    }
    assert livestock_shipping_deck_costs(engine, ACTOR) == {
        "loaded_livestock_deck_plan_totals": {"fitting_cents": 894000, "pen_count": 84},
        "inspection_cents_by_state": {"scheduled": 148000},
    }
