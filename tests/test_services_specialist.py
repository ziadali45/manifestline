"""Specialist position services: exact cross-record outcomes."""

from __future__ import annotations

from datetime import date

import specialist_seeds as seeds
from conftest import ACTOR
from manifestline import services_specialist as svc
from manifestline.engine import Engine


def test_cement_consignment_position(engine: Engine, seed) -> None:
    pid = seeds.cement_scenario(engine, seed)
    seed("cement_bagging_run", cement_consignment=pid, bag_count=999, bagging_cents=999)
    assert svc.cement_consignment_position(engine, ACTOR, pid) == {
        "reference": "CC-1",
        "material": "cement",
        "grade": "c30",
        "load_grams": 1000000,
        "silo_capacity_grams": 1000000,
        "silo_allocated_grams": 800000,
        "allocation_bp": 8000,
        "quality_pass_bp": 5000,
        "failed_quality_tests": 1,
        "shipped_bags": 400,
        "shipped_bagging_cents": 12000,
        "disputed_weighbridge_tickets": 1,
    }


def test_film_shipment_position(engine: Engine, seed) -> None:
    pid = seeds.film_scenario(engine, seed)
    seed("film_set_catering_run", film_shipment=pid, meal_count=999, catering_cents=999)
    assert svc.film_shipment_position(engine, ACTOR, pid) == {
        "reference": "FS-1",
        "department": "camera",
        "case_count": 24,
        "camera_packages_by_state": {"on_set": 1, "returned": 1},
        "lenses_on_set_or_returned": 10,
        "camera_rental_cents": 80000,
        "active_permits": 1,
        "served_meals": 120,
        "catering_cents": 45000,
        "failed_dailies": 1,
    }


def test_sports_event_consignment_position(engine: Engine, seed) -> None:
    pid = seeds.sports_scenario(engine, seed)
    seeds.add(
        engine,
        seed,
        "sports_athlete_transport",
        ("boarding", "en_route", "arrived"),
        sports_event_consignment=pid,
        athlete_count=45,
    )
    seeds.add(
        engine,
        seed,
        "sports_athlete_transport",
        ("boarding", "en_route", "arrived", "completed"),
        sports_event_consignment=pid,
        athlete_count=30,
    )
    assert svc.sports_event_consignment_position(engine, ACTOR, pid) == {
        "reference": "SE-1",
        "discipline": "athletics",
        "crate_count": 40,
        "live_timing_systems": 1,
        "live_sensors": 32,
        "anti_doping_by_state": {"analysed": 1, "sealed": 1},
        "secured_samples": 100,
        "scanning_scanners": 18,
        "scanning_gates": 6,
        "arrived_athletes": 75,
    }


def test_orchestra_tour_consignment_position(engine: Engine, seed) -> None:
    pid = seeds.orchestra_scenario(engine, seed)
    seeds.add(
        engine,
        seed,
        "orchestra_musician_transfer",
        ("cancelled",),
        orchestra_tour_consignment=pid,
        musician_count=99,
    )
    assert svc.orchestra_tour_consignment_position(engine, ACTOR, pid) == {
        "reference": "OT-1",
        "ensemble": "full_orchestra",
        "case_count": 60,
        "instrument_cases_by_state": {"checked": 1, "packed": 1},
        "checked_case_bp": 5000,
        "distributed_parts": 80,
        "arrived_musicians": 56,
        "certified_pianos": 2,
        "tuning_cents": 18000,
    }


def test_motorsport_consignment_position(engine: Engine, seed) -> None:
    pid = seeds.motorsport_scenario(engine, seed)
    seed("motorsport_return_leg", motorsport_consignment=pid, damage_count=99)
    assert svc.motorsport_consignment_position(engine, ACTOR, pid) == {
        "reference": "MS-1",
        "series": "formula",
        "cargo_kind": "race_car",
        "crate_count": 30,
        "endorsed_guarantee_cents": 900000,
        "expired_carnets": 1,
        "fitted_tyre_sets": 12,
        "tyre_fit_bp": 5000,
        "received_parts": 100,
        "return_damage_count": 3,
    }


def test_satellite_consignment_position(engine: Engine, seed) -> None:
    pid = seeds.satellite_scenario(engine, seed)
    seeds.add(
        engine,
        seed,
        "satellite_shock_logger",
        ("recording",),
        satellite_consignment=pid,
        alarm_count=99,
    )
    assert svc.satellite_consignment_position(engine, ACTOR, pid) == {
        "reference": "SAT-1",
        "mission_class": "leo",
        "payload_kind": "satellite",
        "module_count": 3,
        "sealed_bags": 8,
        "reviewed_alarms": 2,
        "manifested_mass_grams": 800000,
        "launch_slot_cents": 15000000,
        "launch_bp": 5000,
        "delivered_propellant_drums": 4,
    }


def test_traction_battery_consignment_position(engine: Engine, seed) -> None:
    pid = seeds.battery_scenario(engine, seed)
    assert svc.traction_battery_consignment_position(engine, ACTOR, pid) == {
        "reference": "TB-1",
        "chemistry": "lfp",
        "form_factor": "pack",
        "unit_count": 200,
        "quarantined_units": 16,
        "quarantine_cents": 40000,
        "quarantine_bp": 800,
        "graded_modules": 70,
        "rejected_second_life": 1,
        "refined_weight_grams": 800000,
        "credited_return_pallets": 12,
        "credited_return_cents": 34000,
    }


def test_hydrogen_consignment_position(engine: Engine, seed) -> None:
    pid = seeds.hydrogen_scenario(engine, seed)
    seeds.add(
        engine,
        seed,
        "hydrogen_liquefaction_batch",
        ("liquefied", "stored"),
        hydrogen_consignment=pid,
        feed_grams=999,
    )
    seed("hydrogen_purity_certificate", hydrogen_consignment=pid, sampled_on="2027-01-05")
    seeds.add(
        engine,
        seed,
        "hydrogen_purity_certificate",
        ("analysed",),
        hydrogen_consignment=pid,
        sampled_on="2027-12-01",
    )
    seeds.add(
        engine,
        seed,
        "hydrogen_leak_test",
        ("pressurised", "tested", "failed"),
        hydrogen_consignment=pid,
    )
    result = svc.hydrogen_consignment_position(engine, ACTOR, pid, today=date(2027, 2, 1))
    assert result == {
        "reference": "H2-1",
        "carrier_form": "compressed_gas",
        "end_use": "refuelling",
        "vessel_count": 8,
        "inspection_pass_bp": 5000,
        "failed_inspections": 1,
        "failed_defects": 3,
        "dispatched_feed_grams": 900000,
        "dispensed_grams": 500000,
        "delivery_cents": 80000,
        "purity_rejected": 1,
        "leak_failures": 1,
        "overdue_purity_certificates": 1,
    }
