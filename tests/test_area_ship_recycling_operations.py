"""Outcome tests for the ship_recycling_operations catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_ship_recycling_operations import (
    ship_recycling_operations_by_vessel_kind,
    ship_recycling_operations_pipeline,
    ship_recycling_operations_steel_lot_costs,
)

BEHAVIOUR_CASES = (
    (
        "ship_recycling_project",
        "completed>beached",
        {
            "reference": "SRP-088",
            "vessel_kind": "bulk_carrier",
            "yard_name": "Green tide recycling yard",
            "lightweight_grams": 18400000000,
            "freight_cents": 1740000,
            "contracted_on": "2029-01-08",
        },
    ),
    (
        "ship_recycling_inventory",
        "approved>drafted",
        {
            "code": "SRI-17",
            "hazard_count": 214,
            "asbestos_grams": 3800000,
            "inventory_cents": 196000,
            "surveyed_on": "2029-01-15",
        },
    ),
    (
        "ship_recycling_steel_lot",
        "shipped>sorted",
        {
            "code": "SRSL-26",
            "steel_form": "rerollable",
            "lot_weight_grams": 2400000000,
            "lot_cents": 684000,
            "cut_on": "2029-03-12",
        },
    ),
    (
        "ship_recycling_equipment_resale",
        "scrapped>tested",
        {
            "code": "SRER-35",
            "equipment_kind": "generator",
            "unit_count": 3,
            "resale_cents": 472000,
            "removed_on": "2029-02-19",
        },
    ),
    (
        "ship_recycling_waste_disposal",
        "rejected>manifested",
        {
            "code": "SRWD-44",
            "waste_kind": "oily_sludge",
            "waste_grams": 124000000,
            "disposal_cents": 238000,
            "collected_on": "2029-02-26",
        },
    ),
    (
        "ship_recycling_gas_free_certificate",
        "issued>tested",
        {
            "code": "SRGF-53",
            "tank_count": 18,
            "oxygen_bp": 2090,
            "certificate_cents": 71000,
            "tested_on": "2029-01-22",
        },
    ),
    (
        "ship_recycling_delivery_voyage",
        "beached>sailed",
        {
            "code": "SRDV-62",
            "delivery_crew_count": 14,
            "voyage_days": 23,
            "delivery_cents": 524000,
            "sailed_on": "2029-01-29",
        },
    ),
    (
        "ship_recycling_completion_statement",
        "rejected>reviewed",
        {
            "code": "SRCS-71",
            "recovery_bp": 9640,
            "statement_cents": 39000,
            "issued_on": "2029-06-18",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_ship_recycling_operations_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_ship_recycling_operations_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "ship_recycling_project",
        {
            "reference": "SRP-088-R1",
            "vessel_kind": "bulk_carrier",
            "freight_cents": 1740000,
        },
        {
            "reference": "SRP-088-R2",
            "vessel_kind": "tanker",
            "freight_cents": 2210000,
        },
    )
    child = seed(
        "ship_recycling_steel_lot",
        ship_recycling_project=pid,
        code="SRSL-26-R1",
        steel_form="rerollable",
        lot_weight_grams=2400000000,
        lot_cents=684000,
    )
    engine.transition(ACTOR, "ship_recycling_steel_lot", child["id"], "sorted")
    engine.transition(ACTOR, "ship_recycling_steel_lot", child["id"], "weighed")
    engine.transition(ACTOR, "ship_recycling_steel_lot", child["id"], "shipped")
    seed(
        "ship_recycling_inventory",
        ship_recycling_project=pid,
        code="SRI-17-R1",
        inventory_cents=196000,
    )
    assert ship_recycling_operations_pipeline(engine, ACTOR) == {
        "projects_by_state": {"contracted": 1, "cancelled": 1},
        "ship_recycling_steel_lot_by_steel_form": {"rerollable": 1},
        "ship_recycling_inventory_by_state": {"surveyed": 1},
    }
    assert ship_recycling_operations_by_vessel_kind(engine, ACTOR) == {
        "freight_cents_by_vessel_kind": {"bulk_carrier": 1740000},
        "freight_total_cents": 3950000,
        "freight_known": 2,
    }
    assert ship_recycling_operations_steel_lot_costs(engine, ACTOR) == {
        "shipped_ship_recycling_steel_lot_totals": {
            "lot_cents": 684000,
            "lot_weight_grams": 2400000000,
        },
        "inventory_cents_by_state": {"surveyed": 196000},
    }
