"""Specialist analytics: exact aggregates over seeded rows."""

from __future__ import annotations

import specialist_seeds as seeds
from conftest import ACTOR
from manifestline import analytics_specialist as ana
from manifestline.engine import Engine


def test_cement_aggregates_health(engine: Engine, seed) -> None:
    seeds.cement_scenario(engine, seed)
    assert ana.cement_aggregates_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_material": {"aggregate": 1, "cement": 1},
        "load_grams": 1000000,
        "freight_cents": 200000,
        "allocated_grams_by_silo_state": {"drawn": 200000, "filled": 600000},
        "quality_tests_by_type": {"compressive": 1, "slump": 1},
        "quality_pass_bp": 5000,
        "shipped_bags": 400,
        "weighbridge_tickets_by_state": {"disputed": 1},
    }


def test_film_production_health(engine: Engine, seed) -> None:
    pid = seeds.film_scenario(engine, seed)
    seeds.add(
        engine,
        seed,
        "film_dailies_transfer",
        ("ingested", "verified", "archived"),
        film_shipment=pid,
    )
    assert ana.film_production_health(engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "cancelled": 1},
        "shipments_by_department": {"camera": 1, "lighting": 1},
        "case_count": 24,
        "freight_cents": 300000,
        "camera_rental_cents_by_format": {"digital": 50000, "film_35mm": 30000},
        "permits_by_state": {"active": 1},
        "served_meals": 120,
        "dailies_by_state": {"archived": 1, "failed": 1},
    }


def test_sports_event_health(engine: Engine, seed) -> None:
    pid = seeds.sports_scenario(engine, seed)
    seeds.add(
        engine,
        seed,
        "sports_pitch_preparation",
        ("mown", "marked", "inspected", "match_ready"),
        sports_event_consignment=pid,
    )
    assert ana.sports_event_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_discipline": {"athletics": 1, "football": 1},
        "crate_count": 40,
        "freight_cents": 500000,
        "timing_systems_by_type": {"photo_finish": 1, "transponder": 1},
        "samples_by_type": {"blood": 60, "urine": 40},
        "scanning_scanners": 18,
        "pitch_preparations_by_state": {"match_ready": 1},
    }


def test_orchestra_touring_health(engine: Engine, seed) -> None:
    pid = seeds.orchestra_scenario(engine, seed)
    seeds.add(
        engine,
        seed,
        "orchestra_rehearsal_booking",
        ("confirmed",),
        orchestra_tour_consignment=pid,
        hall_cents=90000,
    )
    assert ana.orchestra_touring_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_ensemble": {"chamber": 1, "full_orchestra": 1},
        "case_count": 60,
        "freight_cents": 700000,
        "instrument_cases_by_state": {"checked": 1, "packed": 1},
        "distributed_parts": 80,
        "transfers_by_state": {"arrived": 1},
        "confirmed_hall_cents": 90000,
        "certified_pianos": 2,
    }


def test_motorsport_logistics_health(engine: Engine, seed) -> None:
    seeds.motorsport_scenario(engine, seed)
    assert ana.motorsport_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_series": {"formula": 1, "rally": 1},
        "crate_count": 30,
        "freight_cents": 800000,
        "carnets_by_state": {"endorsed": 1, "expired": 1},
        "endorsed_guarantee_cents": 900000,
        "fitted_tyre_sets_by_compound": {"soft": 12},
        "received_parts": 100,
        "closed_return_damage_count": 3,
    }


def test_satellite_freight_health(engine: Engine, seed) -> None:
    pid = seeds.satellite_scenario(engine, seed)
    seed("satellite_propellant_drum", satellite_consignment=pid, propellant="xenon", drum_count=99)
    assert ana.satellite_freight_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_mission_class": {"geo": 1, "leo": 1},
        "module_count": 3,
        "freight_cents": 2000000,
        "cleanroom_packs_by_cleanliness": {"iso5": 1, "iso7": 1},
        "reviewed_alarms": 2,
        "launch_mass_grams_by_vehicle": {"medium_lift": 300000, "small_lift": 500000},
        "delivered_drums_by_propellant": {"hydrazine": 4},
    }


def test_battery_logistics_health(engine: Engine, seed) -> None:
    seeds.battery_scenario(engine, seed)
    assert ana.battery_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_chemistry": {"lfp": 1, "nmc": 1},
        "unit_count": 200,
        "freight_cents": 600000,
        "quarantined_units_by_damage_kind": {"leak": 6, "swelling": 10},
        "second_life_by_grade": {"a": 1, "b": 1, "reject": 1},
        "refined_weight_grams": 800000,
        "credited_return_pallets": 12,
    }


def test_hydrogen_logistics_health(engine: Engine, seed) -> None:
    pid = seeds.hydrogen_scenario(engine, seed)
    seeds.add(
        engine,
        seed,
        "hydrogen_purity_certificate",
        ("analysed", "certified"),
        hydrogen_consignment=pid,
        grade="fuel_cell",
    )
    assert ana.hydrogen_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_carrier_form": {"compressed_gas": 1, "liquid": 1},
        "vessel_count": 8,
        "freight_cents": 400000,
        "inspections_by_state": {"failed": 1, "passed": 1},
        "inspection_pass_bp": 5000,
        "dispatched_feed_grams": 900000,
        "dispensed_grams_by_station": {"Alpha": 450000, "Beta": 50000},
        "purity_certificates_by_grade": {"fuel_cell": 1, "industrial": 1},
    }
