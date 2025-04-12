"""Outcome tests for the manganese_ore_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_manganese_ore_logistics import (
    manganese_ore_logistics_by_ore_kind,
    manganese_ore_logistics_pipeline,
    manganese_ore_logistics_stockpile_lot_costs,
)

BEHAVIOUR_CASES = (
    (
        "manganese_ore_consignment",
        "discharged>stockpiled",
        {
            "reference": "MNO-743",
            "ore_kind": "lump_ore",
            "grade_class": "high_grade",
            "hold_count": 6,
            "freight_cents": 3675000,
            "ship_on": "2029-08-21",
        },
    ),
    (
        "manganese_ore_stockpile_lot",
        "loaded>crushed",
        {
            "code": "MOSL-13",
            "mine_name": "Kalahari manganese mine",
            "pile_count": 11,
            "lot_weight_grams": 54000000000,
            "lot_cents": 764000,
            "mined_on": "2029-08-14",
        },
    ),
    (
        "manganese_ore_assay_certificate",
        "passed>assayed",
        {
            "code": "MOAC-25",
            "manganese_grade_bp": 4650,
            "iron_content_bp": 820,
            "sample_count": 30,
            "assay_cents": 98700,
            "assayed_on": "2029-08-15",
        },
    ),
    (
        "manganese_ore_sintering_run",
        "crushed>sintering",
        {
            "code": "MOSR-36",
            "feed_grams": 12000000000,
            "sinter_grams": 10900000000,
            "sintering_cents": 531000,
            "run_on": "2029-08-18",
        },
    ),
    (
        "manganese_ore_washing_plant_run",
        "dewatered>washing",
        {
            "code": "MOWR-47",
            "feed_grams": 9000000000,
            "washed_grams": 7350000000,
            "washing_cents": 318000,
            "run_on": "2029-08-17",
        },
    ),
    (
        "manganese_ore_export_declaration",
        "rejected>filed",
        {
            "code": "MOED-58",
            "end_use_kind": "ferromanganese",
            "document_count": 10,
            "declaration_cents": 30100,
            "filed_on": "2029-08-13",
        },
    ),
    (
        "manganese_ore_port_stockyard_receipt",
        "contaminated>received",
        {
            "code": "MOPR-69",
            "stockyard_name": "Bulk ore stockyard",
            "pile_count": 8,
            "stored_weight_grams": 27000000000,
            "storage_cents": 219000,
            "received_on": "2029-08-19",
        },
    ),
    (
        "manganese_ore_ferroalloy_delivery",
        "delivered>loaded",
        {
            "code": "MOFD-70",
            "plant_name": "Alloy works furnace plant",
            "wagon_count": 72,
            "delivery_grams": 5760000000,
            "delivery_cents": 346000,
            "delivered_on": "2029-08-23",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_manganese_ore_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_manganese_ore_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "manganese_ore_consignment",
        {
            "reference": "MNO-743-R1",
            "ore_kind": "lump_ore",
            "grade_class": "high_grade",
            "freight_cents": 3675000,
        },
        {
            "reference": "MNO-743-R2",
            "ore_kind": "fines",
            "grade_class": "high_grade",
            "freight_cents": 2580000,
        },
    )
    child = seed(
        "manganese_ore_stockpile_lot",
        manganese_ore_consignment=pid,
        code="MOSL-13-R1",
        mine_name="Kalahari manganese mine",
        pile_count=11,
        lot_cents=764000,
    )
    engine.transition(ACTOR, "manganese_ore_stockpile_lot", child["id"], "crushed")
    engine.transition(ACTOR, "manganese_ore_stockpile_lot", child["id"], "screened")
    engine.transition(ACTOR, "manganese_ore_stockpile_lot", child["id"], "loaded")
    seed(
        "manganese_ore_assay_certificate",
        manganese_ore_consignment=pid,
        code="MOAC-25-R1",
        assay_cents=98700,
    )
    assert manganese_ore_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "stockpile_lot_by_mine_name": {"Kalahari manganese mine": 1},
        "assays_by_state": {"sampled": 1},
    }
    assert manganese_ore_logistics_by_ore_kind(engine, ACTOR) == {
        "freight_cents_by_ore_kind": {"lump_ore": 3675000},
        "freight_total_cents": 6255000,
        "freight_known": 2,
    }
    assert manganese_ore_logistics_stockpile_lot_costs(engine, ACTOR) == {
        "loaded_stockpile_lot_totals": {
            "lot_cents": 764000,
            "pile_count": 11,
        },
        "assay_cents_by_state": {"sampled": 98700},
    }
