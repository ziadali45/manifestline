"""Marine analytics: exact aggregates over seeded marine rows."""

from __future__ import annotations

from conftest import ACTOR
from manifestline import analytics_marine
from manifestline.engine import Engine


def _move(engine: Engine, entity: str, row: dict, *states: str) -> None:
    for state in states:
        engine.transition(ACTOR, entity, row["id"], state)


def test_inland_waterway_health(engine: Engine, seed) -> None:
    voyage = seed(
        "barge_voyage", reference="BV-1", waterway="Rhine", cargo_tonnes=900, freight_cents=450000
    )
    loading = seed(
        "barge_voyage", reference="BV-2", waterway="Danube", cargo_tonnes=600, freight_cents=300000
    )
    _move(engine, "barge_voyage", loading, "loading")
    cancelled = seed(
        "barge_voyage", reference="BV-3", waterway="Rhine", cargo_tonnes=999, freight_cents=999
    )
    _move(engine, "barge_voyage", cancelled, "cancelled")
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
    gauge = seed("river_gauge_reading", barge_voyage=voyage["id"], code="RG-1")
    _move(engine, "river_gauge_reading", gauge, "restricted")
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
    sailing = seed(
        "short_sea_sailing",
        reference="SS-1",
        route_name="Rotterdam-Hull",
        teu_capacity=200,
        freight_cents=800000,
    )
    cancelled = seed(
        "short_sea_sailing",
        reference="SS-2",
        route_name="Dublin-Liverpool",
        teu_capacity=100,
        freight_cents=400000,
    )
    _move(engine, "short_sea_sailing", cancelled, "cancelled")
    slot = seed("short_sea_slot", short_sea_sailing=sailing["id"], code="SL-1", teu_count=120)
    _move(engine, "short_sea_slot", slot, "confirmed", "loaded")
    rolled = seed("short_sea_slot", short_sea_sailing=sailing["id"], code="SL-2", teu_count=30)
    _move(engine, "short_sea_slot", rolled, "confirmed", "rolled")
    manifest = seed(
        "short_sea_manifest", short_sea_sailing=sailing["id"], code="SM-1", manifest_type="export"
    )
    _move(engine, "short_sea_manifest", manifest, "filed", "accepted")
    rejected = seed(
        "short_sea_manifest", short_sea_sailing=sailing["id"], code="SM-2", manifest_type="import"
    )
    _move(engine, "short_sea_manifest", rejected, "filed", "rejected")
    connection = seed(
        "short_sea_connection", short_sea_sailing=sailing["id"], code="SC-1", penalty_cents=15000
    )
    _move(engine, "short_sea_connection", connection, "protected", "missed")
    call = seed("port_rotation_call", short_sea_sailing=sailing["id"], code="PR-1")
    _move(engine, "port_rotation_call", call, "skipped")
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
    sailing = seed(
        "ferry_sailing",
        reference="FY-1",
        route_name="Holyhead-Dublin",
        lane_metres=1000,
        freight_cents=600000,
    )
    cancelled = seed(
        "ferry_sailing",
        reference="FY-2",
        route_name="Dover-Calais",
        lane_metres=500,
        freight_cents=300000,
    )
    _move(engine, "ferry_sailing", cancelled, "cancelled")
    truck = seed(
        "vehicle_deck_booking",
        ferry_sailing=sailing["id"],
        code="VD-1",
        vehicle_type="truck",
        lane_metres=400,
        fare_cents=90000,
    )
    _move(engine, "vehicle_deck_booking", truck, "checked_in", "boarded")
    car = seed(
        "vehicle_deck_booking",
        ferry_sailing=sailing["id"],
        code="VD-2",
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
    journey = seed("intermodal_journey", reference="IJ-1", freight_cents=350000)
    cancelled = seed("intermodal_journey", reference="IJ-2", freight_cents=999999)
    _move(engine, "intermodal_journey", cancelled, "cancelled")
    transfer = seed(
        "mode_transfer_event",
        intermodal_journey=journey["id"],
        code="MT-1",
        from_mode="rail",
        to_mode="road",
    )
    _move(engine, "mode_transfer_event", transfer, "lifting", "transferred")
    delayed = seed(
        "mode_transfer_event",
        intermodal_journey=journey["id"],
        code="MT-2",
        from_mode="barge",
        to_mode="rail",
    )
    _move(engine, "mode_transfer_event", delayed, "delayed")
    seed(
        "terminal_dwell_record",
        intermodal_journey=journey["id"],
        code="TD-1",
        dwell_hours=50,
        free_hours=24,
        storage_cents=18000,
    )
    passed = seed(
        "intermodal_unit_check", intermodal_journey=journey["id"], code="UC-1", check_type="seal"
    )
    _move(engine, "intermodal_unit_check", passed, "passed")
    failed = seed(
        "intermodal_unit_check", intermodal_journey=journey["id"], code="UC-2", check_type="damage"
    )
    _move(engine, "intermodal_unit_check", failed, "failed")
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
    call = seed(
        "agency_port_call",
        reference="AP-1",
        port_name="Rotterdam",
        agency_fee_cents=75000,
        crew_count=22,
    )
    berthed = seed(
        "agency_port_call",
        reference="AP-2",
        port_name="Hamburg",
        agency_fee_cents=60000,
        crew_count=18,
    )
    _move(engine, "agency_port_call", berthed, "pre_arrival", "berthed")
    cancelled = seed(
        "agency_port_call",
        reference="AP-3",
        port_name="Rotterdam",
        agency_fee_cents=999,
        crew_count=99,
    )
    _move(engine, "agency_port_call", cancelled, "cancelled")
    account = seed(
        "disbursement_account",
        agency_port_call=call["id"],
        code="DA-1",
        estimated_cents=200000,
        final_cents=215000,
    )
    _move(engine, "disbursement_account", account, "submitted", "approved")
    queried = seed(
        "disbursement_account",
        agency_port_call=call["id"],
        code="DA-2",
        estimated_cents=111,
        final_cents=222,
    )
    _move(engine, "disbursement_account", queried, "submitted", "queried")
    crew = seed(
        "crew_change_order",
        agency_port_call=call["id"],
        code="CC-1",
        joining_count=6,
        leaving_count=4,
    )
    _move(engine, "crew_change_order", crew, "arranged", "completed")
    husbandry = seed(
        "husbandry_service",
        agency_port_call=call["id"],
        code="HS-1",
        service_type="provisions",
        cost_cents=18000,
    )
    _move(engine, "husbandry_service", husbandry, "delivered", "invoiced")
    seed(
        "husbandry_service",
        agency_port_call=call["id"],
        code="HS-2",
        service_type="repairs",
        cost_cents=12000,
    )
    filing = seed(
        "port_clearance_filing", agency_port_call=call["id"], code="PC-1", filing_type="health"
    )
    _move(engine, "port_clearance_filing", filing, "filed", "rejected")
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
    delivery = seed(
        "bunker_delivery",
        reference="BD-1",
        fuel_grade="vlsfo",
        quantity_tonnes=500,
        total_cents=26000000,
    )
    confirmed = seed(
        "bunker_delivery",
        reference="BD-2",
        fuel_grade="mgo",
        quantity_tonnes=200,
        total_cents=12000000,
    )
    _move(engine, "bunker_delivery", confirmed, "confirmed")
    cancelled = seed(
        "bunker_delivery",
        reference="BD-3",
        fuel_grade="vlsfo",
        quantity_tonnes=999,
        total_cents=999,
    )
    _move(engine, "bunker_delivery", cancelled, "cancelled")
    survey = seed(
        "bunker_quantity_survey",
        bunker_delivery=delivery["id"],
        code="BQ-1",
        measured_tonnes=680,
        variance_tonnes=7,
    )
    _move(engine, "bunker_quantity_survey", survey, "measured", "reported")
    disputed = seed(
        "bunker_quantity_survey",
        bunker_delivery=delivery["id"],
        code="BQ-2",
        measured_tonnes=1,
        variance_tonnes=99,
    )
    _move(engine, "bunker_quantity_survey", disputed, "measured", "reported", "disputed")
    seed(
        "fuel_quality_claim",
        bunker_delivery=delivery["id"],
        code="FQ-1",
        claim_type="off_spec",
        claimed_cents=40000,
    )
    settled = seed(
        "fuel_quality_claim",
        bunker_delivery=delivery["id"],
        code="FQ-2",
        claim_type="density",
        claimed_cents=999,
    )
    _move(engine, "fuel_quality_claim", settled, "investigating", "accepted", "settled")
    seed("fuel_sample_record", bunker_delivery=delivery["id"], code="FS-1", sulphur_bp=450)
    seed("fuel_sample_record", bunker_delivery=delivery["id"], code="FS-2", sulphur_bp=480)
    sludge = seed(
        "sludge_removal_order", bunker_delivery=delivery["id"], code="SR-1", sludge_tonnes=12
    )
    _move(engine, "sludge_removal_order", sludge, "scheduled", "removed")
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
    case = seed(
        "salvage_case", reference="SV-1", casualty_kind="grounding", salved_value_cents=10000000
    )
    mobilised = seed(
        "salvage_case", reference="SV-2", casualty_kind="collision", salved_value_cents=4000000
    )
    _move(engine, "salvage_case", mobilised, "contracted", "mobilised")
    cancelled = seed(
        "salvage_case", reference="SV-3", casualty_kind="grounding", salved_value_cents=999
    )
    _move(engine, "salvage_case", cancelled, "cancelled")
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
    seed(
        "salvage_security",
        salvage_case=case["id"],
        reference="SEC-3",
        security_kind="club_letter",
        amount_cents=999,
    )
    award = seed(
        "salvage_award_assessment",
        salvage_case=case["id"],
        reference="SA-1",
        claimed_cents=1800000,
        awarded_cents=1350000,
    )
    _move(engine, "salvage_award_assessment", award, "heard", "awarded")
    containment = seed(
        "pollution_containment",
        salvage_case=case["id"],
        code="POL-1",
        recovered_grams=4000000,
        cost_cents=60000,
    )
    _move(engine, "pollution_containment", containment, "booming")
    stood_down = seed(
        "pollution_containment",
        salvage_case=case["id"],
        code="POL-2",
        recovered_grams=999,
        cost_cents=999,
    )
    _move(engine, "pollution_containment", stood_down, "booming", "skimming", "stood_down")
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
