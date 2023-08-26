"""Marine position services: exact cross-record outcomes."""

from __future__ import annotations

from conftest import ACTOR
from manifestline import services_marine
from manifestline.engine import Engine
from marine_seeds import (
    advance_funding_request,
    agency_port_call,
    barge_hold_survey,
    barge_voyage,
    bunker_delivery,
    bunker_quantity_survey,
    cabotage_permit,
    canal_toll_assessment,
    casualty_cargo_discharge,
    crew_change_order,
    disbursement_account,
    ferry_delay_notice,
    ferry_port_dues,
    ferry_sailing,
    fuel_quality_claim,
    husbandry_service,
    intermodal_capacity_reservation,
    intermodal_journey,
    intermodal_unit_check,
    lock_transit,
    modal_delay_claim,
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
    unaccompanied_trailer,
    vehicle_deck_booking,
)


def test_barge_voyage_position(engine: Engine, seed) -> None:
    voyage = barge_voyage(engine, seed, (), "BV-1", "Rhine", 900, 450000)
    lock_transit(engine, seed, ("queued", "transiting", "cleared"), voyage["id"], "LT-1", 40, 12000)
    lock_transit(engine, seed, ("missed",), voyage["id"], "LT-2", 25, 9000)
    canal_toll_assessment(engine, seed, ("confirmed", "paid"), voyage["id"], "CT-1", 30000)
    canal_toll_assessment(engine, seed, ("disputed",), voyage["id"], "CT-2", 7000)
    barge_hold_survey(engine, seed, ("failed",), voyage["id"], "BHS-1")
    river_gauge_reading(engine, seed, ("restricted",), voyage["id"], "RG-1", 5500)
    river_gauge_reading(engine, seed, ("reviewed",), voyage["id"], "RG-2", 9999)
    position = services_marine.barge_voyage_position(engine, ACTOR, voyage["id"])
    assert position["waterway"] == "Rhine"
    assert position["lock_transits"] == 2
    assert position["cleared_locks"] == 1
    assert position["missed_locks"] == 1
    assert position["lock_clearance_bp"] == 5000
    assert position["lock_waiting_minutes"] == 65
    assert position["lock_fees_cents"] == 21000
    assert position["paid_tolls_cents"] == 30000
    assert position["disputed_tolls"] == 1
    assert position["failed_hold_surveys"] == 1
    assert position["restricted_gauges"] == 1
    assert position["low_water_surcharge_cents"] == 5500


def test_short_sea_sailing_position(engine: Engine, seed) -> None:
    sailing = short_sea_sailing(engine, seed, (), "SS-1", "Rotterdam-Hull", 200, 800000)
    short_sea_slot(engine, seed, ("confirmed", "loaded"), sailing["id"], "SL-1", 120)
    short_sea_slot(engine, seed, ("confirmed", "rolled"), sailing["id"], "SL-2", 30)
    seed("short_sea_slot", short_sea_sailing=sailing["id"], code="SL-3", teu_count=10)
    short_sea_manifest(
        engine, seed, ("filed", "accepted"), sailing["id"], "SM-1", "export", 14, 2500000
    )
    short_sea_manifest(engine, seed, ("filed", "rejected"), sailing["id"], "SM-2", "import")
    cabotage_permit(engine, seed, ("under_review", "granted"), sailing["id"], "CP-1")
    cabotage_permit(engine, seed, ("under_review", "refused"), sailing["id"], "CP-2")
    short_sea_connection(engine, seed, ("protected", "missed"), sailing["id"], "SC-1", 15000)
    short_sea_connection(engine, seed, ("protected", "connected"), sailing["id"], "SC-2", 8888)
    port_rotation_call(engine, seed, ("skipped",), sailing["id"], "PR-1")
    position = services_marine.short_sea_sailing_position(engine, ACTOR, sailing["id"])
    assert position["slots"] == 3
    assert position["loaded_teu"] == 120
    assert position["rolled_slots"] == 1
    assert position["slot_utilisation_bp"] == 6000
    assert position["accepted_manifest_lines"] == 14
    assert position["accepted_gross_grams"] == 2500000
    assert position["rejected_manifests"] == 1
    assert position["granted_cabotage_permits"] == 1
    assert position["refused_cabotage_permits"] == 1
    assert position["missed_connections"] == 1
    assert position["missed_connection_penalty_cents"] == 15000
    assert position["skipped_port_calls"] == 1


