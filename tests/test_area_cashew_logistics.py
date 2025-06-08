"""Outcome tests for the cashew_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_cashew_logistics import (
    cashew_logistics_by_kernel_grade,
    cashew_logistics_pipeline,
    cashew_logistics_raw_nut_lot_costs,
)

BEHAVIOUR_CASES = (
    (
        "cashew_consignment",
        "delivered>packed",
        {
            "reference": "CSH-214",
            "kernel_grade": "w320",
            "process_kind": "roasted",
            "carton_count": 640,
            "freight_cents": 1485000,
            "ship_on": "2028-11-06",
        },
    ),
    (
        "cashew_raw_nut_lot",
        "peeled>dried",
        {
            "code": "CRN-21",
            "supplier_name": "Kollam raw cashew supplier",
            "bag_count": 320,
            "raw_weight_grams": 256000000,
            "lot_cents": 312000,
            "received_on": "2028-10-28",
        },
    ),
    (
        "cashew_kernel_grading",
        "regraded>graded",
        {
            "code": "CKG-30",
            "grade_kind": "w320",
            "outturn_bp": 4820,
            "defect_bp": 260,
            "sample_count": 24,
            "grading_cents": 58000,
            "graded_on": "2028-11-01",
        },
    ),
    (
        "cashew_fumigation_treatment",
        "cleared>treated",
        {
            "code": "CFT-39",
            "fumigant_kind": "phosphine",
            "chamber_count": 4,
            "treated_grams": 128000000,
            "treatment_cents": 76000,
            "treated_on": "2028-11-03",
        },
    ),
    (
        "cashew_vacuum_packing_run",
        "cartoned>packing",
        {
            "code": "CVP-48",
            "pack_format": "vacuum_bag",
            "carton_count": 640,
            "packed_grams": 64000000,
            "packing_cents": 193000,
            "packed_on": "2028-11-05",
        },
    ),
    (
        "cashew_phytosanitary_certificate",
        "issued>inspected",
        {
            "code": "CPC-57",
            "certificate_kind": "phytosanitary",
            "authority_name": "Plant quarantine station",
            "lot_count": 12,
            "certificate_cents": 34000,
            "issued_on": "2028-11-02",
        },
    ),
    (
        "cashew_warehouse_receipt",
        "released>received",
        {
            "code": "CWR-66",
            "warehouse_name": "Cashew export warehouse",
            "carton_count": 640,
            "stored_weight_grams": 70400000,
            "storage_cents": 88000,
            "received_on": "2028-11-04",
        },
    ),
    (
        "cashew_container_loading_order",
        "despatched>stuffed",
        {
            "code": "CCL-75",
            "container_count": 4,
            "loaded_grams": 70400000,
            "loading_cents": 121000,
            "ordered_on": "2028-11-06",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_cashew_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_cashew_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "cashew_consignment",
        {
            "reference": "CSH-214-R1",
            "kernel_grade": "w320",
            "process_kind": "roasted",
            "freight_cents": 1485000,
        },
        {
            "reference": "CSH-214-R2",
            "kernel_grade": "w240",
            "process_kind": "raw",
            "freight_cents": 1095000,
        },
    )
    child = seed(
        "cashew_raw_nut_lot",
        cashew_consignment=pid,
        code="CRN-21-R1",
        supplier_name="Kollam raw cashew supplier",
        bag_count=320,
        raw_weight_grams=256000000,
        lot_cents=312000,
    )
    engine.transition(ACTOR, "cashew_raw_nut_lot", child["id"], "dried")
    engine.transition(ACTOR, "cashew_raw_nut_lot", child["id"], "shelled")
    engine.transition(ACTOR, "cashew_raw_nut_lot", child["id"], "peeled")
    seed(
        "cashew_kernel_grading",
        cashew_consignment=pid,
        code="CKG-30-R1",
        grading_cents=58000,
    )
    assert cashew_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "cashew_raw_nut_lot_by_supplier_name": {"Kollam raw cashew supplier": 1},
        "cashew_kernel_grading_by_state": {"sampled": 1},
    }
    assert cashew_logistics_by_kernel_grade(engine, ACTOR) == {
        "freight_cents_by_kernel_grade": {"w320": 1485000},
        "freight_total_cents": 2580000,
        "freight_known": 2,
    }
    assert cashew_logistics_raw_nut_lot_costs(engine, ACTOR) == {
        "peeled_cashew_raw_nut_lot_totals": {
            "lot_cents": 312000,
            "bag_count": 320,
        },
        "grading_cents_by_state": {"sampled": 58000},
    }
