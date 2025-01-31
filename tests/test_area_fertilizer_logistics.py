"""Outcome tests for the fertilizer_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_fertilizer_logistics import (
    fertilizer_logistics_bagging_costs,
    fertilizer_logistics_by_product_kind,
    fertilizer_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "fertilizer_consignment",
        "delivered>blended",
        {
            "reference": "FZ-815",
            "product_kind": "urea",
            "form": "granular",
            "load_grams": 24000000000,
            "freight_cents": 3120000,
            "ship_on": "2027-10-11",
        },
    ),
    (
        "fertilizer_blending_run",
        "released>blended",
        {
            "code": "FBR-44",
            "nutrient_bp": 4600,
            "batch_grams": 8000000000,
            "blending_cents": 486000,
            "blended_on": "2027-10-08",
        },
    ),
    (
        "fertilizer_bagging_line",
        "completed>running",
        {
            "code": "FBL-19",
            "bag_count": 480000,
            "bag_weight_grams": 50000,
            "seal_failure_bp": 8,
            "bagging_cents": 924000,
            "bagged_on": "2027-10-09",
        },
    ),
    (
        "fertilizer_silo_allocation",
        "emptied>filling",
        {
            "code": "FSA-71",
            "silo_name": "Silo 4 north terminal",
            "allocated_grams": 12000000000,
            "moisture_bp": 420,
            "allocation_cents": 268000,
            "allocated_on": "2027-10-10",
        },
    ),
    (
        "fertilizer_nutrient_assay",
        "certified>analysed",
        {
            "code": "FNA-58",
            "method": "titration",
            "nitrogen_bp": 4620,
            "sample_count": 12,
            "assay_cents": 94000,
            "sampled_on": "2027-10-07",
        },
    ),
    (
        "fertilizer_caking_treatment",
        "verified>sprayed",
        {
            "code": "FCT-26",
            "coating_kind": "oil",
            "dosage_bp": 85,
            "treated_grams": 16000000000,
            "treatment_cents": 412000,
            "treated_on": "2027-10-09",
        },
    ),
    (
        "fertilizer_hazard_label_batch",
        "verified>printed",
        {
            "code": "FHL-83",
            "hazard_class": "environmental",
            "label_count": 480000,
            "language_count": 3,
            "ghs_compliant": True,
            "label_cents": 156000,
            "printed_on": "2027-10-10",
        },
    ),
    (
        "fertilizer_spreader_delivery",
        "invoiced>routed",
        {
            "code": "FSD-37",
            "farm_name": "Elm Farm cooperative",
            "delivered_grams": 45000000,
            "spread_width_mm": 24000,
            "delivery_cents": 187000,
            "delivered_on": "2027-10-16",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_fertilizer_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_fertilizer_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "fertilizer_consignment",
        {
            "reference": "FZ-815-R1",
            "product_kind": "urea",
            "form": "granular",
            "freight_cents": 3120000,
        },
        {
            "reference": "FZ-815-R2",
            "product_kind": "dap",
            "form": "granular",
            "freight_cents": 1485000,
        },
    )
    child = seed(
        "fertilizer_bagging_line",
        fertilizer_consignment=pid,
        code="FBL-19-R1",
        bag_count=480000,
        bagging_cents=924000,
    )
    engine.transition(ACTOR, "fertilizer_bagging_line", child["id"], "running")
    engine.transition(ACTOR, "fertilizer_bagging_line", child["id"], "completed")
    seed(
        "fertilizer_nutrient_assay",
        fertilizer_consignment=pid,
        code="FNA-58-R1",
        method="titration",
        assay_cents=94000,
    )
    seed(
        "fertilizer_caking_treatment",
        fertilizer_consignment=pid,
        code="FCT-26-R1",
        coating_kind="oil",
    )
    assert fertilizer_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "fertilizer_caking_treatment_by_coating_kind": {"oil": 1},
        "fertilizer_nutrient_assay_by_state": {"sampled": 1},
    }
    assert fertilizer_logistics_by_product_kind(engine, ACTOR) == {
        "freight_cents_by_product_kind": {"urea": 3120000},
        "freight_total_cents": 4605000,
        "freight_known": 2,
    }
    assert fertilizer_logistics_bagging_costs(engine, ACTOR) == {
        "completed_fertilizer_bagging_line_totals": {"bagging_cents": 924000, "bag_count": 480000},
        "assay_cents_by_state": {"sampled": 94000},
    }
