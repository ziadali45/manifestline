"""Marine analytics: exact aggregates over seeded marine rows."""

from __future__ import annotations

from conftest import ACTOR
from manifestline import analytics_marine
from manifestline.engine import Engine
from marine_seeds import (
    agency_port_call,
    barge_hold_survey,
    barge_voyage,
    bunker_delivery,
    bunker_quantity_survey,
    canal_toll_assessment,
    crew_change_order,
    disbursement_account,
    ferry_delay_notice,
    ferry_sailing,
    fuel_quality_claim,
    husbandry_service,
    intermodal_journey,
    intermodal_unit_check,
    lock_transit,
    mode_transfer_event,
    pollution_containment,
    port_clearance_filing,
    port_rotation_call,
    river_gauge_reading,
    salvage_award_assessment,
    salvage_case,
    salvage_security,
    salvage_tug_deployment,
    short_sea_connection,
    short_sea_manifest,
    short_sea_sailing,
    short_sea_slot,
    sludge_removal_order,
    vehicle_deck_booking,
)


def test_inland_waterway_health(engine: Engine, seed) -> None:
    voyage = barge_voyage(engine, seed, (), "BV-1", "Rhine", 900, 450000)
    barge_voyage(engine, seed, ("loading",), "BV-2", "Danube", 600, 300000)
    barge_voyage(engine, seed, ("cancelled",), "BV-3", "Rhine", 999, 999)
    lock_transit(engine, seed, ("queued", "transiting", "cleared"), voyage["id"], "LT-1", 40, 12000)
    lock_transit(engine, seed, ("missed",), voyage["id"], "LT-2", 25, 9000)
    canal_toll_assessment(engine, seed, ("confirmed", "paid"), voyage["id"], "CT-1", 30000)
    canal_toll_assessment(engine, seed, ("disputed",), voyage["id"], "CT-2", 7000)
    barge_hold_survey(engine, seed, ("failed",), voyage["id"], "BHS-1")
    river_gauge_reading(engine, seed, ("restricted",), voyage["id"], "RG-1")
    health = analytics_marine.inland_waterway_health(engine, ACTOR)
    assert health["voyages_by_waterway"] == {"Rhine": 2, "Danube": 1}
    assert health["voyages_by_state"] == {"planned": 1, "loading": 1, "cancelled": 1}
    assert health["cargo_tonnes"] == 1500
    assert health["freight_cents"] == 750000
    assert health["lock_clearance_bp"] == 5000
    assert health["lock_waiting_minutes"] == 65
    assert health["lock_fees_cents"] == 21000
    assert health["toll_cents_by_state"] == {"paid": 30000, "disputed": 7000}
    assert health["failed_hold_surveys"] == 1
    assert health["restricted_gauges"] == 1


def test_short_sea_network_health(engine: Engine, seed) -> None:
    sailing = short_sea_sailing(engine, seed, (), "SS-1", "Rotterdam-Hull", 200, 800000)
    short_sea_sailing(engine, seed, ("cancelled",), "SS-2", "Dublin-Liverpool", 100, 400000)
    short_sea_slot(engine, seed, ("confirmed", "loaded"), sailing["id"], "SL-1", 120)
    short_sea_slot(engine, seed, ("confirmed", "rolled"), sailing["id"], "SL-2", 30)
    short_sea_manifest(engine, seed, ("filed", "accepted"), sailing["id"], "SM-1", "export")
    short_sea_manifest(engine, seed, ("filed", "rejected"), sailing["id"], "SM-2", "import")
    short_sea_connection(engine, seed, ("protected", "missed"), sailing["id"], "SC-1", 15000)
    port_rotation_call(engine, seed, ("skipped",), sailing["id"], "PR-1")
    health = analytics_marine.short_sea_network_health(engine, ACTOR)
    assert health["sailings_by_state"] == {"scheduled": 1, "cancelled": 1}
    assert health["sailings_by_route"] == {"Rotterdam-Hull": 1, "Dublin-Liverpool": 1}
    assert health["teu_capacity"] == 200
    assert health["freight_cents"] == 800000
    assert health["loaded_teu"] == 120
    assert health["slot_utilisation_bp"] == 6000
    assert health["rolled_slots"] == 1
    assert health["manifests_by_type"] == {"export": 1, "import": 1}
    assert health["rejected_manifests"] == 1
    assert health["missed_connection_penalty_cents"] == 15000
    assert health["skipped_port_calls"] == 1


