"""Marine2 position services: exact cross-record outcomes."""

from __future__ import annotations

from datetime import date

from conftest import ACTOR
from manifestline import services_marine2 as svc
from manifestline.engine import Engine


def _move(engine: Engine, entity: str, row: dict, *states: str) -> None:
    for state in states:
        engine.transition(ACTOR, entity, row["id"], state)


def test_offshore_supply_run_position(engine: Engine, seed) -> None:
    run = seed("offshore_supply_run", reference="OSR-1", platform_name="Alpha")
    cargo = seed(
        "platform_cargo_item",
        offshore_supply_run=run["id"],
        weight_grams=120000,
        value_cents=340000,
    )
    _move(engine, "platform_cargo_item", cargo, "loaded", "delivered")
    seed("platform_cargo_item", offshore_supply_run=run["id"], weight_grams=50000)
    seed("offshore_crew_transfer", offshore_supply_run=run["id"], passenger_count=12)
    cancelled = seed("offshore_crew_transfer", offshore_supply_run=run["id"], passenger_count=99)
    _move(engine, "offshore_crew_transfer", cancelled, "cancelled")
    standby = seed(
        "platform_standby_charge",
        offshore_supply_run=run["id"],
        standby_hours=7,
        amount_cents=21000,
    )
    _move(engine, "platform_standby_charge", standby, "disputed")
    p = svc.offshore_supply_run_position(engine, ACTOR, run["id"])
    assert (p["reference"], p["platform_name"]) == ("OSR-1", "Alpha")
    assert p["cargo_by_state"] == {"delivered": 1, "manifested": 1}
    assert (p["delivery_bp"], p["delivered_weight_grams"]) == (5000, 120000)
    assert (p["delivered_value_cents"], p["crew_passengers"]) == (340000, 12)
    assert p["disputed_standby_cents"] == 21000


def test_towage_job_position(engine: Engine, seed) -> None:
    job = seed("towage_job", reference="TJ-1", tow_kind="harbour")
    dispatch = seed("tug_dispatch", towage_job=job["id"])
    _move(engine, "tug_dispatch", dispatch, "underway", "arrived", "released")
    delay = seed("towage_delay", towage_job=job["id"], delay_minutes=95, cause="weather")
    _move(engine, "towage_delay", delay, "investigating", "accepted")
    issued = seed(
        "towage_invoice_line", towage_job=job["id"], amount_cents=120000, due_on="2027-01-10"
    )
    _move(engine, "towage_invoice_line", issued, "issued")
    paid = seed("towage_invoice_line", towage_job=job["id"], amount_cents=80000)
    _move(engine, "towage_invoice_line", paid, "issued", "paid")
    p = svc.towage_job_position(engine, ACTOR, job["id"], today=date(2027, 2, 1))
    assert (p["reference"], p["tow_kind"], p["released_dispatches"]) == ("TJ-1", "harbour", 1)
    assert (p["accepted_delay_minutes"], p["outstanding_cents"]) == (95, 120000)
    assert (p["paid_cents"], p["collection_bp"], p["overdue_invoice_lines"]) == (80000, 4000, 1)


def test_pilotage_assignment_position(engine: Engine, seed) -> None:
    job = seed("pilotage_assignment", reference="PA-1", port_name="Valletta")
    boarding = seed("pilot_boarding", pilotage_assignment=job["id"])
    _move(engine, "pilot_boarding", boarding, "launched", "alongside", "boarded")
    aborted = seed("pilot_boarding", pilotage_assignment=job["id"])
    _move(engine, "pilot_boarding", aborted, "aborted")
    delay = seed("pilotage_delay", pilotage_assignment=job["id"], delay_minutes=40, cause="fog")
    _move(engine, "pilotage_delay", delay, "investigating", "accepted")
    incident = seed(
        "pilot_incident_report",
        pilotage_assignment=job["id"],
        incident_kind="contact",
        damage_cents=75000,
    )
    _move(engine, "pilot_incident_report", incident, "reviewing", "escalated")
    p = svc.pilotage_assignment_position(engine, ACTOR, job["id"])
    assert (p["port_name"], p["boarded"], p["aborted_boardings"]) == ("Valletta", 1, 1)
    assert (p["boarding_bp"], p["accepted_delay_minutes"]) == (5000, 40)
    assert (p["open_incidents"], p["open_damage_cents"]) == (1, 75000)


