"""Marine2 analytics: exact aggregates over seeded rows."""

from __future__ import annotations

from conftest import ACTOR
from manifestline import analytics_marine2 as ana
from manifestline.engine import Engine


def _move(engine: Engine, entity: str, row: dict, *states: str) -> None:
    for state in states:
        engine.transition(ACTOR, entity, row["id"], state)


def test_offshore_supply_health(engine: Engine, seed) -> None:
    run = seed(
        "offshore_supply_run", reference="OSR-1", platform_name="Alpha", charter_cents=900000
    )
    seed("offshore_supply_run", reference="OSR-2", platform_name="Beta", charter_cents=100000)
    cargo = seed("platform_cargo_item", offshore_supply_run=run["id"], value_cents=340000)
    _move(engine, "platform_cargo_item", cargo, "loaded", "delivered")
    seed("platform_cargo_item", offshore_supply_run=run["id"], value_cents=60000)
    seed(
        "offshore_crew_transfer",
        offshore_supply_run=run["id"],
        passenger_count=12,
        transfer_kind="helicopter",
    )
    standby = seed(
        "platform_standby_charge",
        offshore_supply_run=run["id"],
        standby_hours=7,
        amount_cents=21000,
    )
    _move(engine, "platform_standby_charge", standby, "disputed")
    h = ana.offshore_supply_health(engine, ACTOR)
    assert h["runs_by_platform"] == {"Alpha": 1, "Beta": 1}
    assert (h["charter_cents"], h["delivery_bp"]) == (1000000, 5000)
    assert h["cargo_value_by_state"] == {"delivered": 340000, "manifested": 60000}
    assert h["passengers_by_transfer_kind"] == {"helicopter": 12}
    assert h["disputed_standby_cents"] == 21000


def test_towage_health(engine: Engine, seed) -> None:
    job = seed("towage_job", reference="TJ-1", tow_kind="harbour", bollard_pull_tonnes=85)
    seed("towage_job", reference="TJ-2", tow_kind="escort", bollard_pull_tonnes=120)
    delay = seed("towage_delay", towage_job=job["id"], delay_minutes=95, cause="weather")
    _move(engine, "towage_delay", delay, "investigating", "accepted")
    issued = seed("towage_invoice_line", towage_job=job["id"], amount_cents=120000)
    _move(engine, "towage_invoice_line", issued, "issued")
    paid = seed("towage_invoice_line", towage_job=job["id"], amount_cents=80000)
    _move(engine, "towage_invoice_line", paid, "issued", "paid")
    h = ana.towage_health(engine, ACTOR)
    assert h["jobs_by_tow_kind"] == {"escort": 1, "harbour": 1}
    assert (h["max_bollard_pull_tonnes"], h["accepted_delay_minutes"]) == (120, 95)
    assert h["delay_minutes_by_cause"] == {"weather": 95}
    assert h["invoice_cents_by_state"] == {"issued": 120000, "paid": 80000}
    assert h["collection_bp"] == 4000


def test_pilotage_health(engine: Engine, seed) -> None:
    job = seed("pilotage_assignment", reference="PA-1", port_name="Valletta", pilotage_cents=64000)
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
    h = ana.pilotage_health(engine, ACTOR)
    assert h["assignments_by_port"] == {"Valletta": 1}
    assert (h["pilotage_cents"], h["boarding_bp"]) == (64000, 5000)
    assert h["boardings_by_state"] == {"aborted": 1, "boarded": 1}
    assert (h["accepted_delay_minutes"], h["open_damage_cents"]) == (40, 75000)


