"""Marine2 position services: exact cross-record outcomes."""

from __future__ import annotations

from datetime import date

from conftest import ACTOR
from manifestline import services_marine2 as svc
from manifestline.engine import Engine
from marine_seeds import (
    ballast_discharge_log,
    ballast_sampling_record,
    ballast_tank_inspection,
    ballast_treatment_run,
    ballast_water_plan,
    container,
    crew_change_request,
    crew_medical_certificate,
    crew_sign_off_record,
    crew_travel_order,
    crew_visa_application,
    defence_consignment,
    defence_delivery_receipt,
    defence_escort_plan,
    defence_movement_order,
    defence_packing_inspection,
    defence_route_clearance,
    dg_acceptance_check,
    dg_emergency_response,
    empty_container_move,
    empty_repositioning_plan,
    ftz_admission,
    ftz_inventory_count,
    ftz_operator_licence,
    ftz_withdrawal_order,
    hazmat_consignment,
    hazmat_package_check,
    offshore_crew_transfer,
    offshore_supply_run,
    pallet_hire_invoice_line,
    pallet_issue,
    pallet_loss_claim,
    pallet_pool_account,
    pallet_return,
    pilot_boarding,
    pilot_incident_report,
    pilotage_assignment,
    pilotage_delay,
    platform_cargo_item,
    platform_standby_charge,
    repositioning_vessel_slot,
    towage_delay,
    towage_invoice_line,
    towage_job,
    transit_debt_notice,
    transit_declaration,
    transit_discharge_record,
    transit_guarantee,
    tug_dispatch,
)


def test_offshore_supply_run_position(engine: Engine, seed) -> None:
    run = offshore_supply_run(engine, seed, (), "OSR-1", "Alpha")
    platform_cargo_item(engine, seed, ("loaded", "delivered"), run["id"], 120000, 340000)
    seed("platform_cargo_item", offshore_supply_run=run["id"], weight_grams=50000)
    seed("offshore_crew_transfer", offshore_supply_run=run["id"], passenger_count=12)
    offshore_crew_transfer(engine, seed, ("cancelled",), run["id"], 99)
    platform_standby_charge(engine, seed, ("disputed",), run["id"], 7, 21000)
    p = svc.offshore_supply_run_position(engine, ACTOR, run["id"])
    assert (p["reference"], p["platform_name"]) == ("OSR-1", "Alpha")
    assert p["cargo_by_state"] == {"delivered": 1, "manifested": 1}
    assert (p["delivery_bp"], p["delivered_weight_grams"]) == (5000, 120000)
    assert (p["delivered_value_cents"], p["crew_passengers"]) == (340000, 12)
    assert p["disputed_standby_cents"] == 21000


def test_towage_job_position(engine: Engine, seed) -> None:
    job = towage_job(engine, seed, (), "TJ-1", "harbour")
    tug_dispatch(engine, seed, ("underway", "arrived", "released"), job["id"])
    towage_delay(engine, seed, ("investigating", "accepted"), job["id"], 95, "weather")
    towage_invoice_line(engine, seed, ("issued",), job["id"], 120000, "2027-01-10")
    towage_invoice_line(engine, seed, ("issued", "paid"), job["id"], 80000)
    p = svc.towage_job_position(engine, ACTOR, job["id"], today=date(2027, 2, 1))
    assert (p["reference"], p["tow_kind"], p["released_dispatches"]) == ("TJ-1", "harbour", 1)
    assert (p["accepted_delay_minutes"], p["outstanding_cents"]) == (95, 120000)
    assert (p["paid_cents"], p["collection_bp"], p["overdue_invoice_lines"]) == (80000, 4000, 1)


def test_pilotage_assignment_position(engine: Engine, seed) -> None:
    job = pilotage_assignment(engine, seed, (), "PA-1", "Valletta")
    pilot_boarding(engine, seed, ("launched", "alongside", "boarded"), job["id"])
    pilot_boarding(engine, seed, ("aborted",), job["id"])
    pilotage_delay(engine, seed, ("investigating", "accepted"), job["id"], 40, "fog")
    pilot_incident_report(engine, seed, ("reviewing", "escalated"), job["id"], "contact", 75000)
    p = svc.pilotage_assignment_position(engine, ACTOR, job["id"])
    assert (p["port_name"], p["boarded"], p["aborted_boardings"]) == ("Valletta", 1, 1)
    assert (p["boarding_bp"], p["accepted_delay_minutes"]) == (5000, 40)
    assert (p["open_incidents"], p["open_damage_cents"]) == (1, 75000)


