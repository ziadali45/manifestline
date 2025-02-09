"""Outcome tests for the towage catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_towage import (
    towage_charges,
    towage_pipeline,
    towage_revenue_by_kind,
)

BEHAVIOUR_CASES = (
    (
        "towage_job",
        "berthed>dispatched",
        {
            "reference": "TOW-501",
            "vessel_name": "MV Sphinx Bulk",
            "tug_name": "Alexandria Star",
            "tow_kind": "harbour",
            "bollard_pull_tonnes": 72,
            "towage_cents": 6850000,
            "tow_on": "2027-06-03",
        },
    ),
    (
        "tug_dispatch",
        "released>underway",
        {
            "code": "TD-64",
            "tug_name": "Alexandria Star",
            "transit_minutes": 38,
            "dispatched_on": "2027-06-03",
            "callout_cents": 950000,
        },
    ),
    (
        "tow_wire_inspection",
        "replaced>passed",
        {
            "code": "TWI-12",
            "wire_length_mm": 220000,
            "breaking_strain_tonnes": 310,
            "inspected_on": "2027-06-01",
            "fee_cents": 275000,
        },
    ),
    (
        "berthing_assist",
        "completed>positioned",
        {
            "reference": "BA-29",
            "berth": "Alexandria berth 14",
            "assist_minutes": 74,
            "assist_on": "2027-06-03",
            "charge_cents": 3400000,
        },
    ),
    (
        "towage_delay",
        "accepted>investigating",
        {
            "reference": "TDL-4",
            "delay_minutes": 96,
            "cause": "berth_not_ready",
            "reported_on": "2027-06-03",
            "demurrage_cents": 1180000,
        },
    ),
    (
        "escort_tug_assignment",
        "stood_down>shadowing",
        {
            "code": "ETA-18",
            "escort_zone": "western harbour approach",
            "escort_hours": 5,
            "assigned_on": "2027-06-03",
            "escort_cents": 2900000,
        },
    ),
    (
        "towage_invoice_line",
        "paid>issued",
        {
            "reference": "TIL-501-1",
            "description": "harbour towage, two tugs",
            "amount_cents": 6850000,
            "issued_on": "2027-06-04",
            "due_on": "2027-07-04",
        },
    ),
    (
        "tug_fuel_bunker",
        "reconciled>delivered",
        {
            "code": "TFB-77",
            "litres_count": 18400,
            "unit_price_cents": 86,
            "bunkered_on": "2027-06-02",
            "supplier": "Misr Petroleum bunkering",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_towage_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_towage_reports_exact(engine: Engine, seed) -> None:
    job = seed(
        "towage_job",
        reference="TOW-R1",
        vessel_name="MV Sphinx Bulk",
        tug_name="Alexandria Star",
        tow_kind="harbour",
        towage_cents=6850000,
    )
    cancelled = seed(
        "towage_job",
        reference="TOW-R2",
        vessel_name="MV Rosetta",
        tug_name="Port Said Pride",
        tow_kind="coastal",
        towage_cents=4100000,
    )
    engine.transition(ACTOR, "towage_job", cancelled["id"], "cancelled")
    assist = seed(
        "berthing_assist",
        towage_job=job["id"],
        reference="BA-R1",
        berth="Alexandria berth 14",
        assist_minutes=74,
        charge_cents=3400000,
    )
    engine.transition(ACTOR, "berthing_assist", assist["id"], "positioned")
    engine.transition(ACTOR, "berthing_assist", assist["id"], "pushing")
    engine.transition(ACTOR, "berthing_assist", assist["id"], "completed")
    delay = seed(
        "towage_delay",
        towage_job=job["id"],
        reference="TDL-R1",
        delay_minutes=96,
        cause="berth_not_ready",
        demurrage_cents=1180000,
    )
    engine.transition(ACTOR, "towage_delay", delay["id"], "investigating")
    assert towage_pipeline(engine, ACTOR) == {
        "jobs_by_state": {"booked": 1, "cancelled": 1},
        "dispatches_by_state": {},
        "delays_by_cause": {"berth_not_ready": 1},
    }
    assert towage_revenue_by_kind(engine, ACTOR) == {
        "towage_cents_by_kind": {"harbour": 6850000},
        "towage_total_cents": 10950000,
        "towage_known": 2,
    }
    assert towage_charges(engine, ACTOR) == {
        "completed_assist_totals": {"charge_cents": 3400000, "assist_minutes": 74},
        "delay_cents_by_state": {"investigating": 1180000},
    }
