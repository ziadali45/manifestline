"""Outcome tests for the soda_ash_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_soda_ash_logistics import (
    soda_ash_logistics_by_soda_kind,
    soda_ash_logistics_pipeline,
    soda_ash_logistics_silo_lot_costs,
)

BEHAVIOUR_CASES = guide_behaviour_cases("soda_ash_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_soda_ash_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_soda_ash_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "soda_ash_consignment",
        {
            "reference": "SDA-274-R1",
            "soda_kind": "dense",
            "pack_kind": "big_bag",
            "freight_cents": 2760000,
        },
        {
            "reference": "SDA-274-R2",
            "soda_kind": "light",
            "pack_kind": "big_bag",
            "freight_cents": 1985000,
        },
    )
    child = seed(
        "soda_ash_silo_lot",
        soda_ash_consignment=pid,
        code="SASL-21-R1",
        plant_name="Lakeside soda works",
        bag_count=9200,
        lot_cents=384000,
    )
    engine.transition(ACTOR, "soda_ash_silo_lot", child["id"], "screened")
    engine.transition(ACTOR, "soda_ash_silo_lot", child["id"], "siloed")
    engine.transition(ACTOR, "soda_ash_silo_lot", child["id"], "loaded")
    seed(
        "soda_ash_assay_certificate",
        soda_ash_consignment=pid,
        code="SAA-32-R1",
        assay_cents=59200,
    )
    assert soda_ash_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "silo_lot_by_plant_name": {"Lakeside soda works": 1},
        "assays_by_state": {"sampled": 1},
    }
    assert soda_ash_logistics_by_soda_kind(engine, ACTOR) == {
        "freight_cents_by_soda_kind": {"dense": 2760000},
        "freight_total_cents": 4745000,
        "freight_known": 2,
    }
    assert soda_ash_logistics_silo_lot_costs(engine, ACTOR) == {
        "loaded_silo_lot_totals": {
            "lot_cents": 384000,
            "bag_count": 9200,
        },
        "assay_cents_by_state": {"sampled": 59200},
    }
