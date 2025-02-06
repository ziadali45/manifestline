"""Outcome tests for the natural_rubber_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_natural_rubber_logistics import (
    natural_rubber_logistics_bale_lot_costs,
    natural_rubber_logistics_by_rubber_grade,
    natural_rubber_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "natural_rubber_consignment",
        "delivered>baled",
        {
            "reference": "NRB-208",
            "rubber_grade": "tsr20",
            "pack_form": "bale",
            "bale_count": 1260,
            "freight_cents": 1690000,
            "ship_on": "2028-02-07",
        },
    ),
    (
        "natural_rubber_bale_lot",
        "shipped>wrapped",
        {
            "code": "NRBL-14",
            "wrap_kind": "polythene",
            "bale_count": 315,
            "lot_weight_grams": 1058400000,
            "lot_cents": 342000,
            "packed_on": "2028-02-04",
        },
    ),
    (
        "natural_rubber_dirt_content_test",
        "retested>tested",
        {
            "code": "NRDT-23",
            "dirt_content_bp": 11,
            "volatile_matter_bp": 62,
            "sample_count": 9,
            "test_cents": 51000,
            "tested_on": "2028-02-03",
        },
    ),
    (
        "natural_rubber_latex_tank_loading",
        "sealed>loading",
        {
            "code": "NRLT-32",
            "dry_rubber_content_bp": 6020,
            "loaded_grams": 480000000,
            "ammonia_preserved": True,
            "loading_cents": 128000,
            "loaded_on": "2028-02-06",
        },
    ),
    (
        "natural_rubber_smokehouse_run",
        "failed>smoking",
        {
            "code": "NRSR-41",
            "smokehouse_name": "Estate smokehouse four",
            "sheet_count": 2400,
            "run_hours": 96,
            "smoking_cents": 196000,
            "run_on": "2028-01-30",
        },
    ),
    (
        "natural_rubber_warehouse_receipt",
        "mould_damaged>received",
        {
            "code": "NRWR-50",
            "warehouse_name": "Port rubber warehouse",
            "pallet_count": 84,
            "stored_weight_grams": 4233600000,
            "storage_cents": 142000,
            "received_on": "2028-02-08",
        },
    ),
    (
        "natural_rubber_deforestation_declaration",
        "rejected>mapped",
        {
            "code": "NRDD-59",
            "plot_count": 137,
            "geolocated_share_bp": 9400,
            "declaration_cents": 68000,
            "verified_on": "2028-02-02",
        },
    ),
    (
        "natural_rubber_price_fixation",
        "confirmed>fixed",
        {
            "code": "NRPF-67",
            "exchange": "sicom",
            "contract_count": 24,
            "fixation_cents": 59000,
            "fixed_on": "2028-02-01",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_natural_rubber_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_natural_rubber_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "natural_rubber_consignment",
        {
            "reference": "NRB-208-R1",
            "rubber_grade": "tsr20",
            "pack_form": "bale",
            "freight_cents": 1690000,
        },
        {
            "reference": "NRB-208-R2",
            "rubber_grade": "rss3",
            "pack_form": "bale",
            "freight_cents": 1120000,
        },
    )
    child = seed(
        "natural_rubber_bale_lot",
        natural_rubber_consignment=pid,
        code="NRBL-14-R1",
        wrap_kind="polythene",
        bale_count=315,
        lot_cents=342000,
    )
    engine.transition(ACTOR, "natural_rubber_bale_lot", child["id"], "wrapped")
    engine.transition(ACTOR, "natural_rubber_bale_lot", child["id"], "palletised")
    engine.transition(ACTOR, "natural_rubber_bale_lot", child["id"], "shipped")
    seed(
        "natural_rubber_dirt_content_test",
        natural_rubber_consignment=pid,
        code="NRDT-23-R1",
        test_cents=51000,
    )
    assert natural_rubber_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "natural_rubber_bale_lot_by_wrap_kind": {"polythene": 1},
        "natural_rubber_dirt_content_test_by_state": {"sampled": 1},
    }
    assert natural_rubber_logistics_by_rubber_grade(engine, ACTOR) == {
        "freight_cents_by_rubber_grade": {"tsr20": 1690000},
        "freight_total_cents": 2810000,
        "freight_known": 2,
    }
    assert natural_rubber_logistics_bale_lot_costs(engine, ACTOR) == {
        "shipped_natural_rubber_bale_lot_totals": {
            "lot_cents": 342000,
            "bale_count": 315,
        },
        "test_cents_by_state": {"sampled": 51000},
    }
