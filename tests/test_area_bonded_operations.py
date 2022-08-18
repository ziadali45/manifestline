"""Outcome tests for the bonded_operations catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_bonded_operations import REGISTRY


def test_bonded_warehouse_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bonded_warehouse",
        {
            "code": "BW-HAM1",
            "name": "Harbour Bond Store 1",
            "location": "DEHAM freeport",
            "capacity_pallets": 4200,
            "licence_ref": "LIC-2027-88",
            "customs_approved": True,
            "opened_on": "2027-01-15",
        },
        invalid="active",
        valid="licensed",
        duplicate=True,
    )


def test_bonded_stock_lot_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bonded_stock_lot",
        {
            "reference": "BSL-100",
            "commodity": "whisky casks",
            "quantity": 480,
            "weight_grams": 96000000,
            "duty_suspended_cents": 340000,
            "received_on": "2027-02-01",
        },
        invalid="released",
        valid="in_bond",
        duplicate=True,
    )


def test_bonded_release_order_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bonded_release_order",
        {
            "reference": "BRO-31",
            "release_quantity": 120,
            "duty_paid_cents": 85000,
            "release_on": "2027-02-10",
        },
        invalid="released",
        valid="approved",
        duplicate=True,
    )


def test_bond_guarantee_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bond_guarantee_record",
        {
            "reference": "BGR-9",
            "guarantor": "Harbour Bank",
            "guarantee_cents": 2000000,
            "expiry_on": "2028-01-31",
        },
        invalid="called",
        valid="active",
        duplicate=True,
    )


def test_bonded_stock_count_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bonded_stock_count",
        {
            "code": "BSC-Q1",
            "counted_on": "2027-03-31",
            "counter": "J. Lindqvist",
            "counted_pallets": 4188,
            "variance_pallets": 12,
            "fee_cents": 31000,
        },
        invalid="reconciled",
        valid="counting",
        duplicate=True,
    )


def test_duty_suspension_entry_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "duty_suspension_entry",
        {
            "reference": "DSE-44",
            "entry_type": "warehousing",
            "suspended_cents": 340000,
            "declared_on": "2027-02-01",
        },
        invalid="acquitted",
        valid="accepted",
        duplicate=True,
    )


def test_bonded_transfer_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bonded_transfer",
        {
            "reference": "BT-12",
            "quantity": 200,
            "transfer_cents": 47500,
            "moved_on": "2027-02-15",
        },
        invalid="in_transit",
        valid="approved",
        duplicate=True,
    )


def test_bonded_compliance_audit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bonded_compliance_audit",
        {
            "code": "BCA-2027",
            "auditor": "customs audit team 4",
            "finding_count": 2,
            "penalty_cents": 12500,
            "audited_on": "2027-04-02",
        },
        invalid="findings_raised",
        valid="in_progress",
        duplicate=True,
    )


def test_bonded_operations_reports_exact(engine: Engine) -> None:
    warehouse = make(
        engine,
        "bonded_warehouse",
        code="BW-R1",
        name="Harbour Bond Store 1",
        location="DEHAM freeport",
        capacity_pallets=4200,
    )
    engine.transition(ACTOR, "bonded_warehouse", warehouse["id"], "licensed")
    engine.transition(ACTOR, "bonded_warehouse", warehouse["id"], "active")
    lot = make(
        engine,
        "bonded_stock_lot",
        bonded_warehouse=warehouse["id"],
        reference="BSL-R1",
        commodity="whisky casks",
        quantity=480,
        duty_suspended_cents=340000,
    )
    engine.transition(ACTOR, "bonded_stock_lot", lot["id"], "in_bond")
    released_lot = make(
        engine,
        "bonded_stock_lot",
        bonded_warehouse=warehouse["id"],
        reference="BSL-R2",
        commodity="tobacco leaf",
        quantity=90,
        duty_suspended_cents=90000,
    )
    engine.transition(ACTOR, "bonded_stock_lot", released_lot["id"], "in_bond")
    engine.transition(ACTOR, "bonded_stock_lot", released_lot["id"], "released")
    order = make(
        engine,
        "bonded_release_order",
        bonded_stock_lot=lot["id"],
        reference="BRO-R1",
        release_quantity=120,
        duty_paid_cents=85000,
    )
    engine.transition(ACTOR, "bonded_release_order", order["id"], "approved")
    engine.transition(ACTOR, "bonded_release_order", order["id"], "released")
    guarantee = make(
        engine,
        "bond_guarantee_record",
        bonded_warehouse=warehouse["id"],
        reference="BGR-R1",
        guarantor="Harbour Bank",
        guarantee_cents=2000000,
    )
    engine.transition(ACTOR, "bond_guarantee_record", guarantee["id"], "active")
    audit = make(
        engine,
        "bonded_compliance_audit",
        bonded_warehouse=warehouse["id"],
        code="BCA-R1",
        auditor="customs audit team 4",
        finding_count=2,
        penalty_cents=12500,
    )
    engine.transition(ACTOR, "bonded_compliance_audit", audit["id"], "in_progress")
    engine.transition(ACTOR, "bonded_compliance_audit", audit["id"], "findings_raised")
    engine.transition(ACTOR, "bonded_compliance_audit", audit["id"], "closed")
    assert REGISTRY["bonded-pipeline"](engine, ACTOR) == {
        "warehouses_by_state": {"active": 1},
        "lots_by_state": {"in_bond": 1, "released": 1},
        "release_orders_by_state": {"released": 1},
    }
    assert REGISTRY["bonded-duty-by-commodity"](engine, ACTOR) == {
        "duty_suspended_cents_by_commodity": {"whisky casks": 340000},
        "guarantee_cents_by_guarantor": {"Harbour Bank": 2000000},
        "duty_suspended_total": 430000,
        "duty_suspended_total_known": 2,
    }
    assert REGISTRY["bonded-release-totals"](engine, ACTOR) == {
        "release_totals": {"duty_paid_cents": 85000, "release_quantity": 120},
        "audit_totals": {"penalty_cents": 12500, "finding_count": 2},
    }
