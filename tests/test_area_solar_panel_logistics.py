"""Outcome tests for the solar_panel_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_solar_panel_logistics import (
    solar_panel_logistics_by_module_kind,
    solar_panel_logistics_inverter_crate_costs,
    solar_panel_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("solar_panel_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_solar_panel_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_solar_panel_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "solar_panel_consignment",
        {
            "reference": "SOL-529-R1",
            "module_kind": "bifacial",
            "freight_cents": 2280000,
        },
        {
            "reference": "SOL-529-R2",
            "module_kind": "monocrystalline",
            "freight_cents": 1760000,
        },
    )
    child = seed(
        "solar_inverter_crate",
        solar_panel_consignment=pid,
        code="SIC-43-R1",
        inverter_kind="string",
        unit_count=14,
        crating_cents=117000,
    )
    engine.transition(ACTOR, "solar_inverter_crate", child["id"], "crated")
    engine.transition(ACTOR, "solar_inverter_crate", child["id"], "despatched")
    engine.transition(ACTOR, "solar_inverter_crate", child["id"], "delivered")
    seed(
        "solar_panel_flash_test",
        solar_panel_consignment=pid,
        code="SPFT-25-R1",
        test_cents=73000,
    )
    assert solar_panel_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "solar_inverter_crate_by_inverter_kind": {"string": 1},
        "solar_panel_flash_test_by_state": {"queued": 1},
    }
    assert solar_panel_logistics_by_module_kind(engine, ACTOR) == {
        "freight_cents_by_module_kind": {"bifacial": 2280000},
        "freight_total_cents": 4040000,
        "freight_known": 2,
    }
    assert solar_panel_logistics_inverter_crate_costs(engine, ACTOR) == {
        "delivered_solar_inverter_crate_totals": {
            "crating_cents": 117000,
            "unit_count": 14,
        },
        "test_cents_by_state": {"queued": 73000},
    }