def test_empty_repositioning_plan_position(engine: Engine, seed) -> None:
    plan = seed("empty_repositioning_plan", reference="ERP-1", container_count=4)
    box = seed("container", number="EQ-1", equipment_type="40gp")
    _move(engine, "container", box, "loaded")
    move = seed(
        "empty_container_move",
        empty_repositioning_plan=plan["id"],
        container=box["id"],
        equipment_kind="reefer",
        haulage_cents=45000,
    )
    _move(engine, "empty_container_move", move, "dispatched", "in_transit", "arrived")
    seed("empty_container_move", empty_repositioning_plan=plan["id"], equipment_kind="dry")
    slot = seed("repositioning_vessel_slot", empty_repositioning_plan=plan["id"], slot_count=3)
    _move(engine, "repositioning_vessel_slot", slot, "confirmed")
    p = svc.empty_repositioning_plan_position(engine, ACTOR, plan["id"])
    assert (p["planned_containers"], p["arrived_moves"], p["arrival_bp"]) == (4, 1, 2500)
    assert (p["arrived_haulage_cents"], p["committed_slots"]) == (45000, 3)
    assert p["containers_by_state"] == {"loaded": 1}


def test_pallet_pool_account_position(engine: Engine, seed) -> None:
    account = seed("pallet_pool_account", reference="PPA-1", pallet_kind="euro")
    issue = seed("pallet_issue", pallet_pool_account=account["id"], issued_count=100)
    _move(engine, "pallet_issue", issue, "issued", "in_transit", "delivered")
    returned = seed("pallet_return", pallet_pool_account=account["id"], returned_count=72)
    _move(engine, "pallet_return", returned, "collected", "inspected", "credited")
    loss = seed("pallet_loss_claim", pallet_pool_account=account["id"], lost_count=8)
    _move(engine, "pallet_loss_claim", loss, "investigating", "settled")
    hire = seed(
        "pallet_hire_invoice_line",
        pallet_pool_account=account["id"],
        pallet_count=100,
        hire_days=14,
        amount_cents=42000,
    )
    _move(engine, "pallet_hire_invoice_line", hire, "issued")
    p = svc.pallet_pool_account_position(engine, ACTOR, account["id"])
    assert (p["pallet_kind"], p["delivered_pallets"], p["credited_returns"]) == ("euro", 100, 72)
    assert (p["net_outstanding"], p["return_bp"]) == (28, 7200)
    assert (p["loss_pallets"], p["outstanding_hire_cents"]) == (8, 42000)


def test_hazmat_consignment_position(engine: Engine, seed) -> None:
    load = seed(
        "hazmat_consignment", reference="HZ-1", hazard_class="flammable", un_number="UN1203"
    )
    passed = seed(
        "hazmat_package_check",
        hazmat_consignment=load["id"],
        package_type="drum",
        package_count=40,
        defect_count=1,
    )
    _move(engine, "hazmat_package_check", passed, "inspected", "passed")
    failed = seed(
        "hazmat_package_check",
        hazmat_consignment=load["id"],
        package_type="box",
        package_count=10,
        defect_count=3,
    )
    _move(engine, "hazmat_package_check", failed, "inspected", "failed")
    acceptance = seed("dg_acceptance_check", hazmat_consignment=load["id"], discrepancy_count=2)
    _move(engine, "dg_acceptance_check", acceptance, "checked", "rejected")
    emergency = seed(
        "dg_emergency_response",
        hazmat_consignment=load["id"],
        incident_type="leak",
        cleanup_cents=85000,
    )
    _move(engine, "dg_emergency_response", emergency, "responding")
    p = svc.hazmat_consignment_position(engine, ACTOR, load["id"])
    assert (p["hazard_class"], p["pass_bp"]) == ("flammable", 5000)
    assert (p["decided_packages"], p["decided_defects"]) == (50, 4)
    assert (p["rejected_acceptances"], p["open_emergencies"]) == (1, 1)
    assert p["open_cleanup_cents"] == 85000


