"""Outcome tests for the equipment_control catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline import reports_equipment_control
from manifestline.engine import Engine
from manifestline.errors import DomainError


def _refused(engine: Engine, entity: str, record_id: str, target: str) -> None:
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, entity, record_id, target)
    assert caught.value.code == "invalid_transition"


def test_depot_pool_fills_then_reopens(engine: Engine) -> None:
    pool = make(
        engine,
        "depot_equipment_pool",
        code="ALY-40HC",
        name="Alexandria 40HC pool",
        location_code="EGALY",
        equipment_type="40hc",
        capacity_units=120,
        available_units=34,
        daily_storage_cents=1_800,
    )
    assert pool["available_units"] < pool["capacity_units"]
    _refused(engine, "depot_equipment_pool", pool["id"], "active")
    engine.transition(ACTOR, "depot_equipment_pool", pool["id"], "full")
    reopened = engine.transition(ACTOR, "depot_equipment_pool", pool["id"], "active")
    assert reopened["state"] == "active"
    with pytest.raises(DomainError) as caught:
        make(engine, "depot_equipment_pool", code="ALY-40HC")
    assert caught.value.code == "unique_violation"


def test_equipment_move_completes_gate_out(engine: Engine) -> None:
    move = make(
        engine,
        "equipment_move",
        reference="MOV-1",
        container_number="TCLU7654321",
        move_kind="gate_out",
        from_location="EGALY",
        to_location="SHIPPER-YARD",
        cost_cents=12_500,
    )
    _refused(engine, "equipment_move", move["id"], "completed")
    engine.transition(ACTOR, "equipment_move", move["id"], "dispatched")
    done = engine.transition(ACTOR, "equipment_move", move["id"], "completed")
    assert done["cost_cents"] == 12_500
    with pytest.raises(DomainError):
        make(engine, "equipment_move", reference="MOV-1")


def test_empty_reposition_arrives_at_deficit_port(engine: Engine) -> None:
    plan = make(
        engine,
        "empty_reposition",
        reference="REP-1",
        equipment_type="40gp",
        quantity=25,
        origin_code="DEHAM",
        destination_code="EGALY",
        estimated_cost_cents=625_000,
    )
    assert plan["estimated_cost_cents"] // plan["quantity"] == 25_000
    _refused(engine, "empty_reposition", plan["id"], "arrived")
    engine.transition(ACTOR, "empty_reposition", plan["id"], "approved")
    engine.transition(ACTOR, "empty_reposition", plan["id"], "in_transit")
    arrived = engine.transition(ACTOR, "empty_reposition", plan["id"], "arrived")
    assert arrived["destination_code"] == "EGALY"
    with pytest.raises(DomainError):
        make(engine, "empty_reposition", reference="REP-1")


def test_equipment_hold_expires_under_review(engine: Engine) -> None:
    hold = make(
        engine,
        "equipment_hold",
        reference="HLD-1",
        container_number="MSKU1234567",
        hold_kind="customs",
        placed_on="2027-02-01",
        release_due_on="2027-02-10",
        storage_cents=9_000,
    )
    _refused(engine, "equipment_hold", hold["id"], "expired")
    engine.transition(ACTOR, "equipment_hold", hold["id"], "under_review")
    expired = engine.transition(ACTOR, "equipment_hold", hold["id"], "expired")
    assert expired["hold_kind"] == "customs"
    with pytest.raises(DomainError):
        make(engine, "equipment_hold", reference="HLD-1")


def test_interchange_out_rejected_when_damaged(engine: Engine) -> None:
    interchange = make(
        engine,
        "interchange_out",
        reference="INT-1",
        container_number="OOLU1112223",
        released_to="Haulier Co",
        condition="damaged",
        damage_cents=44_000,
    )
    _refused(engine, "interchange_out", interchange["id"], "released")
    engine.transition(ACTOR, "interchange_out", interchange["id"], "inspected")
    rejected = engine.transition(ACTOR, "interchange_out", interchange["id"], "rejected")
    assert rejected["damage_cents"] == 44_000
    with pytest.raises(DomainError):
        make(engine, "interchange_out", reference="INT-1")


def test_equipment_count_dispute_reconciles(engine: Engine) -> None:
    count = make(
        engine,
        "equipment_count",
        reference="CNT-1",
        count_on="2027-02-15",
        expected_units=120,
        counted_units=117,
        variance_units=3,
        counter_name="Depot Team A",
    )
    assert count["expected_units"] - count["counted_units"] == count["variance_units"]
    _refused(engine, "equipment_count", count["id"], "reconciled")
    engine.transition(ACTOR, "equipment_count", count["id"], "counted")
    engine.transition(ACTOR, "equipment_count", count["id"], "disputed")
    reconciled = engine.transition(ACTOR, "equipment_count", count["id"], "reconciled")
    assert reconciled["state"] == "reconciled"
    with pytest.raises(DomainError):
        make(engine, "equipment_count", reference="CNT-1")


def test_maintenance_order_actual_cost_recorded(engine: Engine) -> None:
    order = make(
        engine,
        "maintenance_order",
        reference="MNT-1",
        container_number="TCLU7654321",
        work_kind="reefer_service",
        estimated_cents=80_000,
        actual_cents=76_500,
        workshop_code="WS-ALY-2",
    )
    _refused(engine, "maintenance_order", order["id"], "completed")
    engine.transition(ACTOR, "maintenance_order", order["id"], "approved")
    engine.transition(ACTOR, "maintenance_order", order["id"], "in_workshop")
    completed = engine.transition(ACTOR, "maintenance_order", order["id"], "completed")
    assert completed["actual_cents"] < completed["estimated_cents"]
    with pytest.raises(DomainError):
        make(engine, "maintenance_order", reference="MNT-1")


def test_equipment_release_expires_uncollected(engine: Engine) -> None:
    release = make(
        engine,
        "equipment_release",
        reference="REL-1",
        equipment_type="20gp",
        quantity=2,
        pickup_code="PK-8841",
        valid_until="2027-02-20",
        deposit_cents=100_000,
    )
    _refused(engine, "equipment_release", release["id"], "collected")
    engine.transition(ACTOR, "equipment_release", release["id"], "authorised")
    expired = engine.transition(ACTOR, "equipment_release", release["id"], "expired")
    assert expired["quantity"] == 2
    with pytest.raises(DomainError):
        make(engine, "equipment_release", reference="REL-1")


def test_equipment_pool_position_report(engine: Engine) -> None:
    make(
        engine,
        "depot_equipment_pool",
        equipment_type="40hc",
        capacity_units=120,
        available_units=34,
    )
    full = make(
        engine,
        "depot_equipment_pool",
        equipment_type="40hc",
        capacity_units=80,
        available_units=0,
    )
    closed = make(
        engine,
        "depot_equipment_pool",
        equipment_type="reefer",
        capacity_units=10,
        available_units=10,
    )
    engine.transition(ACTOR, "depot_equipment_pool", full["id"], "full")
    engine.transition(ACTOR, "depot_equipment_pool", closed["id"], "closed")
    result = reports_equipment_control.equipment_pool_position(engine, ACTOR)
    assert result["pools_by_state"] == {"active": 1, "full": 1, "closed": 1}
    assert result["capacity_by_type"] == {"40hc": 200}
    assert result["capacity_units"] == 200
    assert result["available_units"] == 34


def test_equipment_moves_report_excludes_cancelled_cost(engine: Engine) -> None:
    make(engine, "equipment_move", move_kind="gate_out", cost_cents=12_500)
    make(engine, "equipment_move", move_kind="gate_in", cost_cents=9_000)
    cancelled = make(engine, "equipment_move", move_kind="gate_out", cost_cents=99_000)
    engine.transition(ACTOR, "equipment_move", cancelled["id"], "cancelled")
    make(engine, "equipment_hold", hold_kind="damage")
    result = reports_equipment_control.equipment_moves(engine, ACTOR)
    assert result["moves_by_kind"] == {"gate_out": 2, "gate_in": 1}
    assert result["cost_by_kind_cents"] == {"gate_out": 12_500, "gate_in": 9_000}
    assert result["cost_total"] == "215.00"
    assert result["holds_by_kind"] == {"damage": 1}


def test_equipment_maintenance_report_completed_only(engine: Engine) -> None:
    done = make(
        engine,
        "maintenance_order",
        work_kind="structural",
        estimated_cents=80_000,
        actual_cents=76_500,
    )
    make(
        engine,
        "maintenance_order",
        work_kind="cleaning",
        estimated_cents=5_000,
        actual_cents=5_000,
    )
    for target in ("approved", "in_workshop", "completed"):
        engine.transition(ACTOR, "maintenance_order", done["id"], target)
    make(engine, "interchange_out", condition="damaged", damage_cents=44_000)
    make(engine, "interchange_out", condition="sound")
    result = reports_equipment_control.equipment_maintenance(engine, ACTOR)
    assert result["orders_by_work_kind"] == {"structural": 1, "cleaning": 1}
    assert result["completed_estimated_cents"] == 80_000
    assert result["completed_actual_cents"] == 76_500
    assert result["interchange_damage_cents"] == 44_000
    assert result["interchange_damage_known"] == 1
