"""Outcome tests for the free_trade_zone catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_free_trade_zone import (
    free_trade_zone_operation_costs,
    free_trade_zone_pipeline,
    free_trade_zone_value_by_zone,
)

BEHAVIOUR_CASES = (
    (
        "ftz_admission",
        "withdrawn>admitted",
        {
            "reference": "FTZ-300",
            "zone_name": "East Port Said FTZ",
            "goods_description": "consumer electronics",
            "package_count": 1240,
            "customs_value_cents": 28500000,
            "storage_cents": 96000,
            "admitted_on": "2027-06-01",
        },
    ),
    (
        "ftz_manipulation_permit",
        "completed>approved",
        {
            "code": "FMP-17",
            "operation": "relabelling",
            "worker_count": 9,
            "permit_cents": 21000,
            "starts_on": "2027-06-05",
        },
    ),
    (
        "ftz_inventory_count",
        "reconciled>counting",
        {
            "code": "FIC-44",
            "counted_packages": 1238,
            "variance_packages": 2,
            "count_fee_cents": 34000,
            "counted_on": "2027-06-12",
        },
    ),
    (
        "ftz_withdrawal_order",
        "exported>declared",
        {
            "code": "FWO-62",
            "destination": "re_export",
            "package_count": 410,
            "duty_cents": 0,
            "withdrawal_on": "2027-06-20",
        },
    ),
    (
        "ftz_zone_transfer",
        "received>approved",
        {
            "code": "FZT-28",
            "receiving_zone": "Alexandria FTZ",
            "vehicle_count": 3,
            "transfer_cents": 132000,
            "transfer_on": "2027-06-22",
        },
    ),
    (
        "ftz_operator_licence",
        "revoked>granted",
        {
            "code": "FOL-5",
            "operator_name": "Delta Zone Logistics",
            "warehouse_sqm": 4200,
            "licence_cents": 450000,
            "granted_on": "2027-01-15",
            "expires_on": "2028-01-14",
        },
    ),
    (
        "ftz_destruction_record",
        "certified>authorised",
        {
            "code": "FDR-13",
            "method": "shredding",
            "package_count": 86,
            "destruction_cents": 57500,
            "destroyed_on": "2027-06-25",
        },
    ),
    (
        "ftz_gate_pass",
        "returned>used",
        {
            "code": "FGP-91",
            "vehicle_plate": "PSD-4471",
            "gate_fee_cents": 1800,
            "pass_on": "2027-06-03",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_free_trade_zone_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_free_trade_zone_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "ftz_admission",
        {
            "reference": "FTZ-R1",
            "zone_name": "East Port Said FTZ",
            "goods_description": "consumer electronics",
            "customs_value_cents": 28500000,
        },
        {
            "reference": "FTZ-R2",
            "zone_name": "Alexandria FTZ",
            "goods_description": "textile garments",
            "customs_value_cents": 9400000,
        },
    )
    child = seed(
        "ftz_manipulation_permit",
        ftz_admission=pid,
        code="FMP-R1",
        operation="relabelling",
        worker_count=9,
        permit_cents=21000,
    )
    engine.transition(ACTOR, "ftz_manipulation_permit", child["id"], "approved")
    engine.transition(ACTOR, "ftz_manipulation_permit", child["id"], "in_progress")
    engine.transition(ACTOR, "ftz_manipulation_permit", child["id"], "completed")
    seed(
        "ftz_inventory_count",
        ftz_admission=pid,
        code="FIC-R1",
        counted_packages=1238,
        count_fee_cents=34000,
    )
    assert free_trade_zone_pipeline(engine, ACTOR) == {
        "admissions_by_state": {"notified": 1, "cancelled": 1},
        "permits_by_operation": {"relabelling": 1},
        "counts_by_state": {"scheduled": 1},
    }
    assert free_trade_zone_value_by_zone(engine, ACTOR) == {
        "customs_value_cents_by_zone": {"East Port Said FTZ": 28500000},
        "customs_value_total_cents": 37900000,
        "customs_value_known": 2,
    }
    assert free_trade_zone_operation_costs(engine, ACTOR) == {
        "completed_permit_totals": {"permit_cents": 21000, "worker_count": 9},
        "count_fee_cents_by_state": {"scheduled": 34000},
    }
