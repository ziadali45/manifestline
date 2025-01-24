"""Outcome tests for the sugar_bulk_trade catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_sugar_bulk_trade import (
    sugar_bulk_trade_by_grade,
    sugar_bulk_trade_pipeline,
    sugar_bulk_trade_warehouse_costs,
)

BEHAVIOUR_CASES = (
    (
        "sugar_consignment",
        "delivered>loaded",
        {
            "reference": "SG-492",
            "grade": "raw",
            "packing": "bulk",
            "load_grams": 32000000000,
            "freight_cents": 4280000,
            "sail_on": "2027-11-03",
        },
    ),
    (
        "sugar_polarisation_test",
        "certified>tested",
        {
            "code": "SPT-64",
            "method": "polarimetry",
            "polarisation_bp": 9850,
            "sample_count": 18,
            "test_cents": 112000,
            "tested_on": "2027-10-30",
        },
    ),
    (
        "sugar_hold_inspection",
        "passed>inspected",
        {
            "code": "SHI-21",
            "hold_count": 5,
            "residue_bp": 35,
            "defect_count": 2,
            "inspection_cents": 164000,
            "inspected_on": "2027-11-01",
        },
    ),
    (
        "sugar_moisture_assay",
        "certified>dried",
        {
            "code": "SMA-47",
            "method": "oven",
            "moisture_bp": 420,
            "sample_count": 24,
            "assay_cents": 68000,
            "assayed_on": "2027-10-31",
        },
    ),
    (
        "sugar_warehouse_receipt",
        "released>stored",
        {
            "code": "SWR-88",
            "warehouse_name": "South dock warehouse 2",
            "stored_grams": 18000000000,
            "stack_count": 36,
            "bonded": True,
            "storage_cents": 542000,
            "issued_on": "2027-11-19",
        },
    ),
    (
        "sugar_refinery_intake",
        "processed>received",
        {
            "code": "SRI-15",
            "refinery_name": "Riverside refinery",
            "intake_grams": 14000000000,
            "melt_loss_bp": 180,
            "intake_cents": 689000,
            "received_on": "2027-11-22",
        },
    ),
    (
        "sugar_sampling_survey",
        "reported>sampled",
        {
            "code": "SSS-73",
            "surveyor_name": "Harbour surveyors Ltd",
            "sample_count": 60,
            "shortage_bp": 25,
            "survey_cents": 203000,
            "surveyed_on": "2027-11-18",
        },
    ),
    (
        "sugar_bagging_contract",
        "completed>signed",
        {
            "code": "SBC-29",
            "bag_count": 640000,
            "bag_weight_grams": 50000,
            "stitch_failure_bp": 6,
            "contract_cents": 778000,
            "signed_on": "2027-11-20",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_sugar_bulk_trade_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_sugar_bulk_trade_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "sugar_consignment",
        {"reference": "SG-492-R1", "grade": "raw", "packing": "bulk", "freight_cents": 4280000},
        {"reference": "SG-492-R2", "grade": "refined", "packing": "bulk", "freight_cents": 2350000},
    )
    child = seed(
        "sugar_warehouse_receipt",
        sugar_consignment=pid,
        code="SWR-88-R1",
        warehouse_name="South dock warehouse 2",
        stack_count=36,
        storage_cents=542000,
    )
    engine.transition(ACTOR, "sugar_warehouse_receipt", child["id"], "stored")
    seed(
        "sugar_polarisation_test",
        sugar_consignment=pid,
        code="SPT-64-R1",
        method="polarimetry",
        test_cents=112000,
    )
    seed(
        "sugar_hold_inspection",
        sugar_consignment=pid,
        code="SHI-21-R1",
    )
    assert sugar_bulk_trade_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "sugar_polarisation_test_by_method": {"polarimetry": 1},
        "sugar_hold_inspection_by_state": {"scheduled": 1},
    }
    assert sugar_bulk_trade_by_grade(engine, ACTOR) == {
        "freight_cents_by_grade": {"raw": 4280000},
        "freight_total_cents": 6630000,
        "freight_known": 2,
    }
    assert sugar_bulk_trade_warehouse_costs(engine, ACTOR) == {
        "stored_sugar_warehouse_receipt_totals": {"storage_cents": 542000, "stack_count": 36},
        "test_cents_by_state": {"sampled": 112000},
    }
