"""Outcome tests for the barley_malt_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_barley_malt_logistics import (
    barley_malt_logistics_by_malt_kind,
    barley_malt_logistics_lot_costs,
    barley_malt_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "barley_malt_shipment",
        "delivered>malted",
        {
            "reference": "BML-758",
            "malt_kind": "pale_ale",
            "barley_class": "two_row",
            "bag_count": 8400,
            "freight_cents": 936500,
            "ship_on": "2029-01-25",
        },
    ),
    (
        "barley_malting_lot",
        "bagged>germinated",
        {
            "code": "BMML-22",
            "malthouse_name": "East Anglia malthouse",
            "bag_count": 4200,
            "lot_weight_grams": 210000000,
            "malting_cents": 415000,
            "malted_on": "2029-01-18",
        },
    ),
    (
        "barley_malt_analysis_certificate",
        "passed>analysed",
        {
            "code": "BMAC-31",
            "extract_bp": 8150,
            "moisture_bp": 430,
            "protein_bp": 980,
            "sample_count": 15,
            "analysis_cents": 69000,
            "analysed_on": "2029-01-19",
        },
    ),
    (
        "barley_malt_silo_receipt",
        "released>received",
        {
            "code": "BMSR-40",
            "silo_name": "Malt terminal silo",
            "bag_count": 8400,
            "stored_grams": 420000000,
            "storage_cents": 104000,
            "received_on": "2029-01-21",
        },
    ),
    (
        "barley_malt_food_safety_declaration",
        "verified>declared",
        {
            "code": "BMFD-49",
            "hazard_kind": "mycotoxin",
            "supplier_count": 23,
            "declaration_cents": 42000,
            "declared_on": "2029-01-17",
        },
    ),
    (
        "barley_steeping_run",
        "transferred>steeping",
        {
            "code": "BMSU-58",
            "vessel_name": "Steep vessel four",
            "batch_count": 7,
            "steeped_grams": 175000000,
            "steeping_cents": 93000,
            "run_on": "2029-01-16",
        },
    ),
    (
        "barley_kilning_run",
        "cooled>kilning",
        {
            "code": "BMKR-67",
            "kiln_name": "Kiln house two",
            "batch_count": 7,
            "kilned_grams": 168000000,
            "kilning_cents": 141000,
            "run_on": "2029-01-20",
        },
    ),
    (
        "barley_malt_bagging_order",
        "despatched>bagging",
        {
            "code": "BMBO-76",
            "line_name": "Malt bagging line one",
            "bag_count": 4200,
            "bagged_grams": 210000000,
            "bagging_cents": 128000,
            "ordered_on": "2029-01-22",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_barley_malt_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_barley_malt_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "barley_malt_shipment",
        {
            "reference": "BML-758-R1",
            "malt_kind": "pale_ale",
            "barley_class": "two_row",
            "freight_cents": 936500,
        },
        {
            "reference": "BML-758-R2",
            "malt_kind": "pilsner",
            "barley_class": "two_row",
            "freight_cents": 671250,
        },
    )
    child = seed(
        "barley_malting_lot",
        barley_malt_shipment=pid,
        code="BMML-22-R1",
        malthouse_name="East Anglia malthouse",
        bag_count=4200,
        malting_cents=415000,
    )
    engine.transition(ACTOR, "barley_malting_lot", child["id"], "germinated")
    engine.transition(ACTOR, "barley_malting_lot", child["id"], "kilned")
    engine.transition(ACTOR, "barley_malting_lot", child["id"], "bagged")
    seed(
        "barley_malt_analysis_certificate",
        barley_malt_shipment=pid,
        code="BMAC-31-R1",
        analysis_cents=69000,
    )
    assert barley_malt_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {
            "contracted": 1,
            "cancelled": 1,
        },
        "lots_by_malthouse_name": {
            "East Anglia malthouse": 1,
        },
        "assays_by_state": {
            "sampled": 1,
        },
    }
    assert barley_malt_logistics_by_malt_kind(engine, ACTOR) == {
        "by_malt_kind": {
            "pale_ale": 936500,
        },
        "freight_total_cents": 1607750,
        "freight_known": 2,
    }
    assert barley_malt_logistics_lot_costs(engine, ACTOR) == {
        "lot_totals": {
            "malting_cents": 415000,
            "bag_count": 4200,
        },
        "assay_cents_by_state": {
            "sampled": 69000,
        },
    }
