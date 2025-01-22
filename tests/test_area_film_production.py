"""Outcome tests for the film_production catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_film_production import (
    film_production_by_department,
    film_production_camera_costs,
    film_production_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "film_shipment",
        "returned>packed",
        {
            "reference": "FLM-320",
            "department": "camera",
            "case_count": 34,
            "freight_cents": 1185000,
            "call_on": "2027-11-02",
        },
    ),
    (
        "film_camera_package",
        "serviced>checked_out",
        {
            "code": "FCP-12",
            "camera_body": "ARRI Alexa 35",
            "format": "digital",
            "lens_count": 9,
            "rental_cents": 845000,
            "checkout_on": "2027-11-02",
        },
    ),
    (
        "film_location_permit",
        "expired>reviewed",
        {
            "code": "FLP-48",
            "location_name": "harbourfront square",
            "jurisdiction": "city council",
            "crew_count": 86,
            "permit_cents": 265000,
            "valid_from": "2027-11-04",
        },
    ),
    (
        "film_costume_rail",
        "cleaned>fitted",
        {
            "code": "FCR-27",
            "period": "period",
            "garment_count": 142,
            "rail_length_mm": 4200,
            "laundry_cents": 73800,
            "fitted_on": "2027-11-01",
        },
    ),
    (
        "film_generator_hire",
        "collected>booked",
        {
            "code": "FGH-63",
            "output_kw": 120,
            "cable_length_mm": 85000,
            "hire_cents": 392000,
            "delivered_on": "2027-11-03",
        },
    ),
    (
        "film_stunt_rigging",
        "struck>rigged",
        {
            "code": "FSR-19",
            "rig_type": "wire",
            "performer_count": 5,
            "rigging_cents": 517500,
            "rehearsal_on": "2027-11-05",
        },
    ),
    (
        "film_dailies_transfer",
        "archived>ingested",
        {
            "code": "FDT-84",
            "codec": "raw",
            "card_count": 18,
            "transfer_minutes": 240,
            "transfer_cents": 45600,
            "recorded_on": "2027-11-06",
        },
    ),
    (
        "film_set_catering_run",
        "cleared>prepared",
        {
            "code": "FSC-36",
            "meal_type": "lunch",
            "meal_count": 118,
            "dietary_count": 23,
            "catering_cents": 294500,
            "service_on": "2027-11-06",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_film_production_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_film_production_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "film_shipment",
        {"reference": "FLM-R1", "department": "camera", "freight_cents": 1185000},
        {"reference": "FLM-R2", "department": "lighting", "freight_cents": 575000},
    )
    child = seed(
        "film_camera_package",
        film_shipment=pid,
        code="FCP-R1",
        camera_body="ARRI Alexa 35",
        format="digital",
        lens_count=9,
        rental_cents=845000,
        checkout_on="2027-11-02",
    )
    engine.transition(ACTOR, "film_camera_package", child["id"], "checked_out")
    engine.transition(ACTOR, "film_camera_package", child["id"], "on_set")
    seed(
        "film_generator_hire",
        film_shipment=pid,
        code="FGH-R1",
        output_kw=120,
        cable_length_mm=85000,
        hire_cents=392000,
        delivered_on="2027-11-03",
    )
    assert film_production_pipeline(engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "cancelled": 1},
        "camera_packages_by_format": {"digital": 1},
        "generator_hires_by_state": {"quoted": 1},
    }
    assert film_production_by_department(engine, ACTOR) == {
        "freight_by_department": {"camera": 1185000},
        "freight_total_cents": 1760000,
        "freight_known": 2,
    }
    assert film_production_camera_costs(engine, ACTOR) == {
        "on_set_camera_totals": {"rental_cents": 845000, "lens_count": 9},
        "hire_cents_by_state": {"quoted": 392000},
    }
