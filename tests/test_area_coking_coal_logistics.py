"""Outcome tests for the coking_coal_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_coking_coal_logistics import (
    coking_coal_logistics_by_coal_kind,
    coking_coal_logistics_lot_costs,
    coking_coal_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "coking_coal_shipment",
        "delivered>stockpiled",
        {
            "reference": "CCO-318",
            "coal_kind": "hard_coking",
            "rank_class": "prime",
            "wagon_count": 540,
            "freight_cents": 2215000,
            "ship_on": "2029-02-18",
        },
    ),
    (
        "coking_coal_wash_lot",
        "stockpiled>washed",
        {
            "code": "CCWL-21",
            "plant_name": "Bowen basin wash plant",
            "wagon_count": 180,
            "lot_weight_grams": 12600000000,
            "washing_cents": 447000,
            "washed_on": "2029-02-12",
        },
    ),
    (
        "coking_coal_quality_certificate",
        "passed>tested",
        {
            "code": "CCQC-30",
            "ash_bp": 960,
            "sulphur_bp": 55,
            "volatile_matter_bp": 2180,
            "sample_count": 30,
            "test_cents": 108000,
            "tested_on": "2029-02-13",
        },
    ),
    (
        "coking_coal_blend_recipe",
        "completed>approved",
        {
            "code": "CCBR-39",
            "blend_kind": "ternary",
            "target_csr_bp": 6800,
            "component_count": 3,
            "blending_cents": 76000,
            "approved_on": "2029-02-10",
        },
    ),
    (
        "coking_coal_stockpile_receipt",
        "reclaimed>received",
        {
            "code": "CCSR-48",
            "stockyard_name": "Gladstone coal stockyard",
            "wagon_count": 540,
            "stored_grams": 37800000000,
            "storage_cents": 319000,
            "received_on": "2029-02-15",
        },
    ),
    (
        "coking_coal_dangerous_goods_declaration",
        "verified>declared",
        {
            "code": "CCDG-57",
            "hazard_kind": "self_heating",
            "gas_bp": 12,
            "hold_count": 9,
            "declaration_cents": 53000,
            "declared_on": "2029-02-11",
        },
    ),
    (
        "coking_coal_rail_consist",
        "departed>loading",
        {
            "code": "CCRC-66",
            "rail_operator": "Central Queensland rail",
            "wagon_count": 180,
            "consist_grams": 12600000000,
            "haulage_cents": 486000,
            "assembled_on": "2029-02-14",
        },
    ),
    (
        "coking_coal_port_loading_order",
        "completed>loading",
        {
            "code": "CCLO-75",
            "loader_name": "RG Tanna shiploader",
            "hold_count": 9,
            "loaded_grams": 37800000000,
            "loading_cents": 812000,
            "ordered_on": "2029-02-16",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_coking_coal_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_coking_coal_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "coking_coal_shipment",
        {
            "reference": "CCO-318-R1",
            "coal_kind": "hard_coking",
            "rank_class": "prime",
            "freight_cents": 2215000,
        },
        {
            "reference": "CCO-318-R2",
            "coal_kind": "semi_hard",
            "rank_class": "prime",
            "freight_cents": 1580000,
        },
    )
    child = seed(
        "coking_coal_wash_lot",
        coking_coal_shipment=pid,
        code="CCWL-21-R1",
        plant_name="Bowen basin wash plant",
        wagon_count=180,
        washing_cents=447000,
    )
    engine.transition(ACTOR, "coking_coal_wash_lot", child["id"], "washed")
    engine.transition(ACTOR, "coking_coal_wash_lot", child["id"], "dried")
    engine.transition(ACTOR, "coking_coal_wash_lot", child["id"], "stockpiled")
    seed(
        "coking_coal_quality_certificate",
        coking_coal_shipment=pid,
        code="CCQC-30-R1",
        test_cents=108000,
    )
    assert coking_coal_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {
            "nominated": 1,
            "cancelled": 1,
        },
        "lots_by_plant_name": {
            "Bowen basin wash plant": 1,
        },
        "assays_by_state": {
            "sampled": 1,
        },
    }
    assert coking_coal_logistics_by_coal_kind(engine, ACTOR) == {
        "by_coal_kind": {
            "hard_coking": 2215000,
        },
        "freight_total_cents": 3795000,
        "freight_known": 2,
    }
    assert coking_coal_logistics_lot_costs(engine, ACTOR) == {
        "lot_totals": {
            "washing_cents": 447000,
            "wagon_count": 180,
        },
        "assay_cents_by_state": {
            "sampled": 108000,
        },
    }