def test_empty_repositioning_plan_position(engine: Engine, seed) -> None:
    plan = empty_repositioning_plan(engine, seed, (), "ERP-1", 4)
    box = container(engine, seed, ("loaded",), "EQ-1", "40gp")
    empty_container_move(
        engine,
        seed,
        ("dispatched", "in_transit", "arrived"),
        plan["id"],
        box["id"],
        "reefer",
        45000,
    )
    seed("empty_container_move", empty_repositioning_plan=plan["id"], equipment_kind="dry")
    repositioning_vessel_slot(engine, seed, ("confirmed",), plan["id"], 3)
    p = svc.empty_repositioning_plan_position(engine, ACTOR, plan["id"])
    assert (p["planned_containers"], p["arrived_moves"], p["arrival_bp"]) == (4, 1, 2500)
    assert (p["arrived_haulage_cents"], p["committed_slots"]) == (45000, 3)
    assert p["containers_by_state"] == {"loaded": 1}


def test_pallet_pool_account_position(engine: Engine, seed) -> None:
    account = pallet_pool_account(engine, seed, (), "PPA-1", "euro")
    pallet_issue(engine, seed, ("issued", "in_transit", "delivered"), account["id"], 100)
    pallet_return(engine, seed, ("collected", "inspected", "credited"), account["id"], 72)
    pallet_loss_claim(engine, seed, ("investigating", "settled"), account["id"], 8)
    pallet_hire_invoice_line(engine, seed, ("issued",), account["id"], 100, 14, 42000)
    p = svc.pallet_pool_account_position(engine, ACTOR, account["id"])
    assert (p["pallet_kind"], p["delivered_pallets"], p["credited_returns"]) == ("euro", 100, 72)
    assert (p["net_outstanding"], p["return_bp"]) == (28, 7200)
    assert (p["loss_pallets"], p["outstanding_hire_cents"]) == (8, 42000)


def test_hazmat_consignment_position(engine: Engine, seed) -> None:
    load = hazmat_consignment(engine, seed, (), "HZ-1", "flammable", "UN1203")
    hazmat_package_check(engine, seed, ("inspected", "passed"), load["id"], "drum", 40, 1)
    hazmat_package_check(engine, seed, ("inspected", "failed"), load["id"], "box", 10, 3)
    dg_acceptance_check(engine, seed, ("checked", "rejected"), load["id"], 2)
    dg_emergency_response(engine, seed, ("responding",), load["id"], "leak", 85000)
    p = svc.hazmat_consignment_position(engine, ACTOR, load["id"])
    assert (p["hazard_class"], p["pass_bp"]) == ("flammable", 5000)
    assert (p["decided_packages"], p["decided_defects"]) == (50, 4)
    assert (p["rejected_acceptances"], p["open_emergencies"]) == (1, 1)
    assert p["open_cleanup_cents"] == 85000


def test_transit_declaration_position(engine: Engine, seed) -> None:
    declaration = transit_declaration(engine, seed, (), "TD-9", "t1", 2000000)
    transit_guarantee(engine, seed, ("issued",), declaration["id"], 1500000)
    transit_debt_notice(engine, seed, ("notified",), declaration["id"], 400000)
    transit_discharge_record(engine, seed, ("checked",), declaration["id"], 120, 3)
    p = svc.transit_declaration_position(engine, ACTOR, declaration["id"])
    assert (p["procedure"], p["duty_at_risk_cents"]) == ("t1", 2000000)
    assert (p["guarantee_ceiling_cents"], p["coverage_bp"]) == (1500000, 7500)
    assert (p["open_debt_duty_cents"], p["shortage_packages"]) == (400000, 3)


