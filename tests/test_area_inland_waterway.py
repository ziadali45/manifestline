"""Outcome tests for the inland_waterway catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_inland_waterway import (
    inland_waterway_freight_by_waterway,
    inland_waterway_pipeline,
    inland_waterway_transit_costs,
)

BEHAVIOUR_CASES = (
    (
        "barge_voyage",
        "arrived>loading",
        {
            "reference": "BV-101",
            "waterway": "Rhine",
            "origin_terminal": "Duisburg",
            "destination_terminal": "Basel",
            "cargo_tonnes": 1850,
            "freight_cents": 2840000,
            "departs_on": "2027-04-06",
        },
    ),
    (
        "lock_transit",
        "cleared>queued",
        {
            "code": "LK-14",
            "lock_name": "Iffezheim Lock",
            "scheduled_on": "2027-04-08",
            "waiting_minutes": 75,
            "chamber_length_mm": 270000,
            "lock_fee_cents": 46000,
        },
    ),
    (
        "towage_assignment",
        "released>coupled",
        {
            "code": "TW-22",
            "tug_name": "MV Herkules",
            "tow_distance_km": 142,
            "bollard_pull_tonnes": 38,
            "hire_cents": 315000,
            "starts_on": "2027-04-06",
        },
    ),
    (
        "river_gauge_reading",
        "closed>reviewed",
        {
            "code": "RG-31",
            "gauge_station": "Kaub gauge",
            "water_level_mm": 1120,
            "draught_limit_mm": 2100,
            "recorded_on": "2027-04-07",
            "low_water_surcharge_cents": 98000,
        },
    ),
    (
        "barge_hold_survey",
        "rectified>passed",
        {
            "code": "BHS-9",
            "surveyor": "J. Verhoeven",
            "hold_count": 4,
            "defect_count": 1,
            "surveyed_on": "2027-04-05",
            "fee_cents": 27500,
        },
    ),
    (
        "canal_toll_assessment",
        "paid>confirmed",
        {
            "code": "CTA-6",
            "canal_name": "Kiel Canal",
            "passage_count": 2,
            "toll_cents": 124000,
            "assessed_on": "2027-04-09",
        },
    ),
    (
        "barge_coupling_record",
        "decoupled>coupled",
        {
            "code": "BCR-18",
            "barge_name": "Duwbak 47",
            "coupling_minutes": 55,
            "crew_count": 5,
            "coupled_on": "2027-04-06",
            "service_cents": 42000,
        },
    ),
    (
        "inland_port_call",
        "departed>berthed",
        {
            "code": "IPC-27",
            "port_name": "Mannheim",
            "berth_code": "M-12",
            "arrived_on": "2027-04-10",
            "dwell_hours": 31,
            "port_dues_cents": 68500,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_inland_waterway_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_inland_waterway_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "barge_voyage",
        {
            "reference": "BV-R1",
            "waterway": "Rhine",
            "origin_terminal": "Duisburg",
            "destination_terminal": "Basel",
            "freight_cents": 2840000,
        },
        {
            "reference": "BV-R2",
            "waterway": "Danube",
            "origin_terminal": "Vienna",
            "destination_terminal": "Budapest",
            "freight_cents": 960000,
        },
    )
    child = seed(
        "lock_transit",
        barge_voyage=pid,
        code="LK-R1",
        lock_name="Iffezheim Lock",
        waiting_minutes=75,
        lock_fee_cents=46000,
    )
    engine.transition(ACTOR, "lock_transit", child["id"], "queued")
    engine.transition(ACTOR, "lock_transit", child["id"], "transiting")
    engine.transition(ACTOR, "lock_transit", child["id"], "cleared")
    seed(
        "canal_toll_assessment",
        barge_voyage=pid,
        code="CTA-R1",
        canal_name="Kiel Canal",
        toll_cents=124000,
    )
    assert inland_waterway_pipeline(engine, ACTOR) == {
        "voyages_by_state": {
            "planned": 1,
            "cancelled": 1,
        },
        "lock_transits_by_state": {
            "cleared": 1,
        },
        "port_calls_by_state": {},
    }
    assert inland_waterway_freight_by_waterway(engine, ACTOR) == {
        "freight_cents_by_waterway": {
            "Rhine": 2840000,
        },
        "freight_total_cents": 3800000,
        "freight_known": 2,
    }
    assert inland_waterway_transit_costs(engine, ACTOR) == {
        "cleared_lock_totals": {
            "lock_fee_cents": 46000,
            "waiting_minutes": 75,
        },
        "toll_cents_by_state": {
            "assessed": 124000,
        },
    }
