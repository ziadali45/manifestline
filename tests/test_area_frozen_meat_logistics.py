"""Outcome tests for the frozen_meat_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_frozen_meat_logistics import (
    frozen_meat_logistics_by_meat_kind,
    frozen_meat_logistics_lot_costs,
    frozen_meat_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("frozen_meat_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_frozen_meat_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_frozen_meat_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "frozen_meat_consignment",
        {
            "reference": "FRM-482-R1",
            "meat_kind": "beef",
            "cut_form": "boxed_cuts",
            "freight_cents": 2960000,
        },
        {
            "reference": "FRM-482-R2",
            "meat_kind": "pork",
            "cut_form": "boxed_cuts",
            "freight_cents": 1740000,
        },
    )
    child = seed(
        "frozen_meat_carton_lot",
        frozen_meat_consignment=pid,
        code="FCL-21-R1",
        lot_form="vacuum_pack",
        carton_count=460,
        lot_cents=388000,
    )
    engine.transition(ACTOR, "frozen_meat_carton_lot", child["id"], "frozen")
    engine.transition(ACTOR, "frozen_meat_carton_lot", child["id"], "palletised")
    engine.transition(ACTOR, "frozen_meat_carton_lot", child["id"], "shipped")
    seed(
        "frozen_meat_veterinary_certificate",
        frozen_meat_consignment=pid,
        code="FVC-34-R1",
        certificate_cents=91000,
    )
    assert frozen_meat_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "frozen_meat_carton_lot_by_lot_form": {"vacuum_pack": 1},
        "frozen_meat_veterinary_certificate_by_state": {"applied": 1},
    }
    assert frozen_meat_logistics_by_meat_kind(engine, ACTOR) == {
        "freight_cents_by_meat_kind": {"beef": 2960000},
        "freight_total_cents": 4700000,
        "freight_known": 2,
    }
    assert frozen_meat_logistics_lot_costs(engine, ACTOR) == {
        "shipped_frozen_meat_carton_lot_totals": {
            "lot_cents": 388000,
            "carton_count": 460,
        },
        "certificate_cents_by_state": {"applied": 91000},
    }