def test_empty_repositioning_health(engine: Engine, seed) -> None:
    plan = seed(
        "empty_repositioning_plan", reference="ERP-1", container_count=4, reposition_cents=280000
    )
    move = seed(
        "empty_container_move",
        empty_repositioning_plan=plan["id"],
        equipment_kind="reefer",
        haulage_cents=45000,
    )
    _move(engine, "empty_container_move", move, "dispatched", "in_transit", "arrived")
    seed(
        "empty_container_move",
        empty_repositioning_plan=plan["id"],
        equipment_kind="dry",
        haulage_cents=30000,
    )
    slot = seed("repositioning_vessel_slot", empty_repositioning_plan=plan["id"], slot_count=3)
    _move(engine, "repositioning_vessel_slot", slot, "confirmed")
    forecast = seed(
        "container_deficit_forecast", empty_repositioning_plan=plan["id"], deficit_count=6
    )
    _move(engine, "container_deficit_forecast", forecast, "published")
    h = ana.empty_repositioning_health(engine, ACTOR)
    assert (h["planned_containers"], h["reposition_cents"]) == (4, 280000)
    assert h["moves_by_equipment"] == {"dry": 1, "reefer": 1}
    assert (h["arrival_bp"], h["committed_slots"], h["forecast_deficit"]) == (5000, 3, 6)
    assert h["haulage_cents_by_state"] == {"arrived": 45000, "planned": 30000}


def test_pallet_pooling_health(engine: Engine, seed) -> None:
    account = seed("pallet_pool_account", reference="PPA-1", pallet_kind="euro", balance_count=140)
    issue = seed("pallet_issue", pallet_pool_account=account["id"], issued_count=100)
    _move(engine, "pallet_issue", issue, "issued", "in_transit", "delivered")
    returned = seed("pallet_return", pallet_pool_account=account["id"], returned_count=72)
    _move(engine, "pallet_return", returned, "collected", "inspected", "credited")
    loss = seed(
        "pallet_loss_claim", pallet_pool_account=account["id"], lost_count=8, claim_cents=96000
    )
    _move(engine, "pallet_loss_claim", loss, "investigating", "settled")
    hire = seed(
        "pallet_hire_invoice_line",
        pallet_pool_account=account["id"],
        pallet_count=100,
        hire_days=14,
        amount_cents=42000,
    )
    _move(engine, "pallet_hire_invoice_line", hire, "issued")
    h = ana.pallet_pooling_health(engine, ACTOR)
    assert h["accounts_by_pallet_kind"] == {"euro": 1}
    assert (h["balance_count"], h["delivered_pallets"]) == (140, 100)
    assert (h["net_outstanding"], h["return_bp"]) == (28, 7200)
    assert (h["loss_claim_cents"], h["outstanding_hire_cents"]) == (96000, 42000)


def test_dangerous_goods_health(engine: Engine, seed) -> None:
    load = seed(
        "hazmat_consignment", hazard_class="flammable", net_mass_grams=800, freight_cents=2600
    )
    passed = seed(
        "hazmat_package_check", hazmat_consignment=load["id"], package_type="drum", defect_count=1
    )
    _move(engine, "hazmat_package_check", passed, "inspected", "passed")
    failed = seed(
        "hazmat_package_check", hazmat_consignment=load["id"], package_type="box", defect_count=3
    )
    _move(engine, "hazmat_package_check", failed, "inspected", "failed")
    emergency = seed(
        "dg_emergency_response",
        hazmat_consignment=load["id"],
        incident_type="leak",
        cleanup_cents=85000,
    )
    _move(engine, "dg_emergency_response", emergency, "responding")
    h = ana.dangerous_goods_health(engine, ACTOR)
    assert h["consignments_by_hazard_class"] == {"flammable": 1}
    assert (h["net_mass_grams"], h["freight_cents"], h["pass_bp"]) == (800, 2600, 5000)
    assert h["defects_by_package_type"] == {"box": 3, "drum": 1}
    assert h["open_cleanup_cents"] == 85000


def test_customs_transit_health(engine: Engine, seed) -> None:
    declaration = seed(
        "transit_declaration", reference="TD-9", procedure="t1", duty_at_risk_cents=2000000
    )
    guarantee = seed(
        "transit_guarantee", transit_declaration=declaration["id"], ceiling_cents=1500000
    )
    _move(engine, "transit_guarantee", guarantee, "issued")
    deviation = seed(
        "transit_route_deviation",
        transit_declaration=declaration["id"],
        deviation_type="route_change",
        fine_cents=30000,
    )
    _move(engine, "transit_route_deviation", deviation, "explained", "penalised")
    debt = seed(
        "transit_debt_notice",
        transit_declaration=declaration["id"],
        duty_cents=400000,
        interest_cents=12000,
    )
    _move(engine, "transit_debt_notice", debt, "notified")
    h = ana.customs_transit_health(engine, ACTOR)
    assert h["declarations_by_procedure"] == {"t1": 1}
    assert (h["duty_at_risk_cents"], h["coverage_bp"]) == (2000000, 7500)
    assert h["fine_cents_by_deviation_type"] == {"route_change": 30000}
    assert (h["open_debt_duty_cents"], h["open_debt_interest_cents"]) == (400000, 12000)


