"""Outcome tests for the beverage_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_beverage_logistics import (
    beverage_logistics_by_beverage_kind,
    beverage_logistics_keg_costs,
    beverage_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "beverage_consignment",
        "delivered>picked",
        {
            "reference": "BEV-710",
            "beverage_kind": "beer",
            "channel": "on_trade",
            "case_count": 640,
            "freight_cents": 2140000,
            "ship_on": "2027-08-03",
        },
    ),
    (
        "beverage_temperature_log",
        "corrected>alerted",
        {
            "code": "BTL-41",
            "logger_kind": "telemetry",
            "reading_count": 288,
            "excursion_bp": 120,
            "logging_cents": 34000,
            "recorded_on": "2027-08-04",
        },
    ),
    (
        "beverage_keg_pool",
        "returned>washed",
        {
            "code": "BKP-72",
            "keg_kind": "steel",
            "keg_count": 120,
            "keg_diameter_mm": 408,
            "deposit_cents": 360000,
            "washed_on": "2027-08-02",
        },
    ),
    (
        "beverage_bottle_inspection",
        "passed>inspected",
        {
            "code": "BBI-19",
            "line_name": "Line 4 bottling hall",
            "bottle_count": 9600,
            "chipped_count": 23,
            "inspection_cents": 118000,
            "inspected_on": "2027-08-01",
        },
    ),
    (
        "beverage_route_delivery",
        "invoiced>routed",
        {
            "code": "BRD-56",
            "outlet_name": "Riverside tavern",
            "crate_count": 84,
            "empties_count": 61,
            "delivery_cents": 97000,
            "delivered_on": "2027-08-05",
        },
    ),
    (
        "beverage_excise_stamp_batch",
        "verified>printed",
        {
            "code": "BES-88",
            "stamp_kind": "neck",
            "stamp_count": 12000,
            "duty_cents": 486000,
            "applied_on": "2027-08-02",
        },
    ),
    (
        "beverage_cold_chain_audit",
        "closed>audited",
        {
            "code": "BCA-27",
            "auditor_name": "Northgate assurance",
            "checkpoint_count": 14,
            "compliance_bp": 9650,
            "audit_cents": 152000,
            "audited_on": "2027-08-06",
        },
    ),
    (
        "beverage_breakage_claim",
        "paid>assessed",
        {
            "code": "BBC-63",
            "cause": "handling",
            "broken_count": 37,
            "claim_cents": 74500,
            "reported_on": "2027-08-07",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_beverage_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_beverage_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "beverage_consignment",
        {
            "reference": "BEV-710-R1",
            "beverage_kind": "beer",
            "channel": "on_trade",
            "freight_cents": 2140000,
        },
        {
            "reference": "BEV-710-R2",
            "beverage_kind": "wine",
            "channel": "on_trade",
            "freight_cents": 842000,
        },
    )
    child = seed(
        "beverage_keg_pool",
        beverage_consignment=pid,
        code="BKP-72-R1",
        keg_kind="steel",
        keg_count=120,
        deposit_cents=360000,
    )
    engine.transition(ACTOR, "beverage_keg_pool", child["id"], "washed")
    engine.transition(ACTOR, "beverage_keg_pool", child["id"], "filled")
    engine.transition(ACTOR, "beverage_keg_pool", child["id"], "dispatched")
    seed(
        "beverage_bottle_inspection",
        beverage_consignment=pid,
        code="BBI-19-R1",
        line_name="Line 4 bottling hall",
        inspection_cents=118000,
    )
    assert beverage_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "beverage_keg_pool_by_keg_kind": {"steel": 1},
        "beverage_bottle_inspection_by_state": {"scheduled": 1},
    }
    assert beverage_logistics_by_beverage_kind(engine, ACTOR) == {
        "freight_cents_by_beverage_kind": {"beer": 2140000},
        "freight_total_cents": 2982000,
        "freight_known": 2,
    }
    assert beverage_logistics_keg_costs(engine, ACTOR) == {
        "dispatched_beverage_keg_pool_totals": {
            "deposit_cents": 360000,
            "keg_count": 120,
        },
        "inspection_cents_by_state": {"scheduled": 118000},
    }
