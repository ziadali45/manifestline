"""End-to-end CLI scenarios: offshore, towage, pilotage and allied positions."""

import json
from pathlib import Path
from typing import Any

import pytest

from conftest import cli_create_args
from manifestline.cli import main

Capsys = pytest.CaptureFixture[str]


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "marine3.db")


def run(db: str, *args: str) -> int:
    return main(["--db", db, *args])


def _json(capsys: Capsys) -> Any:
    return json.loads(capsys.readouterr().out)


def _seed(db: str, capsys: Capsys, entity: str, spec: str) -> dict[str, Any]:
    """Create from a pipe-separated field=value spec (values may hold spaces)."""
    fields = dict(pair.split("=", 1) for pair in spec.split("|"))
    assert run(db, "--json", *cli_create_args(entity, **fields)) == 0, entity
    return _json(capsys)


def _move(db: str, capsys: Capsys, entity: str, record_id: str, *targets: str) -> None:
    for target in targets:
        assert run(db, "--json", "entity", "transition", entity, record_id, target) == 0
        assert _json(capsys)["state"] == target


def _position(db: str, capsys: Capsys, name: str, record_id: str) -> Any:
    assert run(db, "--json", "service", name, record_id) == 0, name
    return _json(capsys)


def _analytics(db: str, capsys: Capsys, name: str) -> Any:
    assert run(db, "--json", "analytics", name) == 0, name
    return _json(capsys)


def test_offshore_supply_run_position_and_health(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "offshore_supply_run",
        "reference=OS-MAR3-101|platform_name=Kestrel Alpha|"
        "supply_vessel=MV North Supplier|deck_cargo_grams=18400000|"
        "charter_cents=42000.00|sailing_on=2027-08-02",
    )
    assert (parent["id"], parent["state"], parent["charter_cents"]) == (
        "offshore_supply_run-000001",
        "planned",
        4_200_000,
    )
    cargo = "offshore_supply_run=offshore_supply_run-000001|"
    done = _seed(
        db,
        capsys,
        "platform_cargo_item",
        cargo + "code=PCI-101|description=Drill pipe|weight_grams=2500000|value_cents=8500.00",
    )
    _move(db, capsys, "platform_cargo_item", done["id"], "loaded", "delivered")
    loaded = _seed(
        db,
        capsys,
        "platform_cargo_item",
        cargo + "code=PCI-102|description=Stores|weight_grams=900000|value_cents=2100.00",
    )
    _move(db, capsys, "platform_cargo_item", loaded["id"], "loaded")
    _seed(
        db,
        capsys,
        "offshore_crew_transfer",
        cargo + "reference=OCT-101|passenger_count=12|transfer_kind=helicopter|fare_cents=640.00",
    )
    standby = _seed(
        db,
        capsys,
        "platform_standby_charge",
        cargo + "reference=PSC-101|standby_hours=9|weather_kind=swell|amount_cents=3200.00",
    )
    _move(db, capsys, "platform_standby_charge", standby["id"], "disputed")
    _seed(
        db,
        capsys,
        "supply_vessel_inspection",
        cargo + "code=SVI-101|inspector=Harbour Surveyors|inspected_on=2027-08-01|defect_count=2",
    )
    assert _position(db, capsys, "offshore-supply-run-position", parent["id"]) == {
        "reference": "OS-MAR3-101",
        "platform_name": "Kestrel Alpha",
        "cargo_by_state": {"delivered": 1, "loaded": 1},
        "delivery_bp": 5000,
        "delivered_weight_grams": 2_500_000,
        "delivered_value_cents": 850_000,
        "crew_passengers": 12,
        "disputed_standby_cents": 320_000,
    }
    assert _analytics(db, capsys, "offshore-supply-health") == {
        "runs_by_state": {"planned": 1},
        "runs_by_platform": {"Kestrel Alpha": 1},
        "charter_cents": 4_200_000,
        "cargo_by_state": {"delivered": 1, "loaded": 1},
        "cargo_value_by_state": {"delivered": 850_000, "loaded": 210_000},
        "delivery_bp": 5000,
        "passengers_by_transfer_kind": {"helicopter": 12},
        "disputed_standby_cents": 320_000,
        "inspections_by_state": {"scheduled": 1},
    }