def test_free_trade_zone_health(engine: Engine, seed) -> None:
    admission = seed(
        "ftz_admission",
        reference="FTZ-1",
        zone_name="Jebel Ali",
        package_count=200,
        customs_value_cents=9000000,
    )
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
    h = ana.free_trade_zone_health(engine, ACTOR)
    assert h["admissions_by_zone"] == {"Jebel Ali": 1}
    assert (h["stored_packages"], h["customs_value_cents"]) == (200, 9000000)
    assert (h["exported_packages"], h["export_duty_cents"]) == (75, 600000)
    assert h["exports_by_destination"] == {"re_export": 75}
    assert h["variance_packages"] == 4


def test_ballast_water_health(engine: Engine, seed) -> None:
    plan = seed("ballast_water_plan", reference="BWP-1", method="d2_treatment", capacity_cbm=5000)
    _move(engine, "ballast_water_plan", plan, "approved", "in_force")
    run = seed(
        "ballast_treatment_run",
        ballast_water_plan=plan["id"],
        system_type="uv",
        volume_cbm=3200,
        treatment_cents=96000,
    )
    _move(engine, "ballast_treatment_run", run, "treating", "completed")
    sample = seed("ballast_sampling_record", ballast_water_plan=plan["id"], organisms_per_cbm=4)
    _move(engine, "ballast_sampling_record", sample, "sampled", "analysed", "compliant")
    bad = seed("ballast_sampling_record", ballast_water_plan=plan["id"], organisms_per_cbm=40)
    _move(engine, "ballast_sampling_record", bad, "sampled", "analysed", "non_compliant")
    h = ana.ballast_water_health(engine, ACTOR)
    assert h["plans_by_method"] == {"d2_treatment": 1}
    assert (h["capacity_cbm"], h["treated_volume_cbm"]) == (5000, 3200)
    assert h["volume_by_system_type"] == {"uv": 3200}
    assert (h["treatment_cents"], h["compliance_bp"]) == (96000, 5000)


def test_crew_change_health(engine: Engine, seed) -> None:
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
        "crew_travel_order",
        crew_change_request=request["id"],
        mode="flight",
        passenger_count=9,
        fare_cents=720000,
    )
    _move(engine, "crew_travel_order", travel, "ticketed", "travelled")
    h = ana.crew_change_health(engine, ACTOR)
    assert h["requests_by_port"] == {"Singapore": 1}
    assert (h["joining_count"], h["leaving_count"], h["visa_grant_bp"]) == (18, 16, 5000)
    assert h["visas_by_state"] == {"granted": 1, "refused": 1}
    assert (h["travelled_passengers"], h["fare_by_mode"]) == (9, {"flight": 720000})


def test_defence_freight_health(engine: Engine, seed) -> None:
    load = seed(
        "defence_consignment", cargo_category="vehicles", unit_count=24, freight_cents=1500000
    )
    passed = seed(
        "defence_packing_inspection",
        defence_consignment=load["id"],
        standard="mil_std",
        defect_count=1,
    )
    _move(engine, "defence_packing_inspection", passed, "inspected", "passed")
    failed = seed(
        "defence_packing_inspection",
        defence_consignment=load["id"],
        standard="commercial",
        defect_count=4,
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
    h = ana.defence_freight_health(engine, ACTOR)
    assert h["consignments_by_category"] == {"vehicles": 1}
    assert (h["unit_count"], h["freight_cents"], h["packing_pass_bp"]) == (24, 1500000, 5000)
    assert h["defects_by_standard"] == {"commercial": 4, "mil_std": 1}
    assert h["routes_by_state"] == {"blocked": 1}
    assert (h["received_units"], h["shortage_bp"]) == (22, 909)
