"""Outcome tests for the edible_oil_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_edible_oil_logistics import (
    edible_oil_logistics_by_oil_kind,
    edible_oil_logistics_heating_costs,
    edible_oil_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("edible_oil_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_edible_oil_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_edible_oil_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "edible_oil_shipment",
        {
            "reference": "EDO-214-R1",
            "oil_kind": "sunflower",
            "parcel_form": "bulk_tanker",
            "freight_cents": 3420000,
        },
        {
            "reference": "EDO-214-R2",
            "oil_kind": "palm",
            "parcel_form": "bulk_tanker",
            "freight_cents": 1980000,
        },
    )
    child = seed(
        "edible_oil_heating_order",
        edible_oil_shipment=pid,
        code="EHO-38-R1",
        heating_medium="steam_coil",
        heating_hours=36,
        heating_cents=176000,
    )
    engine.transition(ACTOR, "edible_oil_heating_order", child["id"], "heating")
    engine.transition(ACTOR, "edible_oil_heating_order", child["id"], "at_temperature")
    engine.transition(ACTOR, "edible_oil_heating_order", child["id"], "completed")
    seed(
        "edible_oil_quality_certificate",
        edible_oil_shipment=pid,
        code="EQC-29-R1",
        certificate_cents=64000,
    )
    assert edible_oil_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {"contracted": 1, "cancelled": 1},
        "edible_oil_heating_order_by_heating_medium": {"steam_coil": 1},
        "edible_oil_quality_certificate_by_state": {"sampled": 1},
    }
    assert edible_oil_logistics_by_oil_kind(engine, ACTOR) == {
        "freight_cents_by_oil_kind": {"sunflower": 3420000},
        "freight_total_cents": 5400000,
        "freight_known": 2,
    }
    assert edible_oil_logistics_heating_costs(engine, ACTOR) == {
        "completed_edible_oil_heating_order_totals": {
            "heating_cents": 176000,
            "heating_hours": 36,
        },
        "certificate_cents_by_state": {"sampled": 64000},
    }