def test_towage_job_position_and_health(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "towage_job",
        "reference=TW-MAR3-202|vessel_name=MV Harbour Empress|tug_name=MT Atlas|"
        "tow_kind=harbour|bollard_pull_tonnes=65|towage_cents=9800.00|tow_on=2027-08-04",
    )
    job = "towage_job=towage_job-000001|"
    dispatch = _seed(
        db, capsys, "tug_dispatch", job + "code=TD-202|tug_name=MT Atlas|transit_minutes=38"
    )
    _move(db, capsys, "tug_dispatch", dispatch["id"], "underway", "arrived", "released")
    delay = _seed(
        db,
        capsys,
        "towage_delay",
        job + "reference=TWD-202|delay_minutes=45|cause=weather|demurrage_cents=900.00",
    )
    _move(db, capsys, "towage_delay", delay["id"], "investigating", "accepted")
    paid = _seed(
        db,
        capsys,
        "towage_invoice_line",
        job + "reference=TWI-202|description=Berthing tow|amount_cents=5000.00|due_on=2027-09-01",
    )
    _move(db, capsys, "towage_invoice_line", paid["id"], "issued", "paid")
    issued = _seed(
        db,
        capsys,
        "towage_invoice_line",
        job + "reference=TWI-203|description=Standby hour|amount_cents=2000.00|due_on=2027-09-01",
    )
    _move(db, capsys, "towage_invoice_line", issued["id"], "issued")
    _seed(
        db,
        capsys,
        "tow_wire_inspection",
        job + "code=TWW-202|wire_length_mm=180000|breaking_strain_tonnes=140",
    )
    assert _position(db, capsys, "towage-job-position", parent["id"]) == {
        "reference": "TW-MAR3-202",
        "tow_kind": "harbour",
        "released_dispatches": 1,
        "accepted_delay_minutes": 45,
        "outstanding_cents": 200_000,
        "paid_cents": 500_000,
        "collection_bp": 7143,
        "overdue_invoice_lines": 0,
    }
    assert _analytics(db, capsys, "towage-health") == {
        "jobs_by_state": {"booked": 1},
        "jobs_by_tow_kind": {"harbour": 1},
        "max_bollard_pull_tonnes": 65,
        "accepted_delay_minutes": 45,
        "delay_minutes_by_cause": {"weather": 45},
        "invoice_cents_by_state": {"issued": 200_000, "paid": 500_000},
        "collection_bp": 7143,
        "wire_inspections_by_state": {"scheduled": 1},
    }


def test_pilotage_assignment_position_and_health(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "pilotage_assignment",
        "reference=PL-MAR3-303|vessel_name=MV Channel Empress|pilot_name=J. Ferreira|"
        "port_name=Rotterdam|draught_mm=12500|pilotage_cents=4200.00|"
        "pilot_on=2027-08-06",
    )
    job = "pilotage_assignment=pilotage_assignment-000001|"
    boarded = _seed(
        db, capsys, "pilot_boarding", job + "code=PB-303|launch_name=PLV Swift|boarding_minutes=24"
    )
    _move(db, capsys, "pilot_boarding", boarded["id"], "launched", "alongside", "boarded")
    aborted = _seed(db, capsys, "pilot_boarding", job + "code=PB-304|launch_name=PLV Gale")
    _move(db, capsys, "pilot_boarding", aborted["id"], "aborted")
    delay = _seed(
        db,
        capsys,
        "pilotage_delay",
        job + "reference=PLD-303|delay_minutes=30|cause=fog|charge_cents=275.00",
    )
    _move(db, capsys, "pilotage_delay", delay["id"], "investigating", "accepted")
    _seed(
        db,
        capsys,
        "pilot_incident_report",
        job + "reference=PIR-303|incident_kind=near_miss|damage_cents=15000.00|witness_count=3",
    )
    _seed(
        db,
        capsys,
        "vessel_traffic_clearance",
        job + "code=VTC-303|channel=Maasgeul|clearance_minutes=55",
    )
    assert _position(db, capsys, "pilotage-assignment-position", parent["id"]) == {
        "reference": "PL-MAR3-303",
        "port_name": "Rotterdam",
        "boarded": 1,
        "aborted_boardings": 1,
        "boarding_bp": 5000,
        "accepted_delay_minutes": 30,
        "open_incidents": 1,
        "open_damage_cents": 1_500_000,
    }
    assert _analytics(db, capsys, "pilotage-health") == {
        "assignments_by_state": {"requested": 1},
        "assignments_by_port": {"Rotterdam": 1},
        "pilotage_cents": 420_000,
        "boardings_by_state": {"aborted": 1, "boarded": 1},
        "boarding_bp": 5000,
        "accepted_delay_minutes": 30,
        "incidents_by_state": {"filed": 1},
        "open_damage_cents": 1_500_000,
        "clearances_by_state": {"requested": 1},
    }


