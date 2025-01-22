"""Outcome tests for the household_goods catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_household_goods import REGISTRY

BEHAVIOUR_CASES = (
    (
        "household_move",
        "delivered>surveyed",
        {
            "reference": "HH-100",
            "origin_city": "Cairo",
            "destination_city": "Munich",
            "service_level": "door_to_door",
            "carton_count": 84,
            "freight_cents": 1240000,
            "survey_on": "2027-04-02",
            "move_on": "2027-04-20",
        },
    ),
    (
        "household_survey",
        "quoted>completed",
        {
            "code": "HS-7",
            "surveyor": "M. Adel",
            "room_count": 6,
            "estimated_cartons": 84,
            "estimated_weight_grams": 2100000,
            "fee_cents": 45000,
            "surveyed_on": "2027-04-02",
        },
    ),
    (
        "household_inventory_item",
        "delivered>packed",
        {
            "code": "HI-31",
            "description": "oak dining table",
            "room": "living",
            "quantity": 1,
            "declared_value_cents": 180000,
        },
    ),
    (
        "household_packing_job",
        "packed>packing",
        {
            "code": "HP-4",
            "crew_lead": "S. Nasser",
            "crew_size": 5,
            "carton_count": 84,
            "material_cost_cents": 96000,
            "packed_on": "2027-04-18",
        },
    ),
    (
        "household_storage_booking",
        "released>stored",
        {
            "code": "HB-9",
            "warehouse": "Nasr City store",
            "storage_months": 3,
            "monthly_rate_cents": 45000,
            "stored_on": "2027-04-21",
            "release_on": "2027-07-21",
        },
    ),
    (
        "household_delivery_appointment",
        "completed>crew_assigned",
        {
            "code": "HD-12",
            "delivery_address": "14 Lindenstrasse, Munich",
            "crew_size": 4,
            "fee_cents": 210000,
            "appointment_on": "2027-05-06",
        },
    ),
    (
        "household_customs_declaration",
        "cleared>submitted",
        {
            "code": "HC-3",
            "origin_country": "EG",
            "destination_country": "DE",
            "used_goods_bp": 9200,
            "duty_cents": 0,
            "submitted_on": "2027-04-22",
        },
    ),
    (
        "household_insurance_valuation",
        "insured>valued",
        {
            "code": "HV-5",
            "total_value_cents": 8500000,
            "premium_bp": 250,
            "premium_cents": 212500,
            "valued_on": "2027-04-10",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_household_goods_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_household_goods_reports_exact(engine: Engine, seed) -> None:
    move = seed(
        "household_move",
        reference="HH-R1",
        origin_city="Cairo",
        destination_city="Munich",
        service_level="door_to_door",
        carton_count=84,
        freight_cents=1240000,
    )
    cancelled = seed(
        "household_move",
        reference="HH-R2",
        origin_city="Alexandria",
        destination_city="Hamburg",
        service_level="port_to_port",
        carton_count=30,
        freight_cents=500000,
    )
    engine.transition(ACTOR, "household_move", cancelled["id"], "cancelled")
    seed(
        "household_survey",
        household_move=move["id"],
        code="HS-R1",
        surveyor="M. Adel",
        room_count=6,
    )
    item = seed(
        "household_inventory_item",
        household_move=move["id"],
        code="HI-R1",
        description="oak dining table",
        room="living",
        quantity=3,
        declared_value_cents=850000,
    )
    for state in ("packed", "loaded", "delivered"):
        engine.transition(ACTOR, "household_inventory_item", item["id"], state)
    seed(
        "household_storage_booking",
        household_move=move["id"],
        code="HB-R1",
        warehouse="Nasr City store",
        storage_months=3,
        monthly_rate_cents=45000,
    )
    assert REGISTRY["household-goods-pipeline"](engine, ACTOR) == {
        "moves_by_state": {"booked": 1, "cancelled": 1},
        "surveys_by_state": {"scheduled": 1},
        "inventory_items_by_state": {"delivered": 1},
    }
    assert REGISTRY["household-freight-by-service"](engine, ACTOR) == {
        "freight_cents_by_service_level": {"door_to_door": 1240000},
        "freight": 1740000,
        "freight_known": 2,
    }
    assert REGISTRY["household-storage-and-value"](engine, ACTOR) == {
        "delivered_item_totals": {"declared_value_cents": 850000, "quantity": 3},
        "storage_rate_cents_by_state": {"reserved": 45000},
    }
