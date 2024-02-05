"""Marine analytics: exact aggregates over seeded marine rows."""

from __future__ import annotations

import marine_scenarios as scenarios
import marine_seeds as seeds
from conftest import ACTOR
from manifestline import analytics_marine
from manifestline.engine import Engine


def test_inland_waterway_health(engine: Engine, seed) -> None:
    scenarios.barge_scenario(engine, seed)
    seeds.barge_voyage(engine, seed, ("loading",), "BV-2", "Danube", 600, 300000)
    seeds.barge_voyage(engine, seed, ("cancelled",), "BV-3", "Rhine", 999, 999)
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
    scenarios.short_sea_scenario(engine, seed)
    seeds.short_sea_sailing(engine, seed, ("cancelled",), "SS-2", "Dublin-Liverpool", 100, 400000)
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
    sailing_id = scenarios.ferry_scenario(engine, seed)
    seeds.ferry_sailing(engine, seed, ("cancelled",), "FY-2", "Dover-Calais", 500, 300000)
    seeds.vehicle_deck_booking(engine, seed, ("no_show",), sailing_id, "VD-2", "car", 50, 5000)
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
    scenarios.intermodal_scenario(engine, seed)
    seeds.intermodal_journey(engine, seed, ("cancelled",), "IJ-2", None, 999999)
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
    scenarios.agency_scenario(engine, seed)
    seeds.agency_port_call(
        engine, seed, ("pre_arrival", "berthed"), "AP-2", None, "Hamburg", 60000, 18
    )
    seeds.agency_port_call(engine, seed, ("cancelled",), "AP-3", None, "Rotterdam", 999, 99)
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
    delivery_id = scenarios.bunker_scenario(engine, seed, 680, 7)
    seeds.bunker_delivery(engine, seed, ("confirmed",), "BD-2", "mgo", 200, 12000000)
    seeds.bunker_delivery(engine, seed, ("cancelled",), "BD-3", "vlsfo", 999, 999)
    seeds.fuel_quality_claim(
        engine,
        seed,
        ("investigating", "accepted", "settled"),
        delivery_id,
        "FQ-2",
        "density",
        999,
    )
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
    case_id = scenarios.salvage_scenario(engine, seed)
    seeds.salvage_case(engine, seed, ("contracted", "mobilised"), "SV-2", "collision", 4000000)
    seeds.salvage_case(engine, seed, ("cancelled",), "SV-3", "grounding", 999)
    seeds.pollution_containment(
        engine, seed, ("booming", "skimming", "stood_down"), case_id, "POL-2", 999, 999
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
