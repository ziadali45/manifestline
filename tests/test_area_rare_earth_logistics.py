"""Outcome tests for the rare_earth_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_rare_earth_logistics import (
    rare_earth_logistics_by_oxide_kind,
    rare_earth_logistics_pipeline,
    rare_earth_logistics_rare_earth_oxide_lot_costs,
)

BEHAVIOUR_CASES = (
    (
        "rare_earth_consignment",
        "delivered>packed",
        {
            "reference": "REE-317",
            "oxide_kind": "neodymium",
            "separation_stage": "separated_oxide",
            "drum_count": 380,
            "freight_cents": 2210000,
            "ship_on": "2029-02-12",
        },
    ),
    (
        "rare_earth_oxide_lot",
        "shipped>sealed",
        {
            "code": "REOL-13",
            "refinery_name": "Kuantan separation refinery",
            "drum_count": 190,
            "lot_weight_grams": 47500000,
            "lot_cents": 486000,
            "packed_on": "2029-02-08",
        },
    ),
    (
        "rare_earth_purity_assay",
        "retested>assayed",
        {
            "code": "REPA-21",
            "purity_bp": 9950,
            "impurity_bp": 38,
            "sample_count": 30,
            "test_cents": 142000,
            "tested_on": "2029-02-05",
        },
    ),
    (
        "rare_earth_separation_run",
        "failed>separating",
        {
            "code": "RESR-29",
            "plant_name": "Narva separation plant",
            "feed_grams": 68000000,
            "oxide_grams": 21400000,
            "separation_cents": 358000,
            "run_on": "2029-02-15",
        },
    ),
    (
        "rare_earth_export_quota_declaration",
        "rejected>declared",
        {
            "code": "REQD-37",
            "quota_kind": "export",
            "licence_count": 4,
            "declaration_cents": 69000,
            "declared_on": "2029-02-01",
        },
    ),
    (
        "rare_earth_bonded_warehouse_receipt",
        "quarantined>received",
        {
            "code": "REBWR-45",
            "warehouse_name": "Rotterdam bonded metals store",
            "drum_count": 380,
            "stored_weight_grams": 95000000,
            "storage_cents": 173000,
            "received_on": "2029-02-10",
        },
    ),
    (
        "rare_earth_magnet_alloy_batch",
        "finished>milled",
        {
            "code": "REMAB-53",
            "alloy_kind": "ndfeb",
            "coating_kind": "nickel",
            "batch_count": 12,
            "alloy_grams": 9600000,
            "alloy_cents": 429000,
            "cast_on": "2029-02-18",
        },
    ),
    (
        "rare_earth_bulk_bag_order",
        "despatched>bagged",
        {
            "code": "REBBO-61",
            "bag_count": 240,
            "bagged_grams": 240000000,
            "bagging_cents": 99000,
            "ordered_on": "2029-02-11",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_rare_earth_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_rare_earth_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "rare_earth_consignment",
        {
            "reference": "REE-317-R1",
            "oxide_kind": "neodymium",
            "separation_stage": "separated_oxide",
            "freight_cents": 2210000,
        },
        {
            "reference": "REE-318-R2",
            "oxide_kind": "dysprosium",
            "separation_stage": "separated_oxide",
            "freight_cents": 1640000,
        },
    )
    child = seed(
        "rare_earth_oxide_lot",
        rare_earth_consignment=pid,
        code="REOL-13-R1",
        refinery_name="Kuantan separation refinery",
        drum_count=190,
        lot_cents=486000,
    )
    engine.transition(ACTOR, "rare_earth_oxide_lot", child["id"], "sealed")
    engine.transition(ACTOR, "rare_earth_oxide_lot", child["id"], "loaded")
    engine.transition(ACTOR, "rare_earth_oxide_lot", child["id"], "shipped")
    seed(
        "rare_earth_purity_assay",
        rare_earth_consignment=pid,
        code="REPA-21-R1",
        test_cents=142000,
    )
    assert rare_earth_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "rare_earth_oxide_lot_by_refinery_name": {"Kuantan separation refinery": 1},
        "rare_earth_purity_assay_by_state": {"sampled": 1},
    }
    assert rare_earth_logistics_by_oxide_kind(engine, ACTOR) == {
        "freight_cents_by_oxide_kind": {"neodymium": 2210000},
        "freight_total_cents": 3850000,
        "freight_known": 2,
    }
    assert rare_earth_logistics_rare_earth_oxide_lot_costs(engine, ACTOR) == {
        "shipped_rare_earth_oxide_lot_totals": {
            "lot_cents": 486000,
            "drum_count": 190,
        },
        "test_cents_by_state": {"sampled": 142000},
    }