def test_transit_declaration_position(engine: Engine, seed) -> None:
    declaration = seed(
        "transit_declaration", reference="TD-9", procedure="t1", duty_at_risk_cents=2000000
    )
    guarantee = seed(
        "transit_guarantee", transit_declaration=declaration["id"], ceiling_cents=1500000
    )
    _move(engine, "transit_guarantee", guarantee, "issued")
    debt = seed("transit_debt_notice", transit_declaration=declaration["id"], duty_cents=400000)
    _move(engine, "transit_debt_notice", debt, "notified")
    discharge = seed(
        "transit_discharge_record",
        transit_declaration=declaration["id"],
        package_count=120,
        shortage_count=3,
    )
    _move(engine, "transit_discharge_record", discharge, "checked")
    p = svc.transit_declaration_position(engine, ACTOR, declaration["id"])
    assert (p["procedure"], p["duty_at_risk_cents"]) == ("t1", 2000000)
    assert (p["guarantee_ceiling_cents"], p["coverage_bp"]) == (1500000, 7500)
    assert (p["open_debt_duty_cents"], p["shortage_packages"]) == (400000, 3)


def test_ftz_admission_position(engine: Engine, seed) -> None:
    admission = seed("ftz_admission", reference="FTZ-1", zone_name="Jebel Ali", package_count=200)
    withdrawal = seed(
        "ftz_withdrawal_order",
        ftz_admission=admission["id"],
        destination="re_export",
        package_count=75,
        duty_cents=600000,
    )
    _move(engine, "ftz_withdrawal_order", withdrawal, "declared", "released", "exported")
    count = seed("ftz_inventory_count", ftz_admission=admission["id"], variance_packages=4)
    _move(engine, "ftz_inventory_count", count, "counting", "discrepancy")
    licence = seed("ftz_operator_licence", ftz_admission=admission["id"], expires_on="2027-11-30")
    _move(engine, "ftz_operator_licence", licence, "granted")
    p = svc.ftz_admission_position(engine, ACTOR, admission["id"])
    assert (p["zone_name"], p["admitted_packages"], p["exported_packages"]) == (
        "Jebel Ali",
        200,
        75,
    )
    assert (p["remaining_packages"], p["withdrawal_bp"]) == (125, 3750)
    assert (p["variance_packages"], p["earliest_licence_expiry_on"]) == (4, "2027-11-30")


def test_ballast_water_plan_position(engine: Engine, seed) -> None:
    plan = seed("ballast_water_plan", reference="BWP-1", method="d2_treatment")
    run = seed(
        "ballast_treatment_run", ballast_water_plan=plan["id"], system_type="uv", volume_cbm=3200
    )
    _move(engine, "ballast_treatment_run", run, "treating", "completed")
    failed = seed(
        "ballast_treatment_run", ballast_water_plan=plan["id"], system_type="ozone", volume_cbm=900
    )
    _move(engine, "ballast_treatment_run", failed, "treating", "failed")
    sample = seed("ballast_sampling_record", ballast_water_plan=plan["id"], organisms_per_cbm=4)
    _move(engine, "ballast_sampling_record", sample, "sampled", "analysed", "compliant")
    bad = seed("ballast_sampling_record", ballast_water_plan=plan["id"], organisms_per_cbm=40)
    _move(engine, "ballast_sampling_record", bad, "sampled", "analysed", "non_compliant")
    discharge = seed("ballast_discharge_log", ballast_water_plan=plan["id"], volume_cbm=3000)
    _move(engine, "ballast_discharge_log", discharge, "discharging", "completed")
    tank = seed(
        "ballast_tank_inspection",
        ballast_water_plan=plan["id"],
        coating_condition="poor",
        defect_count=3,
    )
    _move(engine, "ballast_tank_inspection", tank, "inspected", "defective")
    p = svc.ballast_water_plan_position(engine, ACTOR, plan["id"])
    assert (p["method"], p["completed_treatments"], p["failed_treatments"]) == (
        "d2_treatment",
        1,
        1,
    )
    assert (p["treated_volume_cbm"], p["compliance_bp"]) == (3200, 5000)
    assert (p["discharged_volume_cbm"], p["defective_tanks"]) == (3000, 1)


