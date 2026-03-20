"""Outcome tests for the copper_concentrate_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_copper_concentrate_logistics import (
    copper_concentrate_logistics_by_concentrate_kind,
    copper_concentrate_logistics_pipeline,
    copper_concentrate_logistics_stockpile_lot_costs,
)

BEHAVIOUR_CASES = guide_behaviour_cases("copper_concentrate_logistics")


@area_cases(BEHAVIOUR_CASES)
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
