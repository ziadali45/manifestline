"""Outcome tests for the equine_transport catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_equine_transport import (
    equine_transport_by_horse_class,
    equine_transport_pipeline,
    equine_transport_vet_check_costs,
)

BEHAVIOUR_CASES = (
    (
        "equine_consignment",
        "delivered>loaded",
        {
            "reference": "EQN-420",
            "horse_class": "racehorse",
            "journey_kind": "competition",
            "horse_count": 6,
            "freight_cents": 2380000,
            "ship_on": "2027-09-10",
        },
    ),
    (
        "equine_vet_check",
        "passed>examined",
        {
            "code": "EVC-28",
            "check_kind": "export",
            "examined_count": 6,
            "sample_count": 12,
            "check_cents": 72000,
            "examined_on": "2027-09-08",
        },
    ),
    (
        "equine_stable_allocation",
        "occupied>reserved",
        {
            "code": "ESA-17",
            "stable_name": "Meadowbrook transit stables",
            "stall_count": 8,
            "bedding_grams": 640000,
            "occupancy_bp": 7500,
            "allocation_cents": 54000,
            "allocated_on": "2027-09-09",
        },
    ),
    (
        "equine_feed_supply",
        "reconciled>loaded",
        {
            "code": "EFS-44",
            "feed_kind": "haylage",
            "bale_count": 18,
            "feed_grams": 540000,
            "wastage_bp": 320,
            "supply_cents": 38000,
            "loaded_on": "2027-09-10",
        },
    ),
    (
        "equine_groom_roster",
        "returned>assigned",
        {
            "code": "EGR-12",
            "groom_count": 3,
            "shift_count": 9,
            "night_watch": True,
            "roster_cents": 96000,
            "starts_on": "2027-09-10",
        },
    ),
    (
        "equine_ramp_loading",
        "secured>positioned",
        {
            "code": "ERL-31",
            "ramp_kind": "side",
            "loaded_count": 6,
            "ramp_width_mm": 2400,
            "loading_cents": 29000,
            "loaded_on": "2027-09-10",
        },
    ),
    (
        "equine_watering_stop",
        "departed>stopped",
        {
            "code": "EWS-22",
            "stop_name": "Northbound services layby",
            "bucket_count": 12,
            "water_grams": 180000,
            "stop_cents": 14000,
            "stopped_on": "2027-09-11",
        },
    ),
    (
        "equine_passport_check",
        "endorsed>verified",
        {
            "code": "EPC-47",
            "document_kind": "passport",
            "page_count": 32,
            "discrepancy_count": 1,
            "verification_cents": 21000,
            "submitted_on": "2027-09-07",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_equine_transport_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_equine_transport_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "equine_consignment",
        {
            "reference": "EQN-420-R1",
            "horse_class": "racehorse",
            "journey_kind": "competition",
            "freight_cents": 2380000,
        },
        {
            "reference": "EQN-420-R2",
            "horse_class": "sport_horse",
            "journey_kind": "relocation",
            "freight_cents": 915000,
        },
    )
    child = seed(
        "equine_vet_check",
        equine_consignment=pid,
        code="EVC-28-R1",
        check_kind="export",
        examined_count=6,
        check_cents=72000,
    )
    engine.transition(ACTOR, "equine_vet_check", child["id"], "examined")
    engine.transition(ACTOR, "equine_vet_check", child["id"], "passed")
    seed(
        "equine_passport_check",
        equine_consignment=pid,
        code="EPC-47-R1",
        document_kind="passport",
        verification_cents=21000,
    )
    assert equine_transport_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "equine_vet_check_by_check_kind": {"export": 1},
        "equine_passport_check_by_state": {"submitted": 1},
    }
    assert equine_transport_by_horse_class(engine, ACTOR) == {
        "freight_cents_by_horse_class": {"racehorse": 2380000},
        "freight_total_cents": 3295000,
        "freight_known": 2,
    }
    assert equine_transport_vet_check_costs(engine, ACTOR) == {
        "passed_equine_vet_check_totals": {"check_cents": 72000, "examined_count": 6},
        "verification_cents_by_state": {"submitted": 21000},
    }
