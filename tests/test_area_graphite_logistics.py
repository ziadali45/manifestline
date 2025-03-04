"""Outcome tests for the graphite_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_graphite_logistics import (
    graphite_logistics_by_graphite_kind,
    graphite_logistics_graphite_flake_lot_costs,
    graphite_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "graphite_consignment",
        "delivered>bagged",
        {
            "reference": "GRA-428",
            "graphite_kind": "flake",
            "mesh_class": "medium",
            "bag_count": 1200,
            "freight_cents": 860000,
            "ship_on": "2028-06-19",
        },
    ),
    (
        "graphite_flake_lot",
        "shipped>bagged",
        {
            "code": "GFL-15",
            "mine_name": "Balama graphite mine",
            "bag_count": 600,
            "lot_weight_grams": 600000000,
            "lot_cents": 238000,
            "packed_on": "2028-06-15",
        },
    ),
    (
        "graphite_carbon_assay",
        "retested>tested",
        {
            "code": "GCA-23",
            "carbon_bp": 9640,
            "ash_bp": 210,
            "sample_count": 18,
            "test_cents": 54000,
            "tested_on": "2028-06-12",
        },
    ),
    (
        "graphite_spheronisation_run",
        "failed>milling",
        {
            "code": "GSR-31",
            "plant_name": "Vittangi spheronisation plant",
            "feed_grams": 180000000,
            "spherical_grams": 126000000,
            "processing_cents": 287000,
            "run_on": "2028-06-22",
        },
    ),
    (
        "graphite_export_control_declaration",
        "rejected>submitted",
        {
            "code": "GECD-39",
            "control_kind": "battery_grade",
            "licence_count": 3,
            "declaration_cents": 38000,
            "declared_on": "2028-06-10",
        },
    ),
    (
        "graphite_warehouse_receipt",
        "damp>received",
        {
            "code": "GWR-47",
            "warehouse_name": "Qingdao graphite warehouse",
            "pallet_count": 480,
            "stored_weight_grams": 1200000000,
            "storage_cents": 108000,
            "received_on": "2028-06-17",
        },
    ),
    (
        "graphite_anode_material_batch",
        "qualified>granulated",
        {
            "code": "GAMB-55",
            "anode_kind": "blend",
            "coating_kind": "pitch",
            "batch_count": 20,
            "material_grams": 400000000,
            "material_cents": 512000,
            "blended_on": "2028-06-25",
        },
    ),
    (
        "graphite_bulk_bag_filling_order",
        "despatched>filled",
        {
            "code": "GBBFO-63",
            "bag_count": 1200,
            "filled_grams": 1200000000,
            "filling_cents": 84000,
            "ordered_on": "2028-06-18",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_graphite_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_graphite_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "graphite_consignment",
        {
            "reference": "GRA-428-R1",
            "graphite_kind": "flake",
            "mesh_class": "medium",
            "freight_cents": 860000,
        },
        {
            "reference": "GRA-429-R2",
            "graphite_kind": "synthetic",
            "mesh_class": "medium",
            "freight_cents": 620000,
        },
    )
    child = seed(
        "graphite_flake_lot",
        graphite_consignment=pid,
        code="GFL-15-R1",
        mine_name="Balama graphite mine",
        bag_count=600,
        lot_cents=238000,
    )
    engine.transition(ACTOR, "graphite_flake_lot", child["id"], "bagged")
    engine.transition(ACTOR, "graphite_flake_lot", child["id"], "palletised")
    engine.transition(ACTOR, "graphite_flake_lot", child["id"], "shipped")
    seed(
        "graphite_carbon_assay",
        graphite_consignment=pid,
        code="GCA-23-R1",
        test_cents=54000,
    )
    assert graphite_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "graphite_flake_lot_by_mine_name": {"Balama graphite mine": 1},
        "graphite_carbon_assay_by_state": {"sampled": 1},
    }
    assert graphite_logistics_by_graphite_kind(engine, ACTOR) == {
        "freight_cents_by_graphite_kind": {"flake": 860000},
        "freight_total_cents": 1480000,
        "freight_known": 2,
    }
    assert graphite_logistics_graphite_flake_lot_costs(engine, ACTOR) == {
        "shipped_graphite_flake_lot_totals": {
            "lot_cents": 238000,
            "bag_count": 600,
        },
        "test_cents_by_state": {"sampled": 54000},
    }
