"""Outcome tests for the salt_bulk_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_salt_bulk_logistics import (
    salt_bulk_logistics_by_salt_kind,
    salt_bulk_logistics_pipeline,
    salt_bulk_logistics_stockpile_lot_costs,
)

BEHAVIOUR_CASES = guide_behaviour_cases("salt_bulk_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_salt_bulk_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_salt_bulk_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "salt_bulk_consignment",
        {
            "reference": "SLT-619-R1",
            "salt_kind": "solar_salt",
            "grade_kind": "chlor_alkali",
            "freight_cents": 1935000,
        },
        {
            "reference": "SLT-619-R2",
            "salt_kind": "rock_salt",
            "grade_kind": "chlor_alkali",
            "freight_cents": 1470000,
        },
    )
    child = seed(
        "salt_stockpile_lot",
        salt_bulk_consignment=pid,
        code="SSPL-18-R1",
        salt_pan_name="Kestrel salt pans",
        pile_count=7,
        lot_cents=428000,
    )
    engine.transition(ACTOR, "salt_stockpile_lot", child["id"], "washed")
    engine.transition(ACTOR, "salt_stockpile_lot", child["id"], "stockpiled")
    engine.transition(ACTOR, "salt_stockpile_lot", child["id"], "loaded")
    seed(
        "salt_purity_assay",
        salt_bulk_consignment=pid,
        code="SPA-29-R1",
        assay_cents=47600,
    )
    assert salt_bulk_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "stockpile_lot_by_salt_pan_name": {"Kestrel salt pans": 1},
        "purity_assays_by_state": {"sampled": 1},
    }
    assert salt_bulk_logistics_by_salt_kind(engine, ACTOR) == {
        "freight_cents_by_salt_kind": {"solar_salt": 1935000},
        "freight_total_cents": 3405000,
        "freight_known": 2,
    }
    assert salt_bulk_logistics_stockpile_lot_costs(engine, ACTOR) == {
        "loaded_stockpile_lot_totals": {
            "lot_cents": 428000,
            "pile_count": 7,
        },
        "assay_cents_by_state": {"sampled": 47600},
    }
