"""Specialist analytics: exact aggregates over seeded rows."""

from __future__ import annotations

from typing import Any

from conftest import ACTOR
from manifestline import analytics_specialist as ana
from manifestline.engine import Engine


def _seed(seed: Any, engine: Engine, entity: str, states: tuple[str, ...], **fields: Any) -> dict:
    row = seed(entity, **fields)
    for state in states:
        engine.transition(ACTOR, entity, row["id"], state)
    return row


def test_cement_aggregates_health(engine: Engine, seed) -> None:
    parent = seed(
        "cement_consignment",
        reference="CC-1",
        material="cement",
        grade="c30",
        load_grams=1000000,
        freight_cents=200000,
    )
    _seed(
        seed,
        engine,
        "cement_consignment",
        ("cancelled",),
        reference="CC-2",
        material="aggregate",
        grade="m20",
        load_grams=500000,
        freight_cents=100000,
    )
    pid = parent["id"]
    _seed(
        seed,
        engine,
        "cement_silo_allocation",
        ("filled",),
        cement_consignment=pid,
        allocated_grams=600000,
    )
    _seed(
        seed,
        engine,
        "cement_silo_allocation",
        ("filled", "drawn"),
        cement_consignment=pid,
        allocated_grams=200000,
    )
    _seed(
        seed,
        engine,
        "aggregate_quality_test",
        ("tested", "passed"),
        cement_consignment=pid,
        test_type="slump",
    )
    _seed(
        seed,
        engine,
        "aggregate_quality_test",
        ("tested", "failed"),
        cement_consignment=pid,
        test_type="compressive",
    )
    _seed(
        seed,
        engine,
        "cement_bagging_run",
        ("bagging", "palletised", "stored", "shipped"),
        cement_consignment=pid,
        bag_count=400,
    )
    _seed(
        seed,
        engine,
        "aggregate_weighbridge_ticket",
        ("weighed", "verified", "disputed"),
        cement_consignment=pid,
    )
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
    parent = seed(
        "film_shipment", reference="FS-1", department="camera", case_count=24, freight_cents=300000
    )
    _seed(
        seed,
        engine,
        "film_shipment",
        ("cancelled",),
        reference="FS-2",
        department="lighting",
        case_count=10,
        freight_cents=100000,
    )
    pid = parent["id"]
    _seed(
        seed,
        engine,
        "film_camera_package",
        ("checked_out", "on_set"),
        film_shipment=pid,
        format="digital",
        rental_cents=50000,
    )
    _seed(
        seed,
        engine,
        "film_camera_package",
        ("checked_out", "on_set", "returned"),
        film_shipment=pid,
        format="film_35mm",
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
    )
    _seed(seed, engine, "film_dailies_transfer", ("ingested", "failed"), film_shipment=pid)
    _seed(
        seed,
        engine,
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
    parent = seed(
        "sports_event_consignment",
        reference="SE-1",
        discipline="athletics",
        crate_count=40,
        freight_cents=500000,
    )
    _seed(
        seed,
        engine,
        "sports_event_consignment",
        ("cancelled",),
        reference="SE-2",
        discipline="football",
        crate_count=20,
        freight_cents=200000,
    )
    pid = parent["id"]
    _seed(
        seed,
        engine,
        "sports_timing_system",
        ("installed", "calibrated", "live"),
        sports_event_consignment=pid,
        system_type="photo_finish",
    )
    seed("sports_timing_system", sports_event_consignment=pid, system_type="transponder")
    _seed(
        seed,
        engine,
        "sports_anti_doping_kit",
        ("collected", "sealed"),
        sports_event_consignment=pid,
        sample_type="urine",
        sample_count=40,
    )
    _seed(
        seed,
        engine,
        "sports_anti_doping_kit",
        ("collected", "sealed", "lab_received", "analysed"),
        sports_event_consignment=pid,
        sample_type="blood",
        sample_count=60,
    )
    _seed(
        seed,
        engine,
        "sports_ticket_scanner_batch",
        ("distributed", "scanning"),
        sports_event_consignment=pid,
        scanner_count=18,
    )
    _seed(
        seed,
        engine,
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
    parent = seed(
        "orchestra_tour_consignment",
        reference="OT-1",
        ensemble="full_orchestra",
        case_count=60,
        freight_cents=700000,
    )
    _seed(
        seed,
        engine,
        "orchestra_tour_consignment",
        ("cancelled",),
        reference="OT-2",
        ensemble="chamber",
        case_count=20,
        freight_cents=200000,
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
    )
    _seed(
        seed,
        engine,
        "orchestra_rehearsal_booking",
        ("confirmed",),
        orchestra_tour_consignment=pid,
        hall_cents=90000,
    )
    _seed(
        seed,
        engine,
        "orchestra_tuning_service",
        ("attended", "tuned", "certified"),
        orchestra_tour_consignment=pid,
        piano_count=2,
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
    parent = seed(
        "motorsport_consignment",
        reference="MS-1",
        series="formula",
        cargo_kind="race_car",
        crate_count=30,
        freight_cents=800000,
    )
    _seed(
        seed,
        engine,
        "motorsport_consignment",
        ("cancelled",),
        reference="MS-2",
        series="rally",
        cargo_kind="spares",
        crate_count=10,
        freight_cents=100000,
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
        compound="soft",
        set_count=12,
    )
    seed("motorsport_tyre_set", motorsport_consignment=pid, compound="hard", set_count=99)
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
    parent = seed(
        "satellite_consignment",
        reference="SAT-1",
        mission_class="leo",
        payload_kind="satellite",
        module_count=3,
        freight_cents=2000000,
    )
    _seed(
        seed,
        engine,
        "satellite_consignment",
        ("cancelled",),
        reference="SAT-2",
        mission_class="geo",
        payload_kind="adapter",
        module_count=1,
        freight_cents=500000,
    )
    pid = parent["id"]
    _seed(
        seed,
        engine,
        "satellite_cleanroom_pack",
        ("purged", "sealed"),
        satellite_consignment=pid,
        cleanliness="iso5",
    )
    _seed(
        seed,
        engine,
        "satellite_cleanroom_pack",
        ("purged", "sealed", "opened"),
        satellite_consignment=pid,
        cleanliness="iso7",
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
        "satellite_launch_slot",
        ("confirmed", "manifested", "flown"),
        satellite_consignment=pid,
        vehicle="small_lift",
        mass_grams=500000,
    )
    _seed(
        seed,
        engine,
        "satellite_launch_slot",
        ("confirmed", "manifested"),
        satellite_consignment=pid,
        vehicle="medium_lift",
        mass_grams=300000,
    )
    _seed(
        seed,
        engine,
        "satellite_propellant_drum",
        ("filled", "certified", "delivered"),
        satellite_consignment=pid,
        propellant="hydrazine",
        drum_count=4,
    )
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
    parent = seed(
        "traction_battery_consignment",
        reference="TB-1",
        chemistry="lfp",
        form_factor="pack",
        unit_count=200,
        freight_cents=600000,
    )
    _seed(
        seed,
        engine,
        "traction_battery_consignment",
        ("cancelled",),
        reference="TB-2",
        chemistry="nmc",
        form_factor="module",
        unit_count=50,
        freight_cents=100000,
    )
    pid = parent["id"]
    _seed(
        seed,
        engine,
        "traction_battery_quarantine",
        ("isolated",),
        traction_battery_consignment=pid,
        damage_kind="swelling",
        quarantined_units=10,
    )
    _seed(
        seed,
        engine,
        "traction_battery_quarantine",
        ("isolated", "assessed"),
        traction_battery_consignment=pid,
        damage_kind="leak",
        quarantined_units=6,
    )
    _seed(
        seed,
        engine,
        "traction_battery_second_life",
        ("tested", "graded"),
        traction_battery_consignment=pid,
        grade="a",
    )
    _seed(
        seed,
        engine,
        "traction_battery_second_life",
        ("tested", "graded", "redeployed"),
        traction_battery_consignment=pid,
        grade="b",
    )
    _seed(
        seed,
        engine,
        "traction_battery_second_life",
        ("tested", "graded", "rejected"),
        traction_battery_consignment=pid,
        grade="reject",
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
    )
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
    parent = seed(
        "hydrogen_consignment",
        reference="H2-1",
        carrier_form="compressed_gas",
        end_use="refuelling",
        vessel_count=8,
        freight_cents=400000,
    )
    _seed(
        seed,
        engine,
        "hydrogen_consignment",
        ("cancelled",),
        reference="H2-2",
        carrier_form="liquid",
        end_use="industrial",
        vessel_count=4,
        freight_cents=100000,
    )
    pid = parent["id"]
    _seed(
        seed,
        engine,
        "hydrogen_tube_trailer_inspection",
        ("inspected", "passed"),
        hydrogen_consignment=pid,
    )
    _seed(
        seed,
        engine,
        "hydrogen_tube_trailer_inspection",
        ("inspected", "failed"),
        hydrogen_consignment=pid,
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
        "hydrogen_refuelling_delivery",
        ("routed", "delivered", "metered", "invoiced"),
        hydrogen_consignment=pid,
        station_name="Alpha",
        dispensed_grams=450000,
    )
    _seed(
        seed,
        engine,
        "hydrogen_refuelling_delivery",
        ("routed", "delivered", "metered"),
        hydrogen_consignment=pid,
        station_name="Beta",
        dispensed_grams=50000,
    )
    _seed(
        seed,
        engine,
        "hydrogen_purity_certificate",
        ("analysed", "certified"),
        hydrogen_consignment=pid,
        grade="fuel_cell",
    )
    _seed(
        seed,
        engine,
        "hydrogen_purity_certificate",
        ("analysed", "rejected"),
        hydrogen_consignment=pid,
        grade="industrial",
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