def test_ferry_sailing_position(engine: Engine, seed) -> None:
    sailing = ferry_sailing(engine, seed, (), "FY-1", "Holyhead-Dublin", 1000, 600000)
    vehicle_deck_booking(
        engine, seed, ("checked_in", "boarded"), sailing["id"], "VD-1", "truck", 400, 90000
    )
    vehicle_deck_booking(
        engine,
        seed,
        ("checked_in", "boarded", "landed"),
        sailing["id"],
        "VD-2",
        "trailer",
        300,
        70000,
    )
    vehicle_deck_booking(engine, seed, ("no_show",), sailing["id"], "VD-3", "car", 50, 5000)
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
    ferry_port_dues(engine, seed, ("confirmed", "paid"), sailing["id"], "FPD-1", 50000, 5000)
    unaccompanied_trailer(engine, seed, ("stored",), sailing["id"], "UT-1")
    position = services_marine.ferry_sailing_position(engine, ACTOR, sailing["id"])
    assert position["deck_bookings"] == 3
    assert position["bookings_by_vehicle_type"] == {"truck": 1, "trailer": 1, "car": 1}
    assert position["no_shows"] == 1
    assert position["aboard_lane_metres"] == 700
    assert position["aboard_fare_cents"] == 160000
    assert position["deck_utilisation_bp"] == 7000
    assert position["delay_minutes"] == 60
    assert position["settled_compensation_cents"] == 20000
    assert position["net_paid_dues_cents"] == 45000
    assert position["stored_trailers"] == 1


def test_intermodal_journey_position(engine: Engine, seed) -> None:
    journey = intermodal_journey(engine, seed, (), "IJ-1", "rail-road", 350000)
    mode_transfer_event(
        engine, seed, ("lifting", "transferred"), journey["id"], "MT-1", "rail", "road", 90, 12000
    )
    mode_transfer_event(
        engine, seed, ("delayed",), journey["id"], "MT-2", "barge", "rail", 999, 8888
    )
    intermodal_unit_check(engine, seed, ("failed",), journey["id"], "UC-1", "damage", 3)
    intermodal_unit_check(engine, seed, ("passed",), journey["id"], "UC-2", "seal", 0)
    seed(
        "terminal_dwell_record",
        intermodal_journey=journey["id"],
        code="TD-1",
        dwell_hours=50,
        free_hours=24,
        storage_cents=18000,
    )
    seed(
        "terminal_dwell_record",
        intermodal_journey=journey["id"],
        code="TD-2",
        dwell_hours=10,
        free_hours=10,
        storage_cents=2000,
    )
    intermodal_capacity_reservation(engine, seed, ("confirmed",), journey["id"], "IC-1", 40, 30)
    intermodal_capacity_reservation(
        engine, seed, ("confirmed", "used"), journey["id"], "IC-2", 10, 10
    )
    seed(
        "modal_delay_claim",
        intermodal_journey=journey["id"],
        code="MC-1",
        responsible_mode="rail",
        claimed_cents=25000,
        delay_hours=12,
    )
    modal_delay_claim(engine, seed, ("investigating",), journey["id"], "MC-2", "terminal", 5000, 3)
    modal_delay_claim(
        engine,
        seed,
        ("investigating", "accepted", "paid"),
        journey["id"],
        "MC-3",
        "road",
        99999,
        99,
    )
    position = services_marine.intermodal_journey_position(engine, ACTOR, journey["id"])
    assert position["transfers"] == 2
    assert position["delayed_transfers"] == 1
    assert position["transfer_handling_minutes"] == 90
    assert position["transfer_lift_cents"] == 12000
    assert position["failed_unit_checks"] == 1
    assert position["failed_check_defects"] == 3
    assert position["excess_dwell_hours"] == 26
    assert position["storage_cents"] == 20000
    assert position["slot_use_bp"] == 8000
    assert position["open_delay_claims"] == 2
    assert position["open_claimed_cents"] == 30000
    assert position["open_claim_delay_hours"] == 15


def test_agency_port_call_position(engine: Engine, seed) -> None:
    call = agency_port_call(engine, seed, (), "AP-1", "Aurora", "Rotterdam", 75000)
    disbursement_account(
        engine, seed, ("submitted", "approved"), call["id"], "DA-1", 200000, 215000
    )
    disbursement_account(
        engine, seed, ("submitted", "approved", "settled"), call["id"], "DA-2", 100000, 95000
    )
    disbursement_account(engine, seed, ("submitted", "queried"), call["id"], "DA-3", 111, 222)
    advance_funding_request(
        engine, seed, ("approved", "funded"), call["id"], "AF-1", 300000, 270000
    )
    advance_funding_request(
        engine, seed, ("approved", "funded", "reconciled"), call["id"], "AF-2", 50000, 50000
    )
    crew_change_order(engine, seed, ("arranged", "completed"), call["id"], "CC-1", 6, 4)
    seed(
        "crew_change_order",
        agency_port_call=call["id"],
        code="CC-2",
        joining_count=99,
        leaving_count=99,
    )
    husbandry_service(
        engine, seed, ("delivered", "invoiced"), call["id"], "HS-1", "provisions", 18000
    )
    husbandry_service(
        engine, seed, ("delivered", "invoiced", "closed"), call["id"], "HS-2", "repairs", 12000
    )
    seed(
        "husbandry_service",
        agency_port_call=call["id"],
        code="HS-3",
        service_type="stores",
        cost_cents=7777,
    )
    port_clearance_filing(engine, seed, ("filed", "rejected"), call["id"], "PC-1", "health")
    position = services_marine.agency_port_call_position(engine, ACTOR, call["id"])
    assert position["queried_disbursements"] == 1
    assert position["disbursement_variance_cents"] == 10000
    assert position["final_disbursement_cents"] == 310000
    assert position["funding_gap_cents"] == 30000
    assert position["funding_received_bp"] == 9143
    assert position["net_crew_change"] == 2
    assert position["husbandry_cost_cents"] == 30000
    assert position["rejected_clearances"] == 1


