"""Marine position services: exact cross-record outcomes."""

from __future__ import annotations

import marine_scenarios as scenarios
import marine_seeds as seeds
from conftest import ACTOR
from manifestline import services_marine
from manifestline.engine import Engine


def test_barge_voyage_position(engine: Engine, seed) -> None:
    voyage_id = scenarios.barge_scenario(engine, seed)
    seeds.river_gauge_reading(engine, seed, ("reviewed",), voyage_id, "RG-2", 9999)
    position = services_marine.barge_voyage_position(engine, ACTOR, voyage_id)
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
    sailing_id = scenarios.short_sea_scenario(engine, seed)
    seed("short_sea_slot", short_sea_sailing=sailing_id, code="SL-3", teu_count=10)
    seeds.cabotage_permit(engine, seed, ("under_review", "granted"), sailing_id, "CP-1")
    seeds.cabotage_permit(engine, seed, ("under_review", "refused"), sailing_id, "CP-2")
    seeds.short_sea_connection(engine, seed, ("protected", "connected"), sailing_id, "SC-2", 8888)
    position = services_marine.short_sea_sailing_position(engine, ACTOR, sailing_id)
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
    sailing_id = scenarios.ferry_scenario(engine, seed)
    seeds.vehicle_deck_booking(
        engine,
        seed,
        ("checked_in", "boarded", "landed"),
        sailing_id,
        "VD-2",
        "trailer",
        300,
        70000,
    )
    seeds.vehicle_deck_booking(engine, seed, ("no_show",), sailing_id, "VD-3", "car", 50, 5000)
    seeds.ferry_port_dues(engine, seed, ("confirmed", "paid"), sailing_id, "FPD-1", 50000, 5000)
    seeds.unaccompanied_trailer(engine, seed, ("stored",), sailing_id, "UT-1")
    position = services_marine.ferry_sailing_position(engine, ACTOR, sailing_id)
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
    journey_id = scenarios.intermodal_scenario(engine, seed)
    seed(
        "terminal_dwell_record",
        intermodal_journey=journey_id,
        code="TD-2",
        dwell_hours=10,
        free_hours=10,
        storage_cents=2000,
    )
    seeds.intermodal_capacity_reservation(engine, seed, ("confirmed",), journey_id, "IC-1", 40, 30)
    seeds.intermodal_capacity_reservation(
        engine, seed, ("confirmed", "used"), journey_id, "IC-2", 10, 10
    )
    seeds.modal_delay_claim(
        engine,
        seed,
        ("investigating", "accepted", "paid"),
        journey_id,
        "MC-3",
        "road",
        99999,
        99,
    )
    position = services_marine.intermodal_journey_position(engine, ACTOR, journey_id)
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
    call_id = scenarios.agency_scenario(engine, seed)
    seeds.disbursement_account(
        engine, seed, ("submitted", "approved", "settled"), call_id, "DA-2", 100000, 95000
    )
    seeds.advance_funding_request(
        engine, seed, ("approved", "funded"), call_id, "AF-1", 300000, 270000
    )
    seeds.advance_funding_request(
        engine, seed, ("approved", "funded", "reconciled"), call_id, "AF-2", 50000, 50000
    )
    seed(
        "crew_change_order",
        agency_port_call=call_id,
        code="CC-2",
        joining_count=99,
        leaving_count=99,
    )
    seed(
        "husbandry_service",
        agency_port_call=call_id,
        code="HS-3",
        service_type="stores",
        cost_cents=7777,
    )
    position = services_marine.agency_port_call_position(engine, ACTOR, call_id)
    assert position["queried_disbursements"] == 1
    assert position["disbursement_variance_cents"] == 10000
    assert position["final_disbursement_cents"] == 310000
    assert position["funding_gap_cents"] == 30000
    assert position["funding_received_bp"] == 9143
    assert position["net_crew_change"] == 2
    assert position["husbandry_cost_cents"] == 30000
    assert position["rejected_clearances"] == 1


def test_bunker_delivery_position(engine: Engine, seed) -> None:
    delivery_id = scenarios.bunker_scenario(engine, seed, 495, 5)
    seeds.fuel_quality_claim(
        engine, seed, ("investigating",), delivery_id, "FQ-2", "density", 10000
    )
    seeds.fuel_quality_claim(
        engine,
        seed,
        ("investigating", "accepted", "settled"),
        delivery_id,
        "FQ-3",
        "contamination",
        99999,
    )
    seeds.sludge_removal_order(
        engine, seed, ("scheduled", "removed", "certified"), delivery_id, "SR-2", 3, 2500
    )
    position = services_marine.bunker_delivery_position(engine, ACTOR, delivery_id)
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
    case_id = scenarios.salvage_scenario(engine, seed)
    seed(
        "salvage_award_assessment",
        salvage_case=case_id,
        reference="SA-2",
        claimed_cents=999,
        awarded_cents=888,
    )
    seeds.pollution_containment(
        engine, seed, ("booming", "skimming"), case_id, "POL-2", 1000000, 40000
    )
    seeds.pollution_containment(
        engine, seed, ("booming", "skimming", "stood_down"), case_id, "POL-3", 999, 999
    )
    seeds.casualty_cargo_discharge(engine, seed, ("stripping", "ashore"), case_id, "CD-1", 240)
    seeds.casualty_cargo_discharge(
        engine, seed, ("stripping", "ashore", "cleared"), case_id, "CD-2", 60
    )
    seed("casualty_cargo_discharge", salvage_case=case_id, code="CD-3", packages_count=999)
    position = services_marine.salvage_case_position(engine, ACTOR, case_id)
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
