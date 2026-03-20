"""Outcome tests for the barley_malt_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_barley_malt_logistics import (
    barley_malt_logistics_by_malt_kind,
    barley_malt_logistics_lot_costs,
    barley_malt_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("barley_malt_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_barley_malt_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_barley_malt_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "barley_malt_shipment",
        {
            "reference": "BML-758-R1",
            "malt_kind": "pale_ale",
            "barley_class": "two_row",
            "freight_cents": 936500,
        },
        {
            "reference": "BML-758-R2",
            "malt_kind": "pilsner",
            "barley_class": "two_row",
            "freight_cents": 671250,
        },
    )
    child = seed(
        "barley_malting_lot",
        barley_malt_shipment=pid,
        code="BMML-22-R1",
        malthouse_name="East Anglia malthouse",
        bag_count=4200,
        malting_cents=415000,
    )
    engine.transition(ACTOR, "barley_malting_lot", child["id"], "germinated")
    engine.transition(ACTOR, "barley_malting_lot", child["id"], "kilned")
    engine.transition(ACTOR, "barley_malting_lot", child["id"], "bagged")
    seed(
        "barley_malt_analysis_certificate",
        barley_malt_shipment=pid,
        code="BMAC-31-R1",
        analysis_cents=69000,
    )
    assert barley_malt_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {
            "contracted": 1,
            "cancelled": 1,
        },
        "lots_by_malthouse_name": {
            "East Anglia malthouse": 1,
        },
        "assays_by_state": {
            "sampled": 1,
        },
    }
    assert barley_malt_logistics_by_malt_kind(engine, ACTOR) == {
        "by_malt_kind": {
            "pale_ale": 936500,
        },
        "freight_total_cents": 1607750,
        "freight_known": 2,
    }
    assert barley_malt_logistics_lot_costs(engine, ACTOR) == {
        "lot_totals": {
            "malting_cents": 415000,
            "bag_count": 4200,
        },
        "assay_cents_by_state": {
            "sampled": 69000,
        },
    }
