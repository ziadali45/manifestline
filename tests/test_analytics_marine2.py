"""Marine2 analytics: exact aggregates over seeded rows."""

from __future__ import annotations

import marine_seeds as seeds
from conftest import ACTOR
from manifestline import analytics_marine2 as ana
from manifestline.engine import Engine


def test_offshore_supply_health(engine: Engine, seed) -> None:
    run = seeds.offshore_supply_run(engine, seed, (), "OSR-1", "Alpha", 900000)
    seed("offshore_supply_run", reference="OSR-2", platform_name="Beta", charter_cents=100000)
    seeds.platform_cargo_item(engine, seed, ("loaded", "delivered"), run["id"], None, 340000)
    seed("platform_cargo_item", offshore_supply_run=run["id"], value_cents=60000)
    seed(
        "offshore_crew_transfer",
        offshore_supply_run=run["id"],
        passenger_count=12,
        transfer_kind="helicopter",
    )
    seeds.platform_standby_charge(engine, seed, ("disputed",), run["id"], 7, 21000)
    h = ana.offshore_supply_health(engine, ACTOR)
    assert h["runs_by_platform"] == {"Alpha": 1, "Beta": 1}
    assert (h["charter_cents"], h["delivery_bp"]) == (1000000, 5000)
    assert h["cargo_value_by_state"] == {"delivered": 340000, "manifested": 60000}
    assert h["passengers_by_transfer_kind"] == {"helicopter": 12}
    assert h["disputed_standby_cents"] == 21000


def test_towage_health(engine: Engine, seed) -> None:
    job = seeds.towage_job(engine, seed, (), "TJ-1", "harbour", 85)
    seed("towage_job", reference="TJ-2", tow_kind="escort", bollard_pull_tonnes=120)
    seeds.towage_delay(engine, seed, ("investigating", "accepted"), job["id"], 95, "weather")
    seeds.towage_invoice_line(engine, seed, ("issued",), job["id"], 120000)
    seeds.towage_invoice_line(engine, seed, ("issued", "paid"), job["id"], 80000)
    h = ana.towage_health(engine, ACTOR)
    assert h["jobs_by_tow_kind"] == {"escort": 1, "harbour": 1}
    assert (h["max_bollard_pull_tonnes"], h["accepted_delay_minutes"]) == (120, 95)
    assert h["delay_minutes_by_cause"] == {"weather": 95}
    assert h["invoice_cents_by_state"] == {"issued": 120000, "paid": 80000}
    assert h["collection_bp"] == 4000


def test_pilotage_health(engine: Engine, seed) -> None:
    job = seeds.pilotage_assignment(engine, seed, (), "PA-1", "Valletta", 64000)
    seeds.pilot_boarding(engine, seed, ("launched", "alongside", "boarded"), job["id"])
    seeds.pilot_boarding(engine, seed, ("aborted",), job["id"])
    seeds.pilotage_delay(engine, seed, ("investigating", "accepted"), job["id"], 40, "fog")
    seeds.pilot_incident_report(
        engine, seed, ("reviewing", "escalated"), job["id"], "contact", 75000
    )
    h = ana.pilotage_health(engine, ACTOR)
    assert h["assignments_by_port"] == {"Valletta": 1}
    assert (h["pilotage_cents"], h["boarding_bp"]) == (64000, 5000)
    assert h["boardings_by_state"] == {"aborted": 1, "boarded": 1}
    assert (h["accepted_delay_minutes"], h["open_damage_cents"]) == (40, 75000)


def test_empty_repositioning_health(engine: Engine, seed) -> None:
    plan = seeds.empty_repositioning_plan(engine, seed, (), "ERP-1", 4, 280000)
    seeds.empty_container_move(
        engine, seed, ("dispatched", "in_transit", "arrived"), plan["id"], None, "reefer", 45000
    )
    seed(
        "empty_container_move",
        empty_repositioning_plan=plan["id"],
        equipment_kind="dry",
        haulage_cents=30000,
    )
    seeds.repositioning_vessel_slot(engine, seed, ("confirmed",), plan["id"], 3)
    seeds.container_deficit_forecast(engine, seed, ("published",), plan["id"], 6)
    h = ana.empty_repositioning_health(engine, ACTOR)
    assert (h["planned_containers"], h["reposition_cents"]) == (4, 280000)
    assert h["moves_by_equipment"] == {"dry": 1, "reefer": 1}
    assert (h["arrival_bp"], h["committed_slots"], h["forecast_deficit"]) == (5000, 3, 6)
    assert h["haulage_cents_by_state"] == {"arrived": 45000, "planned": 30000}


def test_pallet_pooling_health(engine: Engine, seed) -> None:
    account = seeds.pallet_pool_account(engine, seed, (), "PPA-1", "euro", 140)
    seeds.pallet_issue(engine, seed, ("issued", "in_transit", "delivered"), account["id"], 100)
    seeds.pallet_return(engine, seed, ("collected", "inspected", "credited"), account["id"], 72)
    seeds.pallet_loss_claim(engine, seed, ("investigating", "settled"), account["id"], 8, 96000)
    seeds.pallet_hire_invoice_line(engine, seed, ("issued",), account["id"], 100, 14, 42000)
    h = ana.pallet_pooling_health(engine, ACTOR)
    assert h["accounts_by_pallet_kind"] == {"euro": 1}
    assert (h["balance_count"], h["delivered_pallets"]) == (140, 100)
    assert (h["net_outstanding"], h["return_bp"]) == (28, 7200)
    assert (h["loss_claim_cents"], h["outstanding_hire_cents"]) == (96000, 42000)