def test_empty_repositioning_plan_position_and_health(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "empty_repositioning_plan",
        "reference=ER-MAR3-404|origin_depot=Hamburg West|"
        "destination_depot=Prague Rail|container_count=40|"
        "reposition_cents=12800.00|start_on=2027-08-09",
    )
    plan = "empty_repositioning_plan=empty_repositioning_plan-000001|"
    arrived = _seed(
        db,
        capsys,
        "empty_container_move",
        plan + "code=ECM-404|equipment_kind=dry|haulage_cents=320.00|transit_days=3",
    )
    _move(db, capsys, "empty_container_move", arrived["id"], "dispatched", "in_transit", "arrived")
    sent = _seed(
        db,
        capsys,
        "empty_container_move",
        plan + "code=ECM-405|equipment_kind=reefer|haulage_cents=410.00|transit_days=4",
    )
    _move(db, capsys, "empty_container_move", sent["id"], "dispatched")
    slot = _seed(
        db,
        capsys,
        "repositioning_vessel_slot",
        plan + "reference=RVS-404|vessel_name=MV Baltic Feeder|slot_count=25|slot_cents=275.00",
    )
    _move(db, capsys, "repositioning_vessel_slot", slot["id"], "confirmed")
    forecast = _seed(
        db,
        capsys,
        "container_deficit_forecast",
        plan + "reference=CDF-404|forecast_week=2027-W34|deficit_count=18",
    )
    _move(db, capsys, "container_deficit_forecast", forecast["id"], "published")
    assert _position(db, capsys, "empty-repositioning-plan-position", parent["id"]) == {
        "reference": "ER-MAR3-404",
        "planned_containers": 40,
        "arrived_moves": 1,
        "arrival_bp": 250,
        "arrived_haulage_cents": 32_000,
        "committed_slots": 25,
        "containers_by_state": {},
    }
    assert _analytics(db, capsys, "empty-repositioning-health") == {
        "plans_by_state": {"drafted": 1},
        "planned_containers": 40,
        "reposition_cents": 1_280_000,
        "moves_by_state": {"arrived": 1, "dispatched": 1},
        "moves_by_equipment": {"dry": 1, "reefer": 1},
        "arrival_bp": 5000,
        "haulage_cents_by_state": {"arrived": 32_000, "dispatched": 41_000},
        "committed_slots": 25,
        "forecast_deficit": 18,
    }


def test_pallet_pool_account_position_and_health(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "pallet_pool_account",
        "reference=PP-MAR3-505|customer_name=Nordwind Foods|pallet_kind=euro|"
        "balance_count=120|deposit_cents=2400.00|opened_on=2027-08-11",
    )
    acct = "pallet_pool_account=pallet_pool_account-000001|"
    issue = _seed(
        db, capsys, "pallet_issue", acct + "code=PI-505|issued_count=500|depot_name=Bremen Pool"
    )
    _move(db, capsys, "pallet_issue", issue["id"], "issued", "in_transit", "delivered")
    returned = _seed(
        db,
        capsys,
        "pallet_return",
        acct + "reference=PR-505|returned_count=320|damaged_count=5|credit_cents=576.00",
    )
    _move(db, capsys, "pallet_return", returned["id"], "collected", "inspected", "credited")
    loss = _seed(
        db, capsys, "pallet_loss_claim", acct + "reference=PLC-505|lost_count=12|claim_cents=216.00"
    )
    _move(db, capsys, "pallet_loss_claim", loss["id"], "investigating", "settled")
    hire = _seed(
        db,
        capsys,
        "pallet_hire_invoice_line",
        acct + "reference=PHI-505|pallet_count=500|hire_days=14|amount_cents=840.00",
    )
    _move(db, capsys, "pallet_hire_invoice_line", hire["id"], "issued")
    assert _position(db, capsys, "pallet-pool-account-position", parent["id"]) == {
        "reference": "PP-MAR3-505",
        "pallet_kind": "euro",
        "delivered_pallets": 500,
        "credited_returns": 320,
        "net_outstanding": 180,
        "return_bp": 6400,
        "loss_pallets": 12,
        "outstanding_hire_cents": 84_000,
    }
    assert _analytics(db, capsys, "pallet-pooling-health") == {
        "accounts_by_state": {"opened": 1},
        "accounts_by_pallet_kind": {"euro": 1},
        "balance_count": 120,
        "delivered_pallets": 500,
        "credited_returns": 320,
        "net_outstanding": 180,
        "return_bp": 6400,
        "loss_claim_cents": 21_600,
        "outstanding_hire_cents": 84_000,
    }


