"""Round-6 position services: exact cross-record outcomes."""

from __future__ import annotations

from collections import deque
from typing import Any

from conftest import ACTOR
from manifestline import catalog
from manifestline import services_round6b as svc
from manifestline.engine import Engine


def _walker(engine: Engine, seed: Any, parent: str, pid: str) -> Any:
    """Return a seeder that walks a child to a target state."""

    def walk(entity: str, target: str, **fields: Any) -> dict:
        row = seed(entity, **{parent: pid}, **fields)
        declared = catalog.entity(entity)
        routes = {declared.states[0]: ()}
        queue = deque([declared.states[0]])
        while queue:
            state = queue.popleft()
            for source, nxt in declared.transitions:
                if source == state and nxt not in routes:
                    routes[nxt] = routes[state] + (nxt,)
                    queue.append(nxt)
        for state in routes[target]:
            engine.transition(ACTOR, entity, row["id"], state)
        return row

    return walk


def test_beverage_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "beverage_consignment",
        reference="BEV-710",
        beverage_kind="beer",
        channel="on_trade",
        case_count=640,
    )
    pid = parent["id"]
    walk = _walker(engine, seed, "beverage_consignment", pid)
    walk("beverage_bottle_inspection", "passed")
    walk("beverage_bottle_inspection", "passed")
    walk("beverage_bottle_inspection", "failed")
    walk("beverage_keg_pool", "dispatched", keg_count=120, deposit_cents=360000)
    walk("beverage_keg_pool", "collected", keg_count=999, deposit_cents=999)
    walk("beverage_route_delivery", "delivered", crate_count=84)
    walk("beverage_route_delivery", "planned", crate_count=999)
    walk("beverage_excise_stamp_batch", "applied", stamp_count=12000)
    walk("beverage_excise_stamp_batch", "requested", stamp_count=999)
    assert svc.beverage_consignment_position(engine, ACTOR, pid) == {
        "reference": "BEV-710",
        "beverage_kind": "beer",
        "channel": "on_trade",
        "case_count": 640,
        "dispatched_kegs": 120,
        "keg_deposit_cents": 360000,
        "delivered_crates": 84,
        "applied_excise_stamps": 12000,
        "bottle_inspection_pass_bp": 6667,
        "failed_bottle_inspections": 1,
    }


def test_footwear_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "footwear_consignment",
        reference="FTW-540",
        footwear_kind="running",
        season="autumn",
        pair_count=8400,
    )
    pid = parent["id"]
    walk = _walker(engine, seed, "footwear_consignment", pid)
    walk("footwear_carton_qc", "passed")
    walk("footwear_carton_qc", "passed")
    walk("footwear_carton_qc", "failed")
    walk("footwear_store_allocation", "shipped", allocated_pair_count=1260, allocation_cents=214000)
    walk("footwear_store_allocation", "proposed", allocated_pair_count=999, allocation_cents=999)
    walk("footwear_pairing_check", "matched", checked_pair_count=8400)
    walk("footwear_pairing_check", "queued", checked_pair_count=999)
    walk("footwear_return_grading", "resalable", returned_pair_count=318)
    walk("footwear_return_grading", "received", returned_pair_count=999)
    assert svc.footwear_consignment_position(engine, ACTOR, pid) == {
        "reference": "FTW-540",
        "footwear_kind": "running",
        "season": "autumn",
        "pair_count": 8400,
        "allocated_pairs": 1260,
        "store_allocation_cents": 214000,
        "checked_pairs": 8400,
        "resalable_returned_pairs": 318,
        "allocation_bp": 1500,
        "failed_carton_qc": 1,
    }


def test_chassis_pool_agreement_position(engine: Engine, seed) -> None:
    parent = seed(
        "chassis_pool_agreement",
        reference="CHP-410",
        pool_model="cooperative",
        region="central",
        chassis_count=240,
    )
    pid = parent["id"]
    walk = _walker(engine, seed, "chassis_pool_agreement", pid)
    walk("chassis_pool_unit", "available")
    walk("chassis_pool_unit", "available")
    walk("chassis_pool_unit", "retired")
    walk("chassis_pool_dispatch", "returned", trip_count=3, dispatch_cents=39200)
    walk("chassis_pool_dispatch", "planned", trip_count=999, dispatch_cents=999)
    walk("chassis_pool_repair", "completed", part_count=6)
    walk("chassis_pool_repair", "reported", part_count=999)
    walk("chassis_pool_billing", "paid", rental_day_count=21)
    walk("chassis_pool_billing", "drafted", rental_day_count=999)
    assert svc.chassis_pool_agreement_position(engine, ACTOR, pid) == {
        "reference": "CHP-410",
        "pool_model": "cooperative",
        "region": "central",
        "chassis_count": 240,
        "billed_trips": 3,
        "dispatch_cents": 39200,
        "completed_repair_parts": 6,
        "paid_rental_days": 21,
        "available_unit_bp": 6667,
        "retired_units": 1,
    }