def test_bunker_delivery_position(engine: Engine, seed) -> None:
    delivery = bunker_delivery(engine, seed, (), "BD-1", "vlsfo", 500, 26000000)
    bunker_quantity_survey(engine, seed, ("measured", "reported"), delivery["id"], "BQ-1", 495, 5)
    bunker_quantity_survey(
        engine, seed, ("measured", "reported", "disputed"), delivery["id"], "BQ-2", 480, 20
    )
    seed("fuel_sample_record", bunker_delivery=delivery["id"], code="FS-1", sulphur_bp=450)
    seed("fuel_sample_record", bunker_delivery=delivery["id"], code="FS-2", sulphur_bp=480)
    seed(
        "fuel_quality_claim",
        bunker_delivery=delivery["id"],
        code="FQ-1",
        claim_type="off_spec",
        claimed_cents=40000,
    )
    fuel_quality_claim(engine, seed, ("investigating",), delivery["id"], "FQ-2", "density", 10000)
    fuel_quality_claim(
        engine,
        seed,
        ("investigating", "accepted", "settled"),
        delivery["id"],
        "FQ-3",
        "contamination",
        99999,
    )
    sludge_removal_order(engine, seed, ("scheduled", "removed"), delivery["id"], "SR-1", 12, 9000)
    sludge_removal_order(
        engine, seed, ("scheduled", "removed", "certified"), delivery["id"], "SR-2", 3, 2500
    )
    position = services_marine.bunker_delivery_position(engine, ACTOR, delivery["id"])
    assert position["fuel_grade"] == "vlsfo"
    assert position["measured_tonnes"] == 495
    assert position["variance_tonnes"] == 5
    assert position["variance_bp"] == 100
    assert position["disputed_surveys"] == 1
    assert position["fuel_samples"] == 2
    assert position["max_sulphur_bp"] == 480
    assert position["open_quality_claims"] == 2
    assert position["open_claimed_cents"] == 50000
    assert position["sludge_tonnes_removed"] == 15
    assert position["sludge_cost_cents"] == 11500


def test_salvage_case_position(engine: Engine, seed) -> None:
    case = salvage_case(engine, seed, (), "SV-1", "grounding", 10000000, 1500)
    salvage_tug_deployment(engine, seed, ("sailing", "on_station"), case["id"], "TG-1", 120, 450000)
    salvage_tug_deployment(engine, seed, ("sailing",), case["id"], "TG-2", 99, 999)
    salvage_security(
        engine, seed, ("posted", "verified"), case["id"], "SEC-1", "bank_guarantee", 2000000
    )
    salvage_security(engine, seed, ("posted",), case["id"], "SEC-2", "cash_deposit", 500000)
    salvage_security(
        engine,
        seed,
        ("posted", "verified", "forfeited"),
        case["id"],
        "SEC-3",
        "club_letter",
        111000,
    )
    salvage_award_assessment(
        engine, seed, ("heard", "awarded"), case["id"], "SA-1", 1800000, 1350000
    )
    seed(
        "salvage_award_assessment",
        salvage_case=case["id"],
        reference="SA-2",
        claimed_cents=999,
        awarded_cents=888,
    )
    pollution_containment(engine, seed, ("booming",), case["id"], "POL-1", 4000000, 60000)
    pollution_containment(
        engine, seed, ("booming", "skimming"), case["id"], "POL-2", 1000000, 40000
    )
    pollution_containment(
        engine, seed, ("booming", "skimming", "stood_down"), case["id"], "POL-3", 999, 999
    )
    casualty_cargo_discharge(engine, seed, ("stripping", "ashore"), case["id"], "CD-1", 240)
    casualty_cargo_discharge(
        engine, seed, ("stripping", "ashore", "cleared"), case["id"], "CD-2", 60
    )
    seed("casualty_cargo_discharge", salvage_case=case["id"], code="CD-3", packages_count=999)
    position = services_marine.salvage_case_position(engine, ACTOR, case["id"])
    assert position["implied_award_cents"] == 1500000
    assert position["tugs_on_station"] == 1
    assert position["on_station_day_rate_cents"] == 450000
    assert position["on_station_bollard_pull_tonnes"] == 120
    assert position["security_posted_cents"] == 2500000
    assert position["security_cover_bp"] == 2500
    assert position["forfeited_securities"] == 1
    assert position["award_recovery_bp"] == 7500
    assert position["recovered_grams"] == 5000000
    assert position["containment_cost_cents"] == 100000
    assert position["discharged_packages"] == 300
