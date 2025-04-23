"""Outcome tests for the copper_concentrate_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_copper_concentrate_logistics import (
    copper_concentrate_logistics_by_concentrate_kind,
    copper_concentrate_logistics_pipeline,
    copper_concentrate_logistics_stockpile_lot_costs,
)

BEHAVIOUR_CASES = (
    (
        "copper_concentrate_consignment",
        "discharged>stockpiled",
        {
            "reference": "CUC-927",
            "concentrate_kind": "chalcopyrite",
            "destination_kind": "smelter",
            "hold_count": 5,
            "freight_cents": 5480000,
            "ship_on": "2028-10-03",
        },
    ),
    (
        "copper_concentrate_stockpile_lot",
        "loaded>blended",
        {
            "code": "CCSL-24",
            "terminal_name": "Andean concentrate terminal",
            "pile_count": 9,
            "lot_weight_grams": 42000000000,
            "lot_cents": 918000,
            "received_on": "2028-09-26",
        },
    ),
    (
        "copper_concentrate_assay_certificate",
        "passed>assayed",
        {
            "code": "CCAC-35",
            "copper_grade_bp": 2840,
            "moisture_bp": 780,
            "sample_count": 36,
            "assay_cents": 112400,
            "assayed_on": "2028-09-27",
        },
    ),
    (
        "copper_concentrate_moisture_test",
        "within_limit>tested",
        {
            "code": "CCMT-46",
            "moisture_bp": 780,
            "tml_bp": 920,
            "sample_count": 18,
            "test_cents": 63900,
            "tested_on": "2028-09-28",
        },
    ),
    (
        "copper_concentrate_blending_run",
        "loaded>blending",
        {
            "code": "CCBR-57",
            "feed_grams": 21000000000,
            "blended_grams": 20850000000,
            "blending_cents": 486000,
            "run_on": "2028-09-30",
        },
    ),
    (
        "copper_concentrate_imsbc_declaration",
        "rejected>declared",
        {
            "code": "CCID-68",
            "cargo_group": "group_a",
            "document_count": 13,
            "declaration_cents": 34800,
            "declared_on": "2028-09-25",
        },
    ),
    (
        "copper_concentrate_warehouse_receipt",
        "contaminated>received",
        {
            "code": "CCWR-79",
            "warehouse_name": "Port concentrate warehouse",
            "bay_count": 12,
            "stored_weight_grams": 21000000000,
            "storage_cents": 274000,
            "received_on": "2028-10-01",
        },
    ),
    (
        "copper_concentrate_smelter_delivery",
        "delivered>loaded",
        {
            "code": "CCSD-80",
            "smelter_name": "Coastal copper smelter",
            "wagon_count": 96,
            "delivery_grams": 7680000000,
            "delivery_cents": 402000,
            "delivered_on": "2028-10-05",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_copper_concentrate_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_copper_concentrate_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "copper_concentrate_consignment",
        {
            "reference": "CUC-927-R1",
            "concentrate_kind": "chalcopyrite",
            "destination_kind": "smelter",
            "freight_cents": 5480000,
        },
        {
            "reference": "CUC-927-R2",
            "concentrate_kind": "bornite",
            "destination_kind": "smelter",
            "freight_cents": 4295000,
        },
    )
    child = seed(
        "copper_concentrate_stockpile_lot",
        copper_concentrate_consignment=pid,
        code="CCSL-24-R1",
        terminal_name="Andean concentrate terminal",
        pile_count=9,
        lot_cents=918000,
    )
    engine.transition(ACTOR, "copper_concentrate_stockpile_lot", child["id"], "blended")
    engine.transition(ACTOR, "copper_concentrate_stockpile_lot", child["id"], "stockpiled")
    engine.transition(ACTOR, "copper_concentrate_stockpile_lot", child["id"], "loaded")
    seed(
        "copper_concentrate_assay_certificate",
        copper_concentrate_consignment=pid,
        code="CCAC-35-R1",
        assay_cents=112400,
    )
    assert copper_concentrate_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "stockpile_lot_by_terminal_name": {"Andean concentrate terminal": 1},
        "assays_by_state": {"sampled": 1},
    }
    assert copper_concentrate_logistics_by_concentrate_kind(engine, ACTOR) == {
        "freight_cents_by_concentrate_kind": {"chalcopyrite": 5480000},
        "freight_total_cents": 9775000,
        "freight_known": 2,
    }
    assert copper_concentrate_logistics_stockpile_lot_costs(engine, ACTOR) == {
        "loaded_stockpile_lot_totals": {
            "lot_cents": 918000,
            "pile_count": 9,
        },
        "assay_cents_by_state": {"sampled": 112400},
    }