def test_vessel_charter_fixture_position(engine: Engine, seed) -> None:
    parent = seed(
        "vessel_charter_fixture",
        reference="VCH-905",
        charter_kind="time",
        vessel_kind="bulk",
        deadweight_grams=58000000000,
    )
    pid = parent["id"]
    walk = _walker(engine, seed, "vessel_charter_fixture", pid)
    walk("vessel_charter_bunker_survey", "agreed")
    walk("vessel_charter_bunker_survey", "agreed")
    walk("vessel_charter_bunker_survey", "disputed")
    walk("vessel_charter_hire_statement", "paid", hire_day_count=30, hire_cents=1350000)
    walk("vessel_charter_hire_statement", "drafted", hire_day_count=999, hire_cents=999)
    walk("vessel_charter_offhire_event", "agreed", lost_day_count=3)
    walk("vessel_charter_offhire_event", "reported", lost_day_count=999)
    walk("vessel_charter_commission", "paid", invoice_count=3)
    walk("vessel_charter_commission", "drafted", invoice_count=999)
    assert svc.vessel_charter_fixture_position(engine, ACTOR, pid) == {
        "reference": "VCH-905",
        "charter_kind": "time",
        "vessel_kind": "bulk",
        "deadweight_grams": 58000000000,
        "paid_hire_days": 30,
        "hire_cents": 1350000,
        "agreed_offhire_days": 3,
        "paid_commission_invoices": 3,
        "bunker_agreement_bp": 6667,
        "disputed_bunker_surveys": 1,
    }


def test_lng_cargo_position(engine: Engine, seed) -> None:
    parent = seed(
        "lng_cargo",
        reference="LNG-880",
        trade_kind="term",
        operation="import",
        parcel_grams=62000000000,
    )
    pid = parent["id"]
    walk = _walker(engine, seed, "lng_cargo", pid)
    walk("lng_loading_arm_inspection", "passed")
    walk("lng_loading_arm_inspection", "passed")
    walk("lng_loading_arm_inspection", "failed")
    walk("lng_storage_tank", "filling", capacity_grams=80000000000, storage_cents=612000)
    walk("lng_storage_tank", "available", capacity_grams=999, storage_cents=999)
    walk("lng_regasification_run", "sendout", sendout_grams=54000000000)
    walk("lng_regasification_run", "scheduled", sendout_grams=999)
    walk("lng_truck_loading", "loaded", loaded_grams=19000000)
    walk("lng_truck_loading", "booked", loaded_grams=999)
    assert svc.lng_cargo_position(engine, ACTOR, pid) == {
        "reference": "LNG-880",
        "trade_kind": "term",
        "operation": "import",
        "parcel_grams": 62000000000,
        "holding_capacity_grams": 80000000000,
        "tank_storage_cents": 612000,
        "sendout_grams": 54000000000,
        "truck_loaded_grams": 19000000,
        "sendout_bp": 8710,
        "failed_loading_arm_inspections": 1,
    }


def test_oil_spill_incident_position(engine: Engine, seed) -> None:
    parent = seed(
        "oil_spill_incident",
        reference="OIL-720",
        oil_kind="crude",
        source="vessel",
        spill_grams=840000000,
    )
    pid = parent["id"]
    walk = _walker(engine, seed, "oil_spill_incident", pid)
    walk("oil_spill_wildlife_rescue", "released")
    walk("oil_spill_wildlife_rescue", "released")
    walk("oil_spill_wildlife_rescue", "died")
    walk("oil_spill_boom_deployment", "deployed", boom_length_mm=1200000, section_count=24)
    walk("oil_spill_boom_deployment", "planned", boom_length_mm=999, section_count=999)
    walk("oil_spill_skimmer_run", "offloaded", recovered_grams=126000000)
    walk("oil_spill_skimmer_run", "scheduled", recovered_grams=999)
    walk("oil_spill_waste_disposal", "transported", waste_grams=96000000)
    walk("oil_spill_waste_disposal", "collected", waste_grams=999)
    assert svc.oil_spill_incident_position(engine, ACTOR, pid) == {
        "reference": "OIL-720",
        "oil_kind": "crude",
        "source": "vessel",
        "spill_grams": 840000000,
        "deployed_boom_length_mm": 1200000,
        "boom_sections": 24,
        "recovered_grams": 126000000,
        "disposed_waste_grams": 96000000,
        "recovery_bp": 1500,
        "wildlife_deaths": 1,
    }
