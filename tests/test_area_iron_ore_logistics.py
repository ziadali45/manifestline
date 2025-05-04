"""Outcome tests for the iron_ore_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_iron_ore_logistics import (
    iron_ore_logistics_by_ore_kind,
    iron_ore_logistics_lot_costs,
    iron_ore_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "iron_ore_shipment",
        "delivered>stockpiled",
        {
            "reference": "IOR-211",
            "ore_kind": "hematite",
            "grade_class": "direct_shipping",
            "wagon_count": 612,
            "freight_cents": 1840000,
            "ship_on": "2028-10-12",
        },
    ),
    (
        "iron_ore_stockpile_lot",
        "loaded>sampled",
        {
            "code": "IOSL-18",
            "stockpile_name": "North ridge stockpile",
            "wagon_count": 204,
            "lot_weight_grams": 16320000000,
            "handling_cents": 386000,
            "formed_on": "2028-10-08",
        },
    ),
    (
        "iron_ore_assay_certificate",
        "passed>assayed",
        {
            "code": "IOAC-27",
            "iron_content_bp": 6240,
            "silica_bp": 410,
            "alumina_bp": 180,
            "sample_count": 24,
            "assay_cents": 92000,
            "assayed_on": "2028-10-09",
        },
    ),
    (
        "iron_ore_train_rake",
        "departed>loading",
        {
            "code": "IOTR-36",
            "rail_operator": "Pilbara heavy haul",
            "wagon_count": 204,
            "rake_weight_grams": 16320000000,
            "haulage_cents": 512000,
            "assembled_on": "2028-10-10",
        },
    ),
    (
        "iron_ore_port_stockyard_receipt",
        "reclaimed>received",
        {
            "code": "IOPR-45",
            "stockyard_name": "Port Hedland stockyard",
            "wagon_count": 612,
            "stored_weight_grams": 48960000000,
            "storage_cents": 274000,
            "received_on": "2028-10-11",
        },
    ),
    (
        "iron_ore_moisture_declaration",
        "verified>declared",
        {
            "code": "IOMD-54",
            "moisture_basis": "transportable_limit",
            "moisture_bp": 820,
            "hold_count": 7,
            "declaration_cents": 41000,
            "declared_on": "2028-10-07",
        },
    ),
    (
        "iron_ore_ship_loader_run",
        "completed>loading",
        {
            "code": "IOSR-63",
            "loader_name": "Berth two shiploader",
            "hold_count": 7,
            "loaded_grams": 48960000000,
            "loading_cents": 698000,
            "run_on": "2028-10-13",
        },
    ),
    (
        "iron_ore_blending_order",
        "despatched>blending",
        {
            "code": "IOBO-72",
            "target_iron_bp": 6150,
            "wagon_count": 306,
            "blended_grams": 24480000000,
            "blending_cents": 193000,
            "ordered_on": "2028-10-06",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_iron_ore_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_iron_ore_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "iron_ore_shipment",
        {
            "reference": "IOR-211-R1",
            "ore_kind": "hematite",
            "grade_class": "direct_shipping",
            "freight_cents": 1840000,
        },
        {
            "reference": "IOR-211-R2",
            "ore_kind": "magnetite",
            "grade_class": "direct_shipping",
            "freight_cents": 1275000,
        },
    )
    child = seed(
        "iron_ore_stockpile_lot",
        iron_ore_shipment=pid,
        code="IOSL-18-R1",
        stockpile_name="North ridge stockpile",
        wagon_count=204,
        handling_cents=386000,
    )
    engine.transition(ACTOR, "iron_ore_stockpile_lot", child["id"], "sampled")
    engine.transition(ACTOR, "iron_ore_stockpile_lot", child["id"], "reclaimed")
    engine.transition(ACTOR, "iron_ore_stockpile_lot", child["id"], "loaded")
    seed(
        "iron_ore_assay_certificate",
        iron_ore_shipment=pid,
        code="IOAC-27-R1",
        assay_cents=92000,
    )
    assert iron_ore_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {
            "contracted": 1,
            "cancelled": 1,
        },
        "lots_by_stockpile_name": {
            "North ridge stockpile": 1,
        },
        "assays_by_state": {
            "sampled": 1,
        },
    }
    assert iron_ore_logistics_by_ore_kind(engine, ACTOR) == {
        "by_ore_kind": {
            "hematite": 1840000,
        },
        "freight_total_cents": 3115000,
        "freight_known": 2,
    }
    assert iron_ore_logistics_lot_costs(engine, ACTOR) == {
        "lot_totals": {
            "handling_cents": 386000,
            "wagon_count": 204,
        },
        "assay_cents_by_state": {
            "sampled": 92000,
        },
    }
