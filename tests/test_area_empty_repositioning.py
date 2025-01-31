"""Outcome tests for the empty_repositioning catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_empty_repositioning import (
    empty_repositioning_cost_by_origin,
    empty_repositioning_moves,
    empty_repositioning_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "empty_repositioning_plan",
        "completed>approved",
        {
            "reference": "ERP-901",
            "origin_depot": "Alexandria empty park",
            "destination_depot": "Sokhna depot",
            "container_count": 240,
            "reposition_cents": 86400000,
            "start_on": "2027-07-01",
        },
    ),
    (
        "empty_container_move",
        "arrived>dispatched",
        {
            "code": "ECM-118",
            "equipment_kind": "dry",
            "move_on": "2027-07-02",
            "haulage_cents": 360000,
            "transit_days": 2,
        },
    ),
    (
        "depot_surplus_snapshot",
        "archived>reviewed",
        {
            "code": "DSS-26",
            "depot_name": "Alexandria empty park",
            "surplus_count": 1180,
            "recorded_on": "2027-06-28",
            "storage_cents": 5900000,
        },
    ),
    (
        "repositioning_vessel_slot",
        "sailed>confirmed",
        {
            "reference": "RVS-41",
            "vessel_name": "MV Levant Express",
            "slot_count": 180,
            "sailing_on": "2027-07-05",
            "slot_cents": 27000000,
        },
    ),
    (
        "empty_lease_return",
        "accepted>inspected",
        {"code": "ELR-63", "damage_count": 3, "return_on": "2027-07-03", "repair_cents": 145000},
    ),
    (
        "container_deficit_forecast",
        "expired>published",
        {
            "reference": "CDF-2027-W28",
            "forecast_week": "2027-W28",
            "deficit_count": 310,
            "forecast_on": "2027-06-29",
            "shortage_cents": 12400000,
        },
    ),
    (
        "repositioning_rail_block",
        "arrived>loading",
        {
            "code": "RRB-15",
            "train_reference": "ENR freight 4471",
            "wagon_count": 32,
            "depart_on": "2027-07-04",
            "rail_cents": 19200000,
        },
    ),
    (
        "depot_gate_appointment",
        "completed>checked_in",
        {
            "reference": "DGA-204",
            "truck_plate": "ALX-4821",
            "appointment_on": "2027-07-02",
            "gate_minutes": 22,
            "gate_cents": 7500,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_empty_repositioning_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_empty_repositioning_reports_exact(engine: Engine, seed) -> None:
    plan = seed(
        "empty_repositioning_plan",
        reference="ERP-R1",
        origin_depot="Alexandria empty park",
        destination_depot="Sokhna depot",
        container_count=240,
        reposition_cents=86400000,
    )
    cancelled = seed(
        "empty_repositioning_plan",
        reference="ERP-R2",
        origin_depot="Damietta empty park",
        destination_depot="Port Said depot",
        container_count=90,
        reposition_cents=31500000,
    )
    engine.transition(ACTOR, "empty_repositioning_plan", cancelled["id"], "cancelled")
    move = seed(
        "empty_container_move",
        empty_repositioning_plan=plan["id"],
        code="ECM-R1",
        equipment_kind="dry",
        haulage_cents=360000,
        transit_days=2,
    )
    engine.transition(ACTOR, "empty_container_move", move["id"], "dispatched")
    engine.transition(ACTOR, "empty_container_move", move["id"], "in_transit")
    engine.transition(ACTOR, "empty_container_move", move["id"], "arrived")
    snapshot = seed(
        "depot_surplus_snapshot",
        empty_repositioning_plan=plan["id"],
        code="DSS-R1",
        depot_name="Alexandria empty park",
        surplus_count=1180,
        storage_cents=5900000,
    )
    engine.transition(ACTOR, "depot_surplus_snapshot", snapshot["id"], "reviewed")
    assert empty_repositioning_pipeline(engine, ACTOR) == {
        "plans_by_state": {"drafted": 1, "cancelled": 1},
        "moves_by_state": {"arrived": 1},
        "forecasts_by_state": {},
    }
    assert empty_repositioning_cost_by_origin(engine, ACTOR) == {
        "reposition_cents_by_origin": {"Alexandria empty park": 86400000},
        "reposition_total_cents": 117900000,
        "reposition_known": 2,
    }
    assert empty_repositioning_moves(engine, ACTOR) == {
        "arrived_move_totals": {"haulage_cents": 360000, "transit_days": 2},
        "surplus_storage_cents_by_state": {"reviewed": 5900000},
    }
