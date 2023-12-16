"""Specialist position services: exact cross-record outcomes."""

from __future__ import annotations

from datetime import date
from typing import Any

from conftest import ACTOR
from manifestline import services_specialist as svc
from manifestline.engine import Engine


def _seed(seed: Any, engine: Engine, entity: str, states: tuple[str, ...], **fields: Any) -> dict:
    row = seed(entity, **fields)
    for state in states:
        engine.transition(ACTOR, entity, row["id"], state)
    return row


def test_cement_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "cement_consignment", reference="CC-1", material="cement", grade="c30", load_grams=1000000
    )
    pid = parent["id"]
    _seed(
        seed,
        engine,
        "cement_silo_allocation",
        ("filled",),
        cement_consignment=pid,
        capacity_grams=800000,
        allocated_grams=600000,
    )
    _seed(
        seed,
        engine,
        "cement_silo_allocation",
        ("filled", "drawn"),
        cement_consignment=pid,
        capacity_grams=200000,
        allocated_grams=200000,
    )
    _seed(seed, engine, "aggregate_quality_test", ("tested", "passed"), cement_consignment=pid)
    _seed(seed, engine, "aggregate_quality_test", ("tested", "failed"), cement_consignment=pid)
    _seed(
        seed,
        engine,
        "cement_bagging_run",
        ("bagging", "palletised", "stored", "shipped"),
        cement_consignment=pid,
        bag_count=400,
        bagging_cents=12000,
    )
    seed("cement_bagging_run", cement_consignment=pid, bag_count=999, bagging_cents=999)
    _seed(
        seed,
        engine,
        "aggregate_weighbridge_ticket",
        ("weighed", "verified", "disputed"),
        cement_consignment=pid,
    )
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
    parent = seed("film_shipment", reference="FS-1", department="camera", case_count=24)
    pid = parent["id"]
    _seed(
        seed,
        engine,
        "film_camera_package",
        ("checked_out", "on_set"),
        film_shipment=pid,
        lens_count=6,
        rental_cents=50000,
    )
    _seed(
        seed,
        engine,
        "film_camera_package",
        ("checked_out", "on_set", "returned"),
        film_shipment=pid,
        lens_count=4,
        rental_cents=30000,
    )
    _seed(
        seed, engine, "film_location_permit", ("reviewed", "approved", "active"), film_shipment=pid
    )
    _seed(
        seed,
        engine,
        "film_set_catering_run",
        ("prepared", "delivered", "served"),
        film_shipment=pid,
        meal_count=120,
        catering_cents=45000,
    )
    seed("film_set_catering_run", film_shipment=pid, meal_count=999, catering_cents=999)
    _seed(seed, engine, "film_dailies_transfer", ("ingested", "failed"), film_shipment=pid)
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
    parent = seed(
        "sports_event_consignment", reference="SE-1", discipline="athletics", crate_count=40
    )
    pid = parent["id"]
    _seed(
        seed,
        engine,
        "sports_timing_system",
        ("installed", "calibrated", "live"),
        sports_event_consignment=pid,
        sensor_count=32,
    )
    seed("sports_timing_system", sports_event_consignment=pid, sensor_count=99)
    _seed(
        seed,
        engine,
        "sports_anti_doping_kit",
        ("collected", "sealed"),
        sports_event_consignment=pid,
        sample_count=40,
    )
    _seed(
        seed,
        engine,
        "sports_anti_doping_kit",
        ("collected", "sealed", "lab_received", "analysed"),
        sports_event_consignment=pid,
        sample_count=60,
    )
    _seed(
        seed,
        engine,
        "sports_ticket_scanner_batch",
        ("distributed", "scanning"),
        sports_event_consignment=pid,
        scanner_count=18,
        gate_count=6,
    )
    _seed(
        seed,
        engine,
        "sports_athlete_transport",
        ("boarding", "en_route", "arrived"),
        sports_event_consignment=pid,
        athlete_count=45,
    )
    _seed(
        seed,
        engine,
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
    parent = seed(
        "orchestra_tour_consignment", reference="OT-1", ensemble="full_orchestra", case_count=60
    )
    pid = parent["id"]
    _seed(
        seed,
        engine,
        "orchestra_instrument_case",
        ("packed", "loaded", "unloaded", "checked"),
        orchestra_tour_consignment=pid,
    )
    _seed(seed, engine, "orchestra_instrument_case", ("packed",), orchestra_tour_consignment=pid)
    _seed(
        seed,
        engine,
        "orchestra_sheet_music_set",
        ("shipped", "distributed"),
        orchestra_tour_consignment=pid,
        part_count=48,
    )
    _seed(
        seed,
        engine,
        "orchestra_sheet_music_set",
        ("shipped", "distributed", "collected"),
        orchestra_tour_consignment=pid,
        part_count=32,
    )
    _seed(
        seed,
        engine,
        "orchestra_musician_transfer",
        ("boarding", "en_route", "arrived"),
        orchestra_tour_consignment=pid,
        musician_count=56,
    )
    _seed(
        seed,
        engine,
        "orchestra_musician_transfer",
        ("cancelled",),
        orchestra_tour_consignment=pid,
        musician_count=99,
    )
    _seed(
        seed,
        engine,
        "orchestra_tuning_service",
        ("attended", "tuned", "certified"),
        orchestra_tour_consignment=pid,
        piano_count=2,
        tuning_cents=18000,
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
    parent = seed(
        "motorsport_consignment",
        reference="MS-1",
        series="formula",
        cargo_kind="race_car",
        crate_count=30,
    )
    pid = parent["id"]
    _seed(
        seed,
        engine,
        "motorsport_carnet",
        ("lodged", "endorsed"),
        motorsport_consignment=pid,
        guarantee_cents=900000,
    )
    _seed(
        seed,
        engine,
        "motorsport_carnet",
        ("lodged", "expired"),
        motorsport_consignment=pid,
        guarantee_cents=111,
    )
    _seed(
        seed,
        engine,
        "motorsport_tyre_set",
        ("shipped", "fitted"),
        motorsport_consignment=pid,
        set_count=12,
    )
    seed("motorsport_tyre_set", motorsport_consignment=pid, set_count=99)
    _seed(
        seed,
        engine,
        "motorsport_spares_case",
        ("checked", "dispatched", "received"),
        motorsport_consignment=pid,
        part_count=70,
    )
    _seed(
        seed,
        engine,
        "motorsport_spares_case",
        ("checked", "dispatched", "received", "restocked"),
        motorsport_consignment=pid,
        part_count=30,
    )
    _seed(
        seed,
        engine,
        "motorsport_return_leg",
        ("booked", "loaded", "in_transit", "closed"),
        motorsport_consignment=pid,
        damage_count=3,
    )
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
    parent = seed(
        "satellite_consignment",
        reference="SAT-1",
        mission_class="leo",
        payload_kind="satellite",
        module_count=3,
    )
    pid = parent["id"]
    _seed(
        seed,
        engine,
        "satellite_cleanroom_pack",
        ("purged", "sealed"),
        satellite_consignment=pid,
        bag_count=8,
    )
    _seed(
        seed,
        engine,
        "satellite_cleanroom_pack",
        ("purged", "sealed", "opened"),
        satellite_consignment=pid,
        bag_count=99,
    )
    _seed(
        seed,
        engine,
        "satellite_shock_logger",
        ("recording", "downloaded", "reviewed"),
        satellite_consignment=pid,
        alarm_count=2,
    )
    _seed(
        seed,
        engine,
        "satellite_shock_logger",
        ("recording",),
        satellite_consignment=pid,
        alarm_count=99,
    )
    _seed(
        seed,
        engine,
        "satellite_launch_slot",
        ("confirmed", "manifested", "flown"),
        satellite_consignment=pid,
        mass_grams=500000,
        slot_cents=9000000,
    )
    _seed(
        seed,
        engine,
        "satellite_launch_slot",
        ("confirmed", "manifested"),
        satellite_consignment=pid,
        mass_grams=300000,
        slot_cents=6000000,
    )
    _seed(
        seed,
        engine,
        "satellite_propellant_drum",
        ("filled", "certified", "delivered"),
        satellite_consignment=pid,
        drum_count=4,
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
    parent = seed(
        "traction_battery_consignment",
        reference="TB-1",
        chemistry="lfp",
        form_factor="pack",
        unit_count=200,
    )
    pid = parent["id"]
    _seed(
        seed,
        engine,
        "traction_battery_quarantine",
        ("isolated",),
        traction_battery_consignment=pid,
        quarantined_units=10,
        quarantine_cents=25000,
    )
    _seed(
        seed,
        engine,
        "traction_battery_quarantine",
        ("isolated", "assessed"),
        traction_battery_consignment=pid,
        quarantined_units=6,
        quarantine_cents=15000,
    )
    _seed(
        seed,
        engine,
        "traction_battery_second_life",
        ("tested", "graded"),
        traction_battery_consignment=pid,
        module_count=40,
    )
    _seed(
        seed,
        engine,
        "traction_battery_second_life",
        ("tested", "graded", "redeployed"),
        traction_battery_consignment=pid,
        module_count=30,
    )
    _seed(
        seed,
        engine,
        "traction_battery_second_life",
        ("tested", "graded", "rejected"),
        traction_battery_consignment=pid,
        module_count=99,
    )
    _seed(
        seed,
        engine,
        "traction_battery_recycling_batch",
        ("sorted", "discharged", "shredded", "refined"),
        traction_battery_consignment=pid,
        batch_weight_grams=800000,
    )
    _seed(
        seed,
        engine,
        "traction_battery_return_shipment",
        ("collected", "in_transit", "received", "credited"),
        traction_battery_consignment=pid,
        pallet_count=12,
        return_cents=34000,
    )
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
    parent = seed(
        "hydrogen_consignment",
        reference="H2-1",
        carrier_form="compressed_gas",
        end_use="refuelling",
        vessel_count=8,
    )
    pid = parent["id"]
    _seed(
        seed,
        engine,
        "hydrogen_tube_trailer_inspection",
        ("inspected", "passed"),
        hydrogen_consignment=pid,
        defect_count=0,
    )
    _seed(
        seed,
        engine,
        "hydrogen_tube_trailer_inspection",
        ("inspected", "failed"),
        hydrogen_consignment=pid,
        defect_count=3,
    )
    _seed(
        seed,
        engine,
        "hydrogen_liquefaction_batch",
        ("liquefied", "stored", "loaded", "dispatched"),
        hydrogen_consignment=pid,
        feed_grams=900000,
    )
    _seed(
        seed,
        engine,
        "hydrogen_liquefaction_batch",
        ("liquefied", "stored"),
        hydrogen_consignment=pid,
        feed_grams=999,
    )
    _seed(
        seed,
        engine,
        "hydrogen_refuelling_delivery",
        ("routed", "delivered", "metered", "invoiced"),
        hydrogen_consignment=pid,
        dispensed_grams=450000,
        delivery_cents=72000,
    )
    _seed(
        seed,
        engine,
        "hydrogen_refuelling_delivery",
        ("routed", "delivered", "metered"),
        hydrogen_consignment=pid,
        dispensed_grams=50000,
        delivery_cents=8000,
    )
    _seed(
        seed,
        engine,
        "hydrogen_purity_certificate",
        ("analysed", "rejected"),
        hydrogen_consignment=pid,
        sampled_on="2027-01-10",
    )
    seed("hydrogen_purity_certificate", hydrogen_consignment=pid, sampled_on="2027-01-05")
    _seed(
        seed,
        engine,
        "hydrogen_purity_certificate",
        ("analysed",),
        hydrogen_consignment=pid,
        sampled_on="2027-12-01",
    )
    _seed(
        seed,
        engine,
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