def test_hazmat_consignment_position_and_health(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "hazmat_consignment",
        "reference=HZ-MAR3-606|hazard_class=flammable|un_number=UN1203|"
        "packing_group=II|net_mass_grams=18000000|freight_cents=9600.00|"
        "load_on=2027-08-13",
    )
    load = "hazmat_consignment=hazmat_consignment-000001|"
    passed = _seed(
        db,
        capsys,
        "hazmat_package_check",
        load + "code=HPC-606|package_type=drum|package_count=120|defect_count=2",
    )
    _move(db, capsys, "hazmat_package_check", passed["id"], "inspected", "passed")
    failed = _seed(
        db,
        capsys,
        "hazmat_package_check",
        load + "code=HPC-607|package_type=ibc|package_count=40|defect_count=7",
    )
    _move(db, capsys, "hazmat_package_check", failed["id"], "inspected", "failed")
    accept = _seed(
        db,
        capsys,
        "dg_acceptance_check",
        load + "code=DGA-606|document_count=6|discrepancy_count=1",
    )
    _move(db, capsys, "dg_acceptance_check", accept["id"], "checked", "rejected")
    _seed(
        db,
        capsys,
        "dg_emergency_response",
        load + "code=DGE-606|incident_type=leak|response_minutes=35|cleanup_cents=4500.00",
    )
    assert _position(db, capsys, "hazmat-consignment-position", parent["id"]) == {
        "reference": "HZ-MAR3-606",
        "hazard_class": "flammable",
        "pass_bp": 5000,
        "decided_packages": 160,
        "decided_defects": 9,
        "rejected_acceptances": 1,
        "open_emergencies": 1,
        "open_cleanup_cents": 450_000,
    }
    assert _analytics(db, capsys, "dangerous-goods-health") == {
        "consignments_by_state": {"declared": 1},
        "consignments_by_hazard_class": {"flammable": 1},
        "net_mass_grams": 18_000_000,
        "freight_cents": 960_000,
        "package_checks_by_state": {"failed": 1, "passed": 1},
        "pass_bp": 5000,
        "defects_by_package_type": {"drum": 2, "ibc": 7},
        "acceptance_by_state": {"rejected": 1},
        "open_cleanup_cents": 450_000,
    }


