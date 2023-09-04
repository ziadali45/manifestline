"""Marine position services: exact cross-record outcomes."""

from __future__ import annotations

from conftest import ACTOR
from manifestline import services_marine
from manifestline.engine import Engine


def _move(engine: Engine, entity: str, row: dict, *states: str) -> None:
    for state in states:
        engine.transition(ACTOR, entity, row["id"], state)


def test_barge_voyage_position(engine: Engine, seed) -> None:
    voyage = seed(
        "barge_voyage", reference="BV-1", waterway="Rhine", cargo_tonnes=900, freight_cents=450000
    )
    lock = seed(
        "lock_transit",
        barge_voyage=voyage["id"],
        code="LT-1",
        waiting_minutes=40,
        lock_fee_cents=12000,
    )
    _move(engine, "lock_transit", lock, "queued", "transiting", "cleared")
    missed = seed(
        "lock_transit",
        barge_voyage=voyage["id"],
        code="LT-2",
        waiting_minutes=25,
        lock_fee_cents=9000,
    )
    _move(engine, "lock_transit", missed, "missed")
    toll = seed("canal_toll_assessment", barge_voyage=voyage["id"], code="CT-1", toll_cents=30000)
    _move(engine, "canal_toll_assessment", toll, "confirmed", "paid")
    disputed = seed(
        "canal_toll_assessment", barge_voyage=voyage["id"], code="CT-2", toll_cents=7000
    )
    _move(engine, "canal_toll_assessment", disputed, "disputed")
    survey = seed("barge_hold_survey", barge_voyage=voyage["id"], code="BHS-1")
    _move(engine, "barge_hold_survey", survey, "failed")
    gauge = seed(
        "river_gauge_reading",
        barge_voyage=voyage["id"],
        code="RG-1",
        low_water_surcharge_cents=5500,
    )
    _move(engine, "river_gauge_reading", gauge, "restricted")
    reviewed = seed(
        "river_gauge_reading",
        barge_voyage=voyage["id"],
        code="RG-2",
        low_water_surcharge_cents=9999,
    )
    _move(engine, "river_gauge_reading", reviewed, "reviewed")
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
    sailing = seed(
        "short_sea_sailing",
        reference="SS-1",
        route_name="Rotterdam-Hull",
        teu_capacity=200,
        freight_cents=800000,
    )
    slot = seed("short_sea_slot", short_sea_sailing=sailing["id"], code="SL-1", teu_count=120)
    _move(engine, "short_sea_slot", slot, "confirmed", "loaded")
    rolled = seed("short_sea_slot", short_sea_sailing=sailing["id"], code="SL-2", teu_count=30)
    _move(engine, "short_sea_slot", rolled, "confirmed", "rolled")
    seed("short_sea_slot", short_sea_sailing=sailing["id"], code="SL-3", teu_count=10)
    manifest = seed(
        "short_sea_manifest",
        short_sea_sailing=sailing["id"],
        code="SM-1",
        manifest_type="export",
        line_count=14,
        gross_grams=2500000,
    )
    _move(engine, "short_sea_manifest", manifest, "filed", "accepted")
    rejected = seed(
        "short_sea_manifest", short_sea_sailing=sailing["id"], code="SM-2", manifest_type="import"
    )
    _move(engine, "short_sea_manifest", rejected, "filed", "rejected")
    permit = seed("cabotage_permit", short_sea_sailing=sailing["id"], code="CP-1")
    _move(engine, "cabotage_permit", permit, "under_review", "granted")
    refused = seed("cabotage_permit", short_sea_sailing=sailing["id"], code="CP-2")
    _move(engine, "cabotage_permit", refused, "under_review", "refused")
    connection = seed(
        "short_sea_connection", short_sea_sailing=sailing["id"], code="SC-1", penalty_cents=15000
    )
    _move(engine, "short_sea_connection", connection, "protected", "missed")
    connected = seed(
        "short_sea_connection", short_sea_sailing=sailing["id"], code="SC-2", penalty_cents=8888
    )
    _move(engine, "short_sea_connection", connected, "protected", "connected")
    call = seed("port_rotation_call", short_sea_sailing=sailing["id"], code="PR-1")
    _move(engine, "port_rotation_call", call, "skipped")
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
    sailing = seed(
        "ferry_sailing",
        reference="FY-1",
        route_name="Holyhead-Dublin",
        lane_metres=1000,
        freight_cents=600000,
    )
    truck = seed(
        "vehicle_deck_booking",
        ferry_sailing=sailing["id"],
        code="VD-1",
        vehicle_type="truck",
        lane_metres=400,
        fare_cents=90000,
    )
    _move(engine, "vehicle_deck_booking", truck, "checked_in", "boarded")
    trailer = seed(
        "vehicle_deck_booking",
        ferry_sailing=sailing["id"],
        code="VD-2",
        vehicle_type="trailer",
        lane_metres=300,
        fare_cents=70000,
    )
    _move(engine, "vehicle_deck_booking", trailer, "checked_in", "boarded", "landed")
    car = seed(
        "vehicle_deck_booking",
        ferry_sailing=sailing["id"],
        code="VD-3",
        vehicle_type="car",
        lane_metres=50,
        fare_cents=5000,
    )
    _move(engine, "vehicle_deck_booking", car, "no_show")
    delay = seed(
        "ferry_delay_notice",
        ferry_sailing=sailing["id"],
        code="FD-1",
        cause="weather",
        delay_minutes=45,
        compensation_cents=20000,
    )
    _move(engine, "ferry_delay_notice", delay, "acknowledged", "settled")
    seed(
        "ferry_delay_notice",
        ferry_sailing=sailing["id"],
        code="FD-2",
        cause="technical",
        delay_minutes=15,
        compensation_cents=7777,
    )
    dues = seed(
        "ferry_port_dues",
        ferry_sailing=sailing["id"],
        code="FPD-1",
        dues_cents=50000,
        rebate_cents=5000,
    )
    _move(engine, "ferry_port_dues", dues, "confirmed", "paid")
    stored = seed("unaccompanied_trailer", ferry_sailing=sailing["id"], code="UT-1")
    _move(engine, "unaccompanied_trailer", stored, "stored")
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
    journey = seed(
        "intermodal_journey", reference="IJ-1", mode_sequence="rail-road", freight_cents=350000
    )
    transfer = seed(
        "mode_transfer_event",
        intermodal_journey=journey["id"],
        code="MT-1",
        from_mode="rail",
        to_mode="road",
        handling_minutes=90,
        lift_cents=12000,
    )
    _move(engine, "mode_transfer_event", transfer, "lifting", "transferred")
    delayed = seed(
        "mode_transfer_event",
        intermodal_journey=journey["id"],
        code="MT-2",
        from_mode="barge",
        to_mode="rail",
        handling_minutes=999,
        lift_cents=8888,
    )
    _move(engine, "mode_transfer_event", delayed, "delayed")
    check = seed(
        "intermodal_unit_check",
        intermodal_journey=journey["id"],
        code="UC-1",
        check_type="damage",
        defect_count=3,
    )
    _move(engine, "intermodal_unit_check", check, "failed")
    passed = seed(
        "intermodal_unit_check",
        intermodal_journey=journey["id"],
        code="UC-2",
        check_type="seal",
        defect_count=0,
    )
    _move(engine, "intermodal_unit_check", passed, "passed")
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
    capacity = seed(
        "intermodal_capacity_reservation",
        intermodal_journey=journey["id"],
        code="IC-1",
        slots_reserved=40,
        slots_used=30,
    )
    _move(engine, "intermodal_capacity_reservation", capacity, "confirmed")
    used = seed(
        "intermodal_capacity_reservation",
        intermodal_journey=journey["id"],
        code="IC-2",
        slots_reserved=10,
        slots_used=10,
    )
    _move(engine, "intermodal_capacity_reservation", used, "confirmed", "used")
    seed(
        "modal_delay_claim",
        intermodal_journey=journey["id"],
        code="MC-1",
        responsible_mode="rail",
        claimed_cents=25000,
        delay_hours=12,
    )
    investigating = seed(
        "modal_delay_claim",
        intermodal_journey=journey["id"],
        code="MC-2",
        responsible_mode="terminal",
        claimed_cents=5000,
        delay_hours=3,
    )
    _move(engine, "modal_delay_claim", investigating, "investigating")
    paid = seed(
        "modal_delay_claim",
        intermodal_journey=journey["id"],
        code="MC-3",
        responsible_mode="road",
        claimed_cents=99999,
        delay_hours=99,
    )
    _move(engine, "modal_delay_claim", paid, "investigating", "accepted", "paid")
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
    call = seed(
        "agency_port_call",
        reference="AP-1",
        vessel_name="Aurora",
        port_name="Rotterdam",
        agency_fee_cents=75000,
    )
    account = seed(
        "disbursement_account",
        agency_port_call=call["id"],
        code="DA-1",
        estimated_cents=200000,
        final_cents=215000,
    )
    _move(engine, "disbursement_account", account, "submitted", "approved")
    settled = seed(
        "disbursement_account",
        agency_port_call=call["id"],
        code="DA-2",
        estimated_cents=100000,
        final_cents=95000,
    )
    _move(engine, "disbursement_account", settled, "submitted", "approved", "settled")
    queried = seed(
        "disbursement_account",
        agency_port_call=call["id"],
        code="DA-3",
        estimated_cents=111,
        final_cents=222,
    )
    _move(engine, "disbursement_account", queried, "submitted", "queried")
    funding = seed(
        "advance_funding_request",
        agency_port_call=call["id"],
        code="AF-1",
        requested_cents=300000,
        received_cents=270000,
    )
    _move(engine, "advance_funding_request", funding, "approved", "funded")
    reconciled = seed(
        "advance_funding_request",
        agency_port_call=call["id"],
        code="AF-2",
        requested_cents=50000,
        received_cents=50000,
    )
    _move(engine, "advance_funding_request", reconciled, "approved", "funded", "reconciled")
    crew = seed(
        "crew_change_order",
        agency_port_call=call["id"],
        code="CC-1",
        joining_count=6,
        leaving_count=4,
    )
    _move(engine, "crew_change_order", crew, "arranged", "completed")
    seed(
        "crew_change_order",
        agency_port_call=call["id"],
        code="CC-2",
        joining_count=99,
        leaving_count=99,
    )
    husbandry = seed(
        "husbandry_service",
        agency_port_call=call["id"],
        code="HS-1",
        service_type="provisions",
        cost_cents=18000,
    )
    _move(engine, "husbandry_service", husbandry, "delivered", "invoiced")
    closed = seed(
        "husbandry_service",
        agency_port_call=call["id"],
        code="HS-2",
        service_type="repairs",
        cost_cents=12000,
    )
    _move(engine, "husbandry_service", closed, "delivered", "invoiced", "closed")
    seed(
        "husbandry_service",
        agency_port_call=call["id"],
        code="HS-3",
        service_type="stores",
        cost_cents=7777,
    )
    filing = seed(
        "port_clearance_filing", agency_port_call=call["id"], code="PC-1", filing_type="health"
    )
    _move(engine, "port_clearance_filing", filing, "filed", "rejected")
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
    delivery = seed(
        "bunker_delivery",
        reference="BD-1",
        fuel_grade="vlsfo",
        quantity_tonnes=500,
        total_cents=26000000,
    )
    survey = seed(
        "bunker_quantity_survey",
        bunker_delivery=delivery["id"],
        code="BQ-1",
        measured_tonnes=495,
        variance_tonnes=5,
    )
    _move(engine, "bunker_quantity_survey", survey, "measured", "reported")
    disputed = seed(
        "bunker_quantity_survey",
        bunker_delivery=delivery["id"],
        code="BQ-2",
        measured_tonnes=480,
        variance_tonnes=20,
    )
    _move(engine, "bunker_quantity_survey", disputed, "measured", "reported", "disputed")
    seed("fuel_sample_record", bunker_delivery=delivery["id"], code="FS-1", sulphur_bp=450)
    seed("fuel_sample_record", bunker_delivery=delivery["id"], code="FS-2", sulphur_bp=480)
    seed(
        "fuel_quality_claim",
        bunker_delivery=delivery["id"],
        code="FQ-1",
        claim_type="off_spec",
        claimed_cents=40000,
    )
    investigating = seed(
        "fuel_quality_claim",
        bunker_delivery=delivery["id"],
        code="FQ-2",
        claim_type="density",
        claimed_cents=10000,
    )
    _move(engine, "fuel_quality_claim", investigating, "investigating")
    settled = seed(
        "fuel_quality_claim",
        bunker_delivery=delivery["id"],
        code="FQ-3",
        claim_type="contamination",
        claimed_cents=99999,
    )
    _move(engine, "fuel_quality_claim", settled, "investigating", "accepted", "settled")
    sludge = seed(
        "sludge_removal_order",
        bunker_delivery=delivery["id"],
        code="SR-1",
        sludge_tonnes=12,
        cost_cents=9000,
    )
    _move(engine, "sludge_removal_order", sludge, "scheduled", "removed")
    certified = seed(
        "sludge_removal_order",
        bunker_delivery=delivery["id"],
        code="SR-2",
        sludge_tonnes=3,
        cost_cents=2500,
    )
    _move(engine, "sludge_removal_order", certified, "scheduled", "removed", "certified")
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
    case = seed(
        "salvage_case",
        reference="SV-1",
        casualty_kind="grounding",
        salved_value_cents=10000000,
        award_bp=1500,
    )
    tug = seed(
        "salvage_tug_deployment",
        salvage_case=case["id"],
        code="TG-1",
        bollard_pull_tonnes=120,
        day_rate_cents=450000,
    )
    _move(engine, "salvage_tug_deployment", tug, "sailing", "on_station")
    sailing = seed(
        "salvage_tug_deployment",
        salvage_case=case["id"],
        code="TG-2",
        bollard_pull_tonnes=99,
        day_rate_cents=999,
    )
    _move(engine, "salvage_tug_deployment", sailing, "sailing")
    security = seed(
        "salvage_security",
        salvage_case=case["id"],
        reference="SEC-1",
        security_kind="bank_guarantee",
        amount_cents=2000000,
    )
    _move(engine, "salvage_security", security, "posted", "verified")
    posted = seed(
        "salvage_security",
        salvage_case=case["id"],
        reference="SEC-2",
        security_kind="cash_deposit",
        amount_cents=500000,
    )
    _move(engine, "salvage_security", posted, "posted")
    forfeited = seed(
        "salvage_security",
        salvage_case=case["id"],
        reference="SEC-3",
        security_kind="club_letter",
        amount_cents=111000,
    )
    _move(engine, "salvage_security", forfeited, "posted", "verified", "forfeited")
    award = seed(
        "salvage_award_assessment",
        salvage_case=case["id"],
        reference="SA-1",
        claimed_cents=1800000,
        awarded_cents=1350000,
    )
    _move(engine, "salvage_award_assessment", award, "heard", "awarded")
    seed(
        "salvage_award_assessment",
        salvage_case=case["id"],
        reference="SA-2",
        claimed_cents=999,
        awarded_cents=888,
    )
    containment = seed(
        "pollution_containment",
        salvage_case=case["id"],
        code="POL-1",
        recovered_grams=4000000,
        cost_cents=60000,
    )
    _move(engine, "pollution_containment", containment, "booming")
    skimming = seed(
        "pollution_containment",
        salvage_case=case["id"],
        code="POL-2",
        recovered_grams=1000000,
        cost_cents=40000,
    )
    _move(engine, "pollution_containment", skimming, "booming", "skimming")
    stood_down = seed(
        "pollution_containment",
        salvage_case=case["id"],
        code="POL-3",
        recovered_grams=999,
        cost_cents=999,
    )
    _move(engine, "pollution_containment", stood_down, "booming", "skimming", "stood_down")
    discharge = seed(
        "casualty_cargo_discharge", salvage_case=case["id"], code="CD-1", packages_count=240
    )
    _move(engine, "casualty_cargo_discharge", discharge, "stripping", "ashore")
    cleared = seed(
        "casualty_cargo_discharge", salvage_case=case["id"], code="CD-2", packages_count=60
    )
    _move(engine, "casualty_cargo_discharge", cleared, "stripping", "ashore", "cleared")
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