def test_ftz_admission_position(engine: Engine, seed) -> None:
    admission = ftz_admission(engine, seed, (), "FTZ-1", "Jebel Ali", 200)
    ftz_withdrawal_order(
        engine, seed, ("declared", "released", "exported"), admission["id"], "re_export", 75, 600000
    )
    ftz_inventory_count(engine, seed, ("counting", "discrepancy"), admission["id"], 4)
    ftz_operator_licence(engine, seed, ("granted",), admission["id"], "2027-11-30")
    p = svc.ftz_admission_position(engine, ACTOR, admission["id"])
    assert (p["zone_name"], p["admitted_packages"], p["exported_packages"]) == (
        "Jebel Ali",
        200,
        75,
    )
    assert (p["remaining_packages"], p["withdrawal_bp"]) == (125, 3750)
    assert (p["variance_packages"], p["earliest_licence_expiry_on"]) == (4, "2027-11-30")


def test_ballast_water_plan_position(engine: Engine, seed) -> None:
    plan = ballast_water_plan(engine, seed, (), "BWP-1", "d2_treatment")
    ballast_treatment_run(engine, seed, ("treating", "completed"), plan["id"], "uv", 3200)
    ballast_treatment_run(engine, seed, ("treating", "failed"), plan["id"], "ozone", 900)
    ballast_sampling_record(engine, seed, ("sampled", "analysed", "compliant"), plan["id"], 4)
    ballast_sampling_record(engine, seed, ("sampled", "analysed", "non_compliant"), plan["id"], 40)
    ballast_discharge_log(engine, seed, ("discharging", "completed"), plan["id"], 3000)
    ballast_tank_inspection(engine, seed, ("inspected", "defective"), plan["id"], "poor", 3)
    p = svc.ballast_water_plan_position(engine, ACTOR, plan["id"])
    assert (p["method"], p["completed_treatments"], p["failed_treatments"]) == (
        "d2_treatment",
        1,
        1,
    )
    assert (p["treated_volume_cbm"], p["compliance_bp"]) == (3200, 5000)
    assert (p["discharged_volume_cbm"], p["defective_tanks"]) == (3000, 1)


def test_crew_change_request_position(engine: Engine, seed) -> None:
    request = crew_change_request(engine, seed, (), "CCR-1", "Singapore", 18, 16)
    crew_visa_application(engine, seed, ("submitted", "granted"), request["id"], "transit")
    crew_visa_application(engine, seed, ("submitted", "refused"), request["id"], "work")
    crew_travel_order(engine, seed, ("ticketed", "travelled"), request["id"], "flight", 9)
    crew_medical_certificate(engine, seed, ("examined", "fit"), request["id"])
    crew_medical_certificate(engine, seed, ("examined", "unfit"), request["id"])
    crew_sign_off_record(
        engine, seed, ("cleared", "signed_off", "repatriated"), request["id"], 125000
    )
    p = svc.crew_change_request_position(engine, ACTOR, request["id"])
    assert (p["port_name"], p["joining_count"], p["visa_grant_bp"]) == ("Singapore", 18, 5000)
    assert (p["travelled_passengers"], p["fit_medicals"], p["unfit_medicals"]) == (9, 1, 1)
    assert p["repatriation_balance_cents"] == 125000


def test_defence_consignment_position(engine: Engine, seed) -> None:
    load = defence_consignment(engine, seed, (), "DC-1", "vehicles", "restricted")
    defence_movement_order(engine, seed, ("authorised", "executing", "completed"), load["id"], 6)
    defence_escort_plan(engine, seed, ("approved", "deployed"), load["id"], "military", 12)
    defence_packing_inspection(engine, seed, ("inspected", "passed"), load["id"], "mil_std")
    defence_packing_inspection(engine, seed, ("inspected", "failed"), load["id"], "commercial")
    defence_route_clearance(engine, seed, ("assessed", "blocked"), load["id"], 340)
    defence_delivery_receipt(engine, seed, ("received", "checked"), load["id"], 22, 2)
    p = svc.defence_consignment_position(engine, ACTOR, load["id"])
    assert (p["cargo_category"], p["classification"]) == ("vehicles", "restricted")
    assert (p["completed_movements"], p["escort_personnel"]) == (1, 12)
    assert (p["packing_pass_bp"], p["blocked_routes"], p["shortage_bp"]) == (5000, 1, 909)
