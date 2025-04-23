"""Outcome tests for the soda_ash_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_soda_ash_logistics import (
    soda_ash_logistics_by_soda_kind,
    soda_ash_logistics_pipeline,
    soda_ash_logistics_silo_lot_costs,
)

BEHAVIOUR_CASES = (
    (
        "soda_ash_consignment",
        "delivered>bagged",
        {
            "reference": "SDA-274",
            "soda_kind": "dense",
            "pack_kind": "big_bag",
            "bag_count": 18400,
            "freight_cents": 2760000,
            "ship_on": "2029-02-18",
        },
    ),
    (
        "soda_ash_silo_lot",
        "loaded>screened",
        {
            "code": "SASL-21",
            "plant_name": "Lakeside soda works",
            "bag_count": 9200,
            "lot_weight_grams": 9200000000,
            "lot_cents": 384000,
            "siloed_on": "2029-02-12",
        },
    ),
    (
        "soda_ash_assay_certificate",
        "passed>tested",
        {
            "code": "SAA-32",
            "purity_bp": 9940,
            "chloride_bp": 85,
            "sample_count": 18,
            "assay_cents": 59200,
            "tested_on": "2029-02-11",
        },
    ),
    (
        "soda_ash_bagging_run",
        "palletised>bagging",
        {
            "code": "SABR-43",
            "bag_kind": "woven_pp",
            "bag_count": 18400,
            "filled_grams": 9200000000,
            "bagging_cents": 247000,
            "run_on": "2029-02-15",
        },
    ),
    (
        "soda_ash_caking_inspection",
        "passed>inspecting",
        {
            "code": "SACI-54",
            "moisture_bp": 38,
            "caked_bag_count": 126,
            "inspection_cents": 41300,
            "inspected_on": "2029-02-16",
        },
    ),
    (
        "soda_ash_export_declaration",
        "rejected>filed",
        {
            "code": "SAED-65",
            "end_use_kind": "glass_making",
            "document_count": 9,
            "declaration_cents": 27400,
            "filed_on": "2029-02-10",
        },
    ),
    (
        "soda_ash_warehouse_receipt",
        "damaged>received",
        {
            "code": "SAWR-76",
            "warehouse_name": "Portside dry bulk store",
            "bag_count": 18400,
            "stored_weight_grams": 9200000000,
            "storage_cents": 168000,
            "received_on": "2029-02-17",
        },
    ),
    (
        "soda_ash_bulk_loading_order",
        "despatched>loading",
        {
            "code": "SABL-87",
            "hold_count": 5,
            "loaded_grams": 4600000000,
            "loading_cents": 319000,
            "ordered_on": "2029-02-19",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_soda_ash_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_soda_ash_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "soda_ash_consignment",
        {
            "reference": "SDA-274-R1",
            "soda_kind": "dense",
            "pack_kind": "big_bag",
            "freight_cents": 2760000,
        },
        {
            "reference": "SDA-274-R2",
            "soda_kind": "light",
            "pack_kind": "big_bag",
            "freight_cents": 1985000,
        },
    )
    child = seed(
        "soda_ash_silo_lot",
        soda_ash_consignment=pid,
        code="SASL-21-R1",
        plant_name="Lakeside soda works",
        bag_count=9200,
        lot_cents=384000,
    )
    engine.transition(ACTOR, "soda_ash_silo_lot", child["id"], "screened")
    engine.transition(ACTOR, "soda_ash_silo_lot", child["id"], "siloed")
    engine.transition(ACTOR, "soda_ash_silo_lot", child["id"], "loaded")
    seed(
        "soda_ash_assay_certificate",
        soda_ash_consignment=pid,
        code="SAA-32-R1",
        assay_cents=59200,
    )
    assert soda_ash_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "silo_lot_by_plant_name": {"Lakeside soda works": 1},
        "assays_by_state": {"sampled": 1},
    }
    assert soda_ash_logistics_by_soda_kind(engine, ACTOR) == {
        "freight_cents_by_soda_kind": {"dense": 2760000},
        "freight_total_cents": 4745000,
        "freight_known": 2,
    }
    assert soda_ash_logistics_silo_lot_costs(engine, ACTOR) == {
        "loaded_silo_lot_totals": {
            "lot_cents": 384000,
            "bag_count": 9200,
        },
        "assay_cents_by_state": {"sampled": 59200},
    }