def test_ferry_network_health(engine: Engine, seed) -> None:
    sailing = ferry_sailing(engine, seed, (), "FY-1", "Holyhead-Dublin", 1000, 600000)
    ferry_sailing(engine, seed, ("cancelled",), "FY-2", "Dover-Calais", 500, 300000)
    vehicle_deck_booking(
        engine, seed, ("checked_in", "boarded"), sailing["id"], "VD-1", "truck", 400, 90000
    )
    vehicle_deck_booking(engine, seed, ("no_show",), sailing["id"], "VD-2", "car", 50, 5000)
    ferry_delay_notice(
        engine, seed, ("acknowledged", "settled"), sailing["id"], "FD-1", "weather", 45, 20000
    )
    seed(
        "ferry_delay_notice",
        ferry_sailing=sailing["id"],
        code="FD-2",
        cause="technical",
        delay_minutes=15,
        compensation_cents=7777,
    )
    health = analytics_marine.ferry_network_health(engine, ACTOR)
    assert health["sailings_by_route"] == {"Holyhead-Dublin": 1, "Dover-Calais": 1}
    assert health["lane_metres"] == 1000
    assert health["aboard_lane_metres"] == 400
    assert health["deck_utilisation_bp"] == 4000
    assert health["aboard_fare_cents"] == 90000
    assert health["bookings_by_vehicle_type"] == {"truck": 1, "car": 1}
    assert health["no_shows"] == 1
    assert health["no_show_rate_bp"] == 5000
    assert health["delay_minutes_by_cause"] == {"weather": 45, "technical": 15}
    assert health["settled_compensation_cents"] == 20000


def test_intermodal_network_health(engine: Engine, seed) -> None:
    journey = intermodal_journey(engine, seed, (), "IJ-1", None, 350000)
    intermodal_journey(engine, seed, ("cancelled",), "IJ-2", None, 999999)
    mode_transfer_event(
        engine, seed, ("lifting", "transferred"), journey["id"], "MT-1", "rail", "road"
    )
    mode_transfer_event(engine, seed, ("delayed",), journey["id"], "MT-2", "barge", "rail")
    seed(
        "terminal_dwell_record",
        intermodal_journey=journey["id"],
        code="TD-1",
        dwell_hours=50,
        free_hours=24,
        storage_cents=18000,
    )
    intermodal_unit_check(engine, seed, ("passed",), journey["id"], "UC-1", "seal")
    intermodal_unit_check(engine, seed, ("failed",), journey["id"], "UC-2", "damage")
    seed(
        "modal_delay_claim",
        intermodal_journey=journey["id"],
        code="MC-1",
        responsible_mode="rail",
        claimed_cents=25000,
    )
    seed(
        "modal_delay_claim",
        intermodal_journey=journey["id"],
        code="MC-2",
        responsible_mode="terminal",
        claimed_cents=5000,
    )
    health = analytics_marine.intermodal_network_health(engine, ACTOR)
    assert health["journeys_by_state"] == {"planned": 1, "cancelled": 1}
    assert health["freight_cents"] == 350000
    assert health["transfers_by_from_mode"] == {"rail": 1, "barge": 1}
    assert health["transfers_by_to_mode"] == {"road": 1, "rail": 1}
    assert health["delayed_transfers"] == 1
    assert health["excess_dwell_hours"] == 26
    assert health["storage_cents"] == 18000
    assert health["failed_unit_checks"] == 1
    assert health["unit_check_pass_rate_bp"] == 5000
    assert health["claimed_cents_by_mode"] == {"rail": 25000, "terminal": 5000}


def test_ship_agency_health(engine: Engine, seed) -> None:
    call = agency_port_call(engine, seed, (), "AP-1", None, "Rotterdam", 75000, 22)
    agency_port_call(engine, seed, ("pre_arrival", "berthed"), "AP-2", None, "Hamburg", 60000, 18)
    agency_port_call(engine, seed, ("cancelled",), "AP-3", None, "Rotterdam", 999, 99)
    disbursement_account(
        engine, seed, ("submitted", "approved"), call["id"], "DA-1", 200000, 215000
    )
    disbursement_account(engine, seed, ("submitted", "queried"), call["id"], "DA-2", 111, 222)
    crew_change_order(engine, seed, ("arranged", "completed"), call["id"], "CC-1", 6, 4)
    husbandry_service(
        engine, seed, ("delivered", "invoiced"), call["id"], "HS-1", "provisions", 18000
    )
    seed(
        "husbandry_service",
        agency_port_call=call["id"],
        code="HS-2",
        service_type="repairs",
        cost_cents=12000,
    )
    port_clearance_filing(engine, seed, ("filed", "rejected"), call["id"], "PC-1", "health")
    health = analytics_marine.ship_agency_health(engine, ACTOR)
    assert health["calls_by_port"] == {"Rotterdam": 2, "Hamburg": 1}
    assert health["calls_by_state"] == {"nominated": 1, "berthed": 1, "cancelled": 1}
    assert health["agency_fee_cents"] == 135000
    assert health["crew_count"] == 40
    assert health["disbursement_variance_cents"] == 15000
    assert health["final_disbursement_cents"] == 215000
    assert health["queried_disbursements"] == 1
    assert health["net_crew_change"] == 2
    assert health["husbandry_cost_by_service_type"] == {"provisions": 18000, "repairs": 12000}
    assert health["rejected_clearances"] == 1


