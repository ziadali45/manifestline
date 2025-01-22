"""Outcome tests for the footwear_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_footwear_logistics import (
    footwear_logistics_allocation_costs,
    footwear_logistics_by_footwear_kind,
    footwear_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "footwear_consignment",
        "delivered>sorted",
        {
            "reference": "FTW-540",
            "footwear_kind": "running",
            "season": "autumn",
            "pair_count": 8400,
            "freight_cents": 1680000,
            "ship_on": "2027-10-11",
        },
    ),
    (
        "footwear_size_run_plan",
        "closed>balanced",
        {
            "code": "FSR-21",
            "size_count": 13,
            "target_pair_count": 8400,
            "shortage_bp": 240,
            "planning_cents": 46000,
            "planned_on": "2027-10-08",
        },
    ),
    (
        "footwear_carton_qc",
        "passed>inspected",
        {
            "code": "FCQ-39",
            "factory_name": "Portside shoe works",
            "carton_count": 700,
            "defect_count": 18,
            "qc_cents": 132000,
            "inspected_on": "2027-10-09",
        },
    ),
    (
        "footwear_moisture_test",
        "passed>tested",
        {
            "code": "FMT-57",
            "method": "probe",
            "sample_count": 64,
            "moisture_bp": 980,
            "test_cents": 58000,
            "tested_on": "2027-10-09",
        },
    ),
    (
        "footwear_store_allocation",
        "delivered>allocated",
        {
            "code": "FSA-84",
            "store_name": "High Street flagship",
            "allocated_pair_count": 1260,
            "allocation_cents": 214000,
            "allocated_on": "2027-10-10",
        },
    ),
    (
        "footwear_pairing_check",
        "matched>checked",
        {
            "code": "FPC-46",
            "checked_pair_count": 8400,
            "mismatch_count": 27,
            "checking_cents": 79000,
            "checked_on": "2027-10-10",
        },
    ),
    (
        "footwear_return_grading",
        "resalable>graded",
        {
            "code": "FRG-62",
            "resale_grade": "b",
            "returned_pair_count": 318,
            "grading_cents": 66000,
            "received_on": "2027-10-12",
        },
    ),
    (
        "footwear_leather_treatment",
        "rejected>treated",
        {
            "code": "FLT-75",
            "treatment_kind": "waterproof",
            "upper_count": 2400,
            "treatment_cents": 149000,
            "treated_on": "2027-10-08",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_footwear_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_footwear_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "footwear_consignment",
        {
            "reference": "FTW-540-R1",
            "footwear_kind": "running",
            "season": "autumn",
            "freight_cents": 1680000,
        },
        {
            "reference": "FTW-540-R2",
            "footwear_kind": "boots",
            "season": "autumn",
            "freight_cents": 689000,
        },
    )
    child = seed(
        "footwear_store_allocation",
        footwear_consignment=pid,
        code="FSA-84-R1",
        store_name="High Street flagship",
        allocated_pair_count=1260,
        allocation_cents=214000,
    )
    engine.transition(ACTOR, "footwear_store_allocation", child["id"], "allocated")
    engine.transition(ACTOR, "footwear_store_allocation", child["id"], "picked")
    engine.transition(ACTOR, "footwear_store_allocation", child["id"], "shipped")
    seed(
        "footwear_carton_qc",
        footwear_consignment=pid,
        code="FCQ-39-R1",
        factory_name="Portside shoe works",
        qc_cents=132000,
    )
    assert footwear_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "footwear_store_allocation_by_store_name": {"High Street flagship": 1},
        "footwear_carton_qc_by_state": {"scheduled": 1},
    }
    assert footwear_logistics_by_footwear_kind(engine, ACTOR) == {
        "freight_cents_by_footwear_kind": {"running": 1680000},
        "freight_total_cents": 2369000,
        "freight_known": 2,
    }
    assert footwear_logistics_allocation_costs(engine, ACTOR) == {
        "shipped_footwear_store_allocation_totals": {
            "allocation_cents": 214000,
            "allocated_pair_count": 1260,
        },
        "qc_cents_by_state": {"scheduled": 132000},
    }
