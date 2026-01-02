"""Outcome tests for the gypsum_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_gypsum_logistics import (
    gypsum_logistics_by_gypsum_kind,
    gypsum_logistics_pipeline,
    gypsum_logistics_quarry_lot_costs,
)

BEHAVIOUR_CASES = guide_behaviour_cases("gypsum_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_gypsum_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_gypsum_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "gypsum_consignment",
        {
            "reference": "GYP-358-R1",
            "gypsum_kind": "mined_gypsum",
            "end_use_kind": "plasterboard",
            "freight_cents": 1640000,
        },
        {
            "reference": "GYP-358-R2",
            "gypsum_kind": "fgd_gypsum",
            "end_use_kind": "plasterboard",
            "freight_cents": 1215000,
        },
    )
    child = seed(
        "gypsum_quarry_lot",
        gypsum_consignment=pid,
        code="GQL-16-R1",
        quarry_name="Whitecliff gypsum quarry",
        wagon_count=42,
        lot_cents=296000,
    )
    engine.transition(ACTOR, "gypsum_quarry_lot", child["id"], "crushed")
    engine.transition(ACTOR, "gypsum_quarry_lot", child["id"], "screened")
    engine.transition(ACTOR, "gypsum_quarry_lot", child["id"], "loaded")
    seed(
        "gypsum_purity_assay",
        gypsum_consignment=pid,
        code="GPA-27-R1",
        assay_cents=43800,
    )
    assert gypsum_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "quarry_lot_by_quarry_name": {"Whitecliff gypsum quarry": 1},
        "purity_assays_by_state": {"sampled": 1},
    }
    assert gypsum_logistics_by_gypsum_kind(engine, ACTOR) == {
        "freight_cents_by_gypsum_kind": {"mined_gypsum": 1640000},
        "freight_total_cents": 2855000,
        "freight_known": 2,
    }
    assert gypsum_logistics_quarry_lot_costs(engine, ACTOR) == {
        "loaded_quarry_lot_totals": {
            "lot_cents": 296000,
            "wagon_count": 42,
        },
        "assay_cents_by_state": {"sampled": 43800},
    }