def test_crew_change_request_position(engine: Engine, seed) -> None:
    request = seed(
        "crew_change_request",
        reference="CCR-1",
        port_name="Singapore",
        joining_count=18,
        leaving_count=16,
    )
    visa = seed("crew_visa_application", crew_change_request=request["id"], visa_type="transit")
    _move(engine, "crew_visa_application", visa, "submitted", "granted")
    refused = seed("crew_visa_application", crew_change_request=request["id"], visa_type="work")
    _move(engine, "crew_visa_application", refused, "submitted", "refused")
    travel = seed(
        "crew_travel_order", crew_change_request=request["id"], mode="flight", passenger_count=9
    )
    _move(engine, "crew_travel_order", travel, "ticketed", "travelled")
    medical = seed("crew_medical_certificate", crew_change_request=request["id"])
    _move(engine, "crew_medical_certificate", medical, "examined", "fit")
    unfit = seed("crew_medical_certificate", crew_change_request=request["id"])
    _move(engine, "crew_medical_certificate", unfit, "examined", "unfit")
    sign_off = seed("crew_sign_off_record", crew_change_request=request["id"], balance_cents=125000)
    _move(engine, "crew_sign_off_record", sign_off, "cleared", "signed_off", "repatriated")
    p = svc.crew_change_request_position(engine, ACTOR, request["id"])
    assert (p["port_name"], p["joining_count"], p["visa_grant_bp"]) == ("Singapore", 18, 5000)
    assert (p["travelled_passengers"], p["fit_medicals"], p["unfit_medicals"]) == (9, 1, 1)
    assert p["repatriation_balance_cents"] == 125000


def test_defence_consignment_position(engine: Engine, seed) -> None:
    load = seed(
        "defence_consignment",
        reference="DC-1",
        cargo_category="vehicles",
        classification="restricted",
    )
    movement = seed("defence_movement_order", defence_consignment=load["id"], convoy_vehicles=6)
    _move(engine, "defence_movement_order", movement, "authorised", "executing", "completed")
    escort = seed(
        "defence_escort_plan",
        defence_consignment=load["id"],
        escort_level="military",
        personnel_count=12,
    )
    _move(engine, "defence_escort_plan", escort, "approved", "deployed")
    passed = seed("defence_packing_inspection", defence_consignment=load["id"], standard="mil_std")
    _move(engine, "defence_packing_inspection", passed, "inspected", "passed")
    failed = seed(
        "defence_packing_inspection", defence_consignment=load["id"], standard="commercial"
    )
    _move(engine, "defence_packing_inspection", failed, "inspected", "failed")
    route = seed("defence_route_clearance", defence_consignment=load["id"], route_kilometres=340)
    _move(engine, "defence_route_clearance", route, "assessed", "blocked")
    receipt = seed(
        "defence_delivery_receipt",
        defence_consignment=load["id"],
        received_units=22,
        shortage_units=2,
    )
    _move(engine, "defence_delivery_receipt", receipt, "received", "checked")
    p = svc.defence_consignment_position(engine, ACTOR, load["id"])
    assert (p["cargo_category"], p["classification"]) == ("vehicles", "restricted")
    assert (p["completed_movements"], p["escort_personnel"]) == (1, 12)
    assert (p["packing_pass_bp"], p["blocked_routes"], p["shortage_bp"]) == (5000, 1, 909)
