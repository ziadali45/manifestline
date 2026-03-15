"""Outcome tests for the pistachio_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_pistachio_logistics import (
    pistachio_logistics_by_variety_kind,
    pistachio_logistics_harvest_lot_costs,
    pistachio_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("pistachio_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_pistachio_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_pistachio_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "pistachio_consignment",
        {
            "reference": "PST-318-R1",
            "variety_kind": "kerman",
            "format_kind": "roasted_salted",
            "freight_cents": 1730000,
        },
        {
            "reference": "PST-318-R2",
            "variety_kind": "akbari",
            "format_kind": "kernel",
            "freight_cents": 1215000,
        },
    )
    child = seed(
        "pistachio_harvest_lot",
        pistachio_consignment=pid,
        code="PHL-18-R1",
        orchard_name="Kerman pistachio orchard",
        bin_count=180,
        harvest_grams=144000000,
        lot_cents=428000,
    )
    engine.transition(ACTOR, "pistachio_harvest_lot", child["id"], "hulled")
    engine.transition(ACTOR, "pistachio_harvest_lot", child["id"], "dried")
    engine.transition(ACTOR, "pistachio_harvest_lot", child["id"], "sorted")
    seed(
        "pistachio_aflatoxin_assay",
        pistachio_consignment=pid,
        code="PAA-27-R1",
        assay_cents=92000,
    )
    assert pistachio_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "pistachio_harvest_lot_by_orchard_name": {"Kerman pistachio orchard": 1},
        "pistachio_aflatoxin_assay_by_state": {"sampled": 1},
    }
    assert pistachio_logistics_by_variety_kind(engine, ACTOR) == {
        "freight_cents_by_variety_kind": {"kerman": 1730000},
        "freight_total_cents": 2945000,
        "freight_known": 2,
    }
    assert pistachio_logistics_harvest_lot_costs(engine, ACTOR) == {
        "sorted_pistachio_harvest_lot_totals": {
            "lot_cents": 428000,
            "bin_count": 180,
        },
        "assay_cents_by_state": {"sampled": 92000},
    }
