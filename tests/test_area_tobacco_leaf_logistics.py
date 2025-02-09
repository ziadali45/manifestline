"""Outcome tests for the tobacco_leaf_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_tobacco_leaf_logistics import (
    tobacco_leaf_logistics_by_leaf_kind,
    tobacco_leaf_logistics_case_pack_costs,
    tobacco_leaf_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "tobacco_leaf_consignment",
        "delivered>packed",
        {
            "reference": "TOB-127",
            "leaf_kind": "flue_cured",
            "pack_form": "case",
            "case_count": 640,
            "freight_cents": 1580000,
            "ship_on": "2028-01-12",
        },
    ),
    (
        "tobacco_leaf_case_pack",
        "shipped>pressed",
        {
            "code": "TCP-15",
            "grade_name": "Orange leaf grade two",
            "case_count": 160,
            "pack_weight_grams": 320000000,
            "packing_cents": 167000,
            "packed_on": "2028-01-09",
        },
    ),
    (
        "tobacco_leaf_moisture_test",
        "redried>measured",
        {
            "code": "TMT-24",
            "moisture_bp": 1240,
            "sample_count": 12,
            "test_cents": 39000,
            "tested_on": "2028-01-08",
        },
    ),
    (
        "tobacco_leaf_redrying_run",
        "failed>redrying",
        {
            "code": "TRR-31",
            "plant_name": "Riverbend redrying plant",
            "throughput_grams": 640000000,
            "run_hours": 48,
            "redrying_cents": 289000,
            "run_on": "2028-01-05",
        },
    ),
    (
        "tobacco_leaf_auction_lot",
        "settled>bid",
        {
            "code": "TAL-46",
            "auction_floor": "Central auction floor",
            "bale_count": 210,
            "lot_weight_grams": 210000000,
            "hammer_cents": 441000,
            "auctioned_on": "2028-01-03",
        },
    ),
    (
        "tobacco_leaf_fumigation_treatment",
        "failed>sealed",
        {
            "code": "TFT-58",
            "fumigant": "phosphine",
            "exposure_hours": 120,
            "treatment_cents": 82000,
            "treated_on": "2028-01-10",
        },
    ),
    (
        "tobacco_leaf_bonded_warehouse_receipt",
        "damaged>received",
        {
            "code": "TBW-64",
            "warehouse_name": "Bonded leaf warehouse",
            "case_count": 640,
            "stored_weight_grams": 1280000000,
            "storage_cents": 118000,
            "received_on": "2028-01-13",
        },
    ),
    (
        "tobacco_leaf_excise_movement",
        "discharged>despatched",
        {
            "code": "TEM-73",
            "guarantee_cents": 960000,
            "duty_bp": 1450,
            "movement_cents": 52000,
            "declared_on": "2028-01-11",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_tobacco_leaf_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_tobacco_leaf_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "tobacco_leaf_consignment",
        {
            "reference": "TOB-127-R1",
            "leaf_kind": "flue_cured",
            "pack_form": "case",
            "freight_cents": 1580000,
        },
        {
            "reference": "TOB-127-R2",
            "leaf_kind": "burley",
            "pack_form": "case",
            "freight_cents": 1010000,
        },
    )
    child = seed(
        "tobacco_leaf_case_pack",
        tobacco_leaf_consignment=pid,
        code="TCP-15-R1",
        grade_name="Orange leaf grade two",
        case_count=160,
        packing_cents=167000,
    )
    engine.transition(ACTOR, "tobacco_leaf_case_pack", child["id"], "pressed")
    engine.transition(ACTOR, "tobacco_leaf_case_pack", child["id"], "cased")
    engine.transition(ACTOR, "tobacco_leaf_case_pack", child["id"], "shipped")
    seed(
        "tobacco_leaf_moisture_test",
        tobacco_leaf_consignment=pid,
        code="TMT-24-R1",
        test_cents=39000,
    )
    assert tobacco_leaf_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "tobacco_leaf_case_pack_by_grade_name": {"Orange leaf grade two": 1},
        "tobacco_leaf_moisture_test_by_state": {"sampled": 1},
    }
    assert tobacco_leaf_logistics_by_leaf_kind(engine, ACTOR) == {
        "freight_cents_by_leaf_kind": {"flue_cured": 1580000},
        "freight_total_cents": 2590000,
        "freight_known": 2,
    }
    assert tobacco_leaf_logistics_case_pack_costs(engine, ACTOR) == {
        "shipped_tobacco_leaf_case_pack_totals": {
            "packing_cents": 167000,
            "case_count": 160,
        },
        "test_cents_by_state": {"sampled": 39000},
    }