def test_dangerous_goods_health(engine: Engine, seed) -> None:
    load = seeds.hazmat_consignment(engine, seed, (), None, "flammable", None, 800, 2600)
    seeds.hazmat_package_check(engine, seed, ("inspected", "passed"), load["id"], "drum", None, 1)
    seeds.hazmat_package_check(engine, seed, ("inspected", "failed"), load["id"], "box", None, 3)
    seeds.dg_emergency_response(engine, seed, ("responding",), load["id"], "leak", 85000)
    h = ana.dangerous_goods_health(engine, ACTOR)
    assert h["consignments_by_hazard_class"] == {"flammable": 1}
    assert (h["net_mass_grams"], h["freight_cents"], h["pass_bp"]) == (800, 2600, 5000)
    assert h["defects_by_package_type"] == {"box": 3, "drum": 1}
    assert h["open_cleanup_cents"] == 85000


def test_customs_transit_health(engine: Engine, seed) -> None:
    declaration = seeds.transit_declaration(engine, seed, (), "TD-9", "t1", 2000000)
    seeds.transit_guarantee(engine, seed, ("issued",), declaration["id"], 1500000)
    seeds.transit_route_deviation(
        engine, seed, ("explained", "penalised"), declaration["id"], "route_change", 30000
    )
    seeds.transit_debt_notice(engine, seed, ("notified",), declaration["id"], 400000, 12000)
    h = ana.customs_transit_health(engine, ACTOR)
    assert h["declarations_by_procedure"] == {"t1": 1}
    assert (h["duty_at_risk_cents"], h["coverage_bp"]) == (2000000, 7500)
    assert h["fine_cents_by_deviation_type"] == {"route_change": 30000}
    assert (h["open_debt_duty_cents"], h["open_debt_interest_cents"]) == (400000, 12000)


def test_free_trade_zone_health(engine: Engine, seed) -> None:
    admission = seeds.ftz_admission(engine, seed, (), "FTZ-1", "Jebel Ali", 200, 9000000)
    seeds.ftz_withdrawal_order(
        engine, seed, ("declared", "released", "exported"), admission["id"], "re_export", 75, 600000
    )
    seeds.ftz_inventory_count(engine, seed, ("counting", "discrepancy"), admission["id"], 4)
    h = ana.free_trade_zone_health(engine, ACTOR)
    assert h["admissions_by_zone"] == {"Jebel Ali": 1}
    assert (h["stored_packages"], h["customs_value_cents"]) == (200, 9000000)
    assert (h["exported_packages"], h["export_duty_cents"]) == (75, 600000)
    assert h["exports_by_destination"] == {"re_export": 75}
    assert h["variance_packages"] == 4


def test_ballast_water_health(engine: Engine, seed) -> None:
    plan = seeds.ballast_water_plan(
        engine, seed, ("approved", "in_force"), "BWP-1", "d2_treatment", 5000
    )
    seeds.ballast_treatment_run(
        engine, seed, ("treating", "completed"), plan["id"], "uv", 3200, 96000
    )
    seeds.ballast_sampling_record(engine, seed, ("sampled", "analysed", "compliant"), plan["id"], 4)
    seeds.ballast_sampling_record(
        engine, seed, ("sampled", "analysed", "non_compliant"), plan["id"], 40
    )
    h = ana.ballast_water_health(engine, ACTOR)
    assert h["plans_by_method"] == {"d2_treatment": 1}
    assert (h["capacity_cbm"], h["treated_volume_cbm"]) == (5000, 3200)
    assert h["volume_by_system_type"] == {"uv": 3200}
    assert (h["treatment_cents"], h["compliance_bp"]) == (96000, 5000)


def test_crew_change_health(engine: Engine, seed) -> None:
    request = seeds.crew_change_request(engine, seed, (), "CCR-1", "Singapore", 18, 16)
    seeds.crew_visa_application(engine, seed, ("submitted", "granted"), request["id"], "transit")
    seeds.crew_visa_application(engine, seed, ("submitted", "refused"), request["id"], "work")
    seeds.crew_travel_order(
        engine, seed, ("ticketed", "travelled"), request["id"], "flight", 9, 720000
    )
    h = ana.crew_change_health(engine, ACTOR)
    assert h["requests_by_port"] == {"Singapore": 1}
    assert (h["joining_count"], h["leaving_count"], h["visa_grant_bp"]) == (18, 16, 5000)
    assert h["visas_by_state"] == {"granted": 1, "refused": 1}
    assert (h["travelled_passengers"], h["fare_by_mode"]) == (9, {"flight": 720000})


def test_defence_freight_health(engine: Engine, seed) -> None:
    load = seeds.defence_consignment(engine, seed, (), None, "vehicles", None, 24, 1500000)
    seeds.defence_packing_inspection(
        engine, seed, ("inspected", "passed"), load["id"], "mil_std", 1
    )
    seeds.defence_packing_inspection(
        engine, seed, ("inspected", "failed"), load["id"], "commercial", 4
    )
    seeds.defence_route_clearance(engine, seed, ("assessed", "blocked"), load["id"], 340)
    seeds.defence_delivery_receipt(engine, seed, ("received", "checked"), load["id"], 22, 2)
    h = ana.defence_freight_health(engine, ACTOR)
    assert h["consignments_by_category"] == {"vehicles": 1}
    assert (h["unit_count"], h["freight_cents"], h["packing_pass_bp"]) == (24, 1500000, 5000)
    assert h["defects_by_standard"] == {"commercial": 4, "mil_std": 1}
    assert h["routes_by_state"] == {"blocked": 1}
    assert (h["received_units"], h["shortage_bp"]) == (22, 909)
