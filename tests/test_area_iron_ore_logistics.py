"""Outcome tests for the iron_ore_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_iron_ore_logistics import (
    iron_ore_logistics_by_ore_kind,
    iron_ore_logistics_lot_costs,
    iron_ore_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("iron_ore_logistics")


@area_cases(BEHAVIOUR_CASES)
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
