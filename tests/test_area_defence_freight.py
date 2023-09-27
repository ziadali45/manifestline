"""Outcome tests for the defence_freight catalogue area."""

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_defence_freight import (
    defence_freight_by_category,
    defence_freight_escort_costs,
    defence_freight_pipeline,
)


def test_defence_consignment_behaviour(behaviour) -> None:
    behaviour(
        "defence_consignment",
        "delivered>cleared",
        reference="DFC-600",
        cargo_category="vehicles",
        classification="restricted",
        unit_count=18,
        freight_cents=1240000,
        move_on="2027-09-06",
    )


def test_defence_movement_order_behaviour(behaviour) -> None:
    behaviour(
        "defence_movement_order",
        "completed>authorised",
        code="DMO-24",
        route_name="depot to embarkation port",
        convoy_vehicles=9,
        movement_cents=486000,
        starts_on="2027-09-06",
    )


def test_defence_escort_plan_behaviour(behaviour) -> None:
    behaviour(
        "defence_escort_plan",
        "stood_down>approved",
        code="DEP-15",
        escort_level="combined",
        personnel_count=24,
        escort_cents=310000,
        deployed_on="2027-09-06",
    )


def test_defence_security_clearance_behaviour(behaviour) -> None:
    behaviour(
        "defence_security_clearance",
        "granted>vetted",
        code="DSC-40",
        holder_name="K. Ibrahim",
        clearance_level="restricted",
        vetting_cents=42000,
        granted_on="2027-08-28",
    )


def test_defence_packing_inspection_behaviour(behaviour) -> None:
    behaviour(
        "defence_packing_inspection",
        "passed>inspected",
        code="DPI-56",
        standard="mil_std",
        crate_count=132,
        defect_count=1,
        inspection_cents=68400,
        inspected_on="2027-09-03",
    )


def test_defence_route_clearance_behaviour(behaviour) -> None:
    behaviour(
        "defence_route_clearance",
        "cleared>assessed",
        code="DRC-31",
        bridge_limit_grams=45000000,
        route_kilometres=286,
        survey_cents=97500,
        surveyed_on="2027-09-01",
    )


def test_defence_custody_transfer_behaviour(behaviour) -> None:
    behaviour(
        "defence_custody_transfer",
        "acknowledged>signed",
        code="DCT-63",
        receiving_unit="logistics battalion",
        seal_count=18,
        transfer_cents=12600,
        transferred_on="2027-09-08",
    )


def test_defence_delivery_receipt_behaviour(behaviour) -> None:
    behaviour(
        "defence_delivery_receipt",
        "closed>received",
        code="DDR-70",
        received_units=18,
        shortage_units=0,
        receipt_cents=8400,
        received_on="2027-09-10",
    )


def test_defence_freight_reports_exact(engine: Engine, seed) -> None:
    parent = seed(
        "defence_consignment",
        reference="DFC-R1",
        cargo_category="vehicles",
        classification="restricted",
        freight_cents=1240000,
    )
    cancelled = seed(
        "defence_consignment",
        reference="DFC-R2",
        cargo_category="rations",
        classification="unclassified",
        freight_cents=355000,
    )
    engine.transition(ACTOR, "defence_consignment", cancelled["id"], "cancelled")
    child = seed(
        "defence_escort_plan",
        defence_consignment=parent["id"],
        code="DEP-R1",
        escort_level="combined",
        personnel_count=24,
        escort_cents=310000,
    )
    engine.transition(ACTOR, "defence_escort_plan", child["id"], "approved")
    engine.transition(ACTOR, "defence_escort_plan", child["id"], "deployed")
    seed(
        "defence_movement_order",
        defence_consignment=parent["id"],
        code="DMO-R1",
        route_name="depot to embarkation port",
        movement_cents=486000,
    )
    assert defence_freight_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"notified": 1, "cancelled": 1},
        "escort_plans_by_level": {"combined": 1},
        "movement_orders_by_state": {"drafted": 1},
    }
    assert defence_freight_by_category(engine, ACTOR) == {
        "freight_cents_by_category": {"vehicles": 1240000},
        "freight_total_cents": 1595000,
        "freight_known": 2,
    }
    assert defence_freight_escort_costs(engine, ACTOR) == {
        "deployed_escort_totals": {"escort_cents": 310000, "personnel_count": 24},
        "movement_cents_by_state": {"drafted": 486000},
    }
