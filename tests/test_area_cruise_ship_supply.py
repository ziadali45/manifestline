"""Outcome tests for the cruise_ship_supply catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_cruise_ship_supply import (
    cruise_ship_supply_by_supply_category,
    cruise_ship_supply_lot_costs,
    cruise_ship_supply_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "cruise_supply_order",
        "closed>confirmed",
        {
            "reference": "CRU-840",
            "supply_category": "provisions",
            "service_window": "turnaround",
            "pallet_count": 36,
            "freight_cents": 1675000,
            "deliver_on": "2027-09-12",
        },
    ),
    (
        "cruise_supply_provision_lot",
        "accepted>chilled",
        {
            "code": "CPL-29",
            "storage_zone": "chilled",
            "case_count": 640,
            "lot_weight_grams": 14800000,
            "lot_cents": 927000,
            "picked_on": "2027-09-11",
        },
    ),
    (
        "cruise_supply_cold_chain_check",
        "passed>checked",
        {
            "code": "CCC-44",
            "sensor_count": 24,
            "excursion_bp": 85,
            "check_cents": 43000,
            "checked_on": "2027-09-11",
        },
    ),
    (
        "cruise_supply_bonded_store_issue",
        "issued>approved",
        {
            "code": "CBS-57",
            "store_name": "Bonded store deck four",
            "bottle_count": 480,
            "issue_weight_grams": 612000,
            "issue_cents": 386000,
            "issued_on": "2027-09-12",
        },
    ),
    (
        "cruise_supply_water_bunkering",
        "completed>hose_connected",
        {
            "code": "CWB-16",
            "berth_name": "Berth twelve west",
            "hose_count": 2,
            "delivered_grams": 420000000,
            "bunkering_cents": 118000,
            "bunkered_on": "2027-09-12",
        },
    ),
    (
        "cruise_supply_waste_offload",
        "offloaded>inspected",
        {
            "code": "CWO-68",
            "waste_kind": "glass",
            "skip_count": 7,
            "waste_grams": 3800000,
            "offload_cents": 96000,
            "offloaded_on": "2027-09-12",
        },
    ),
    (
        "cruise_supply_crew_transfer",
        "embarked>documented",
        {
            "code": "CCT-33",
            "transfer_kind": "joining",
            "crew_count": 28,
            "baggage_grams": 560000,
            "escort_required": True,
            "transfer_cents": 74000,
            "transfer_on": "2027-09-12",
        },
    ),
    (
        "cruise_supply_spare_part_delivery",
        "fitted>packed",
        {
            "code": "CSP-51",
            "part_name": "Bow thruster seal kit",
            "part_count": 4,
            "part_weight_grams": 92000,
            "delivery_cents": 129000,
            "delivered_on": "2027-09-11",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_cruise_ship_supply_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_cruise_ship_supply_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "cruise_supply_order",
        {
            "reference": "CRU-840-R1",
            "supply_category": "provisions",
            "service_window": "turnaround",
            "freight_cents": 1675000,
        },
        {
            "reference": "CRU-840-R2",
            "supply_category": "beverage",
            "service_window": "turnaround",
            "freight_cents": 492000,
        },
    )
    child = seed(
        "cruise_supply_provision_lot",
        cruise_supply_order=pid,
        code="CPL-29-R1",
        storage_zone="chilled",
        case_count=640,
        lot_cents=927000,
    )
    engine.transition(ACTOR, "cruise_supply_provision_lot", child["id"], "chilled")
    engine.transition(ACTOR, "cruise_supply_provision_lot", child["id"], "loaded")
    engine.transition(ACTOR, "cruise_supply_provision_lot", child["id"], "accepted")
    seed(
        "cruise_supply_cold_chain_check",
        cruise_supply_order=pid,
        code="CCC-44-R1",
        check_cents=43000,
    )
    assert cruise_ship_supply_pipeline(engine, ACTOR) == {
        "orders_by_state": {"ordered": 1, "cancelled": 1},
        "cruise_supply_provision_lot_by_storage_zone": {"chilled": 1},
        "cruise_supply_cold_chain_check_by_state": {"scheduled": 1},
    }
    assert cruise_ship_supply_by_supply_category(engine, ACTOR) == {
        "freight_cents_by_supply_category": {"provisions": 1675000},
        "freight_total_cents": 2167000,
        "freight_known": 2,
    }
    assert cruise_ship_supply_lot_costs(engine, ACTOR) == {
        "accepted_cruise_supply_provision_lot_totals": {
            "lot_cents": 927000,
            "case_count": 640,
        },
        "check_cents_by_state": {"scheduled": 43000},
    }