def test_bunkering_health(engine: Engine, seed) -> None:
    delivery = bunker_delivery(engine, seed, (), "BD-1", "vlsfo", 500, 26000000)
    bunker_delivery(engine, seed, ("confirmed",), "BD-2", "mgo", 200, 12000000)
    bunker_delivery(engine, seed, ("cancelled",), "BD-3", "vlsfo", 999, 999)
    bunker_quantity_survey(engine, seed, ("measured", "reported"), delivery["id"], "BQ-1", 680, 7)
    bunker_quantity_survey(
        engine, seed, ("measured", "reported", "disputed"), delivery["id"], "BQ-2", 1, 99
    )
    seed(
        "fuel_quality_claim",
        bunker_delivery=delivery["id"],
        code="FQ-1",
        claim_type="off_spec",
        claimed_cents=40000,
    )
    fuel_quality_claim(
        engine,
        seed,
        ("investigating", "accepted", "settled"),
        delivery["id"],
        "FQ-2",
        "density",
        999,
    )
    seed("fuel_sample_record", bunker_delivery=delivery["id"], code="FS-1", sulphur_bp=450)
    seed("fuel_sample_record", bunker_delivery=delivery["id"], code="FS-2", sulphur_bp=480)
    sludge_removal_order(engine, seed, ("scheduled", "removed"), delivery["id"], "SR-1", 12)
    health = analytics_marine.bunkering_health(engine, ACTOR)
    assert health["deliveries_by_fuel_grade"] == {"vlsfo": 2, "mgo": 1}
    assert health["deliveries_by_state"] == {"nominated": 1, "confirmed": 1, "cancelled": 1}
    assert health["quantity_tonnes"] == 700
    assert health["total_cents"] == 38000000
    assert health["measured_tonnes"] == 680
    assert health["variance_tonnes"] == 7
    assert health["variance_bp"] == 100
    assert health["disputed_surveys"] == 1
    assert health["open_claimed_cents"] == 40000
    assert health["fuel_samples"] == 2
    assert health["max_sulphur_bp"] == 480
    assert health["sludge_tonnes_removed"] == 12


def test_marine_salvage_health(engine: Engine, seed) -> None:
    case = salvage_case(engine, seed, (), "SV-1", "grounding", 10000000)
    salvage_case(engine, seed, ("contracted", "mobilised"), "SV-2", "collision", 4000000)
    salvage_case(engine, seed, ("cancelled",), "SV-3", "grounding", 999)
    salvage_tug_deployment(engine, seed, ("sailing", "on_station"), case["id"], "TG-1", 120, 450000)
    salvage_tug_deployment(engine, seed, ("sailing",), case["id"], "TG-2", 99, 999)
    salvage_security(
        engine, seed, ("posted", "verified"), case["id"], "SEC-1", "bank_guarantee", 2000000
    )
    salvage_security(engine, seed, ("posted",), case["id"], "SEC-2", "cash_deposit", 500000)
    seed(
        "salvage_security",
        salvage_case=case["id"],
        reference="SEC-3",
        security_kind="club_letter",
        amount_cents=999,
    )
    salvage_award_assessment(
        engine, seed, ("heard", "awarded"), case["id"], "SA-1", 1800000, 1350000
    )
    pollution_containment(engine, seed, ("booming",), case["id"], "POL-1", 4000000, 60000)
    pollution_containment(
        engine, seed, ("booming", "skimming", "stood_down"), case["id"], "POL-2", 999, 999
    )
    health = analytics_marine.marine_salvage_health(engine, ACTOR)
    assert health["cases_by_casualty_kind"] == {"grounding": 2, "collision": 1}
    assert health["cases_by_state"] == {"reported": 1, "mobilised": 1, "cancelled": 1}
    assert health["salved_value_cents"] == 14000000
    assert health["tugs_on_station"] == 1
    assert health["on_station_day_rate_cents"] == 450000
    assert health["on_station_bollard_pull_tonnes"] == 120
    assert health["security_cents_by_kind"] == {"bank_guarantee": 2000000, "cash_deposit": 500000}
    assert health["award_recovery_bp"] == 7500
    assert health["award_granted_cents"] == 1350000
    assert health["recovered_grams"] == 4000000
    assert health["containment_cost_cents"] == 60000
