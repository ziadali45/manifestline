"""Outcome tests for the wood_pellet_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_wood_pellet_logistics import (
    wood_pellet_logistics_by_pellet_kind,
    wood_pellet_logistics_lot_costs,
    wood_pellet_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "wood_pellet_shipment",
        "delivered>bagged",
        {
            "reference": "WPL-427",
            "pellet_kind": "industrial",
            "certification_class": "industrial_grade",
            "bag_count": 9600,
            "freight_cents": 864000,
            "ship_on": "2028-11-21",
        },
    ),
    (
        "wood_pellet_production_lot",
        "bagged>cooled",
        {
            "code": "WPPL-24",
            "mill_name": "Baltic pellet mill",
            "bag_count": 3200,
            "lot_weight_grams": 4800000000,
            "production_cents": 529000,
            "produced_on": "2028-11-14",
        },
    ),
    (
        "wood_pellet_quality_certificate",
        "passed>tested",
        {
            "code": "WPQC-33",
            "moisture_bp": 740,
            "ash_bp": 65,
            "fines_bp": 38,
            "sample_count": 18,
            "test_cents": 64000,
            "tested_on": "2028-11-15",
        },
    ),
    (
        "wood_pellet_silo_receipt",
        "released>received",
        {
            "code": "WPSR-42",
            "silo_name": "Riga port silo",
            "bag_count": 9600,
            "stored_grams": 14400000000,
            "storage_cents": 148000,
            "received_on": "2028-11-18",
        },
    ),
    (
        "wood_pellet_sustainability_declaration",
        "verified>declared",
        {
            "code": "WPSD-51",
            "scheme_kind": "sbp",
            "feedstock_kind": "residues",
            "supplier_count": 14,
            "declaration_cents": 47000,
            "declared_on": "2028-11-12",
        },
    ),
    (
        "wood_pellet_bagging_run",
        "palletised>bagging",
        {
            "code": "WPBR-60",
            "line_name": "Bagging line three",
            "bag_count": 3200,
            "bagged_grams": 4800000000,
            "bagging_cents": 176000,
            "run_on": "2028-11-19",
        },
    ),
    (
        "wood_pellet_dust_control_inspection",
        "passed>inspected",
        {
            "code": "WPDI-69",
            "area_name": "Silo gallery",
            "dust_bp": 22,
            "zone_count": 6,
            "inspection_cents": 38000,
            "inspected_on": "2028-11-16",
        },
    ),
    (
        "wood_pellet_vessel_loading_order",
        "completed>loading",
        {
            "code": "WPVO-78",
            "loader_name": "Riga bulk loader",
            "hold_count": 5,
            "loaded_grams": 14400000000,
            "loading_cents": 296000,
            "ordered_on": "2028-11-20",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_wood_pellet_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_wood_pellet_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "wood_pellet_shipment",
        {
            "reference": "WPL-427-R1",
            "pellet_kind": "industrial",
            "certification_class": "industrial_grade",
            "freight_cents": 864000,
        },
        {
            "reference": "WPL-427-R2",
            "pellet_kind": "residential",
            "certification_class": "industrial_grade",
            "freight_cents": 612500,
        },
    )
    child = seed(
        "wood_pellet_production_lot",
        wood_pellet_shipment=pid,
        code="WPPL-24-R1",
        mill_name="Baltic pellet mill",
        bag_count=3200,
        production_cents=529000,
    )
    engine.transition(ACTOR, "wood_pellet_production_lot", child["id"], "cooled")
    engine.transition(ACTOR, "wood_pellet_production_lot", child["id"], "screened")
    engine.transition(ACTOR, "wood_pellet_production_lot", child["id"], "bagged")
    seed(
        "wood_pellet_quality_certificate",
        wood_pellet_shipment=pid,
        code="WPQC-33-R1",
        test_cents=64000,
    )
    assert wood_pellet_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {
            "contracted": 1,
            "cancelled": 1,
        },
        "lots_by_mill_name": {
            "Baltic pellet mill": 1,
        },
        "assays_by_state": {
            "sampled": 1,
        },
    }
    assert wood_pellet_logistics_by_pellet_kind(engine, ACTOR) == {
        "by_pellet_kind": {
            "industrial": 864000,
        },
        "freight_total_cents": 1476500,
        "freight_known": 2,
    }
    assert wood_pellet_logistics_lot_costs(engine, ACTOR) == {
        "lot_totals": {
            "production_cents": 529000,
            "bag_count": 3200,
        },
        "assay_cents_by_state": {
            "sampled": 64000,
        },
    }