def test_transit_declaration_position_and_health(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "transit_declaration",
        "reference=TD-MAR3-707|procedure=t1|office_of_departure=Rotterdam|"
        "office_of_destination=Basel|duty_at_risk_cents=25000.00|"
        "time_limit_days=6|lodged_on=2027-08-16",
    )
    decl = "transit_declaration=transit_declaration-000001|"
    guarantee = _seed(
        db,
        capsys,
        "transit_guarantee",
        decl + "code=TG-707|"
        "guarantor=Alpine Surety|guarantee_type=comprehensive|"
        "ceiling_cents=30000.00|premium_cents=450.00",
    )
    _move(db, capsys, "transit_guarantee", guarantee["id"], "issued")
    seal = _seed(
        db, capsys, "transit_seal_check", decl + "code=TSC-707|seal_number=SL-8841|seal_count=2"
    )
    _move(db, capsys, "transit_seal_check", seal["id"], "verified")
    _seed(
        db,
        capsys,
        "transit_debt_notice",
        decl + "code=TDN-707|debtor=Alpine Trading|duty_cents=1200.00|interest_cents=36.00",
    )
    discharge = _seed(
        db,
        capsys,
        "transit_discharge_record",
        decl + "code=TDR-707|discharge_office=Basel|package_count=240|shortage_count=3",
    )
    _move(db, capsys, "transit_discharge_record", discharge["id"], "checked")
    assert _position(db, capsys, "transit-declaration-position", parent["id"]) == {
        "reference": "TD-MAR3-707",
        "procedure": "t1",
        "duty_at_risk_cents": 2_500_000,
        "guarantee_ceiling_cents": 3_000_000,
        "coverage_bp": 12000,
        "open_debt_duty_cents": 120_000,
        "shortage_packages": 3,
    }
    assert _analytics(db, capsys, "customs-transit-health") == {
        "declarations_by_state": {"lodged": 1},
        "declarations_by_procedure": {"t1": 1},
        "duty_at_risk_cents": 2_500_000,
        "guarantee_ceiling_cents": 3_000_000,
        "coverage_bp": 12000,
        "seal_checks_by_state": {"verified": 1},
        "fine_cents_by_deviation_type": {},
        "open_debt_duty_cents": 120_000,
        "open_debt_interest_cents": 3600,
    }


def test_defence_consignment_position_and_health(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "defence_consignment",
        "reference=DF-MAR3-808|cargo_category=vehicles|classification=restricted|"
        "unit_count=24|freight_cents=48000.00|move_on=2027-08-18",
    )
    load = "defence_consignment=defence_consignment-000001|"
    movement = _seed(
        db,
        capsys,
        "defence_movement_order",
        load + "code=DMO-808|route_name=Northgate Corridor|convoy_vehicles=8",
    )
    _move(
        db, capsys, "defence_movement_order", movement["id"], "authorised", "executing", "completed"
    )
    escort = _seed(
        db,
        capsys,
        "defence_escort_plan",
        load + "code=DEP-808|escort_level=combined|personnel_count=18|escort_cents=7200.00",
    )
    _move(db, capsys, "defence_escort_plan", escort["id"], "approved", "deployed")
    passed = _seed(
        db,
        capsys,
        "defence_packing_inspection",
        load + "code=DPI-808|standard=mil_std|crate_count=60|defect_count=1",
    )
    _move(db, capsys, "defence_packing_inspection", passed["id"], "inspected", "passed")
    failed = _seed(
        db,
        capsys,
        "defence_packing_inspection",
        load + "code=DPI-809|standard=commercial|crate_count=25|defect_count=4",
    )
    _move(db, capsys, "defence_packing_inspection", failed["id"], "inspected", "failed")
    route = _seed(
        db,
        capsys,
        "defence_route_clearance",
        load + "code=DRC-808|bridge_limit_grams=44000000|route_kilometres=312",
    )
    _move(db, capsys, "defence_route_clearance", route["id"], "assessed", "blocked")
    receipt = _seed(
        db,
        capsys,
        "defence_delivery_receipt",
        load + "code=DDR-808|received_units=24|shortage_units=2",
    )
    _move(db, capsys, "defence_delivery_receipt", receipt["id"], "received", "checked")
    assert _position(db, capsys, "defence-consignment-position", parent["id"]) == {
        "reference": "DF-MAR3-808",
        "cargo_category": "vehicles",
        "classification": "restricted",
        "completed_movements": 1,
        "escort_personnel": 18,
        "packing_pass_bp": 5000,
        "blocked_routes": 1,
        "shortage_bp": 833,
    }
    assert _analytics(db, capsys, "defence-freight-health") == {
        "consignments_by_state": {"notified": 1},
        "consignments_by_category": {"vehicles": 1},
        "unit_count": 24,
        "freight_cents": 4_800_000,
        "packing_by_state": {"failed": 1, "passed": 1},
        "packing_pass_bp": 5000,
        "defects_by_standard": {"commercial": 4, "mil_std": 1},
        "routes_by_state": {"blocked": 1},
        "received_units": 24,
        "shortage_bp": 833,
    }
