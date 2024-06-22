"""Shared specialist scenario builders for the services and analytics tests.

Each builder seeds the common core both suites assert on: the primary
parent, its cancelled counterpart, and the child rows both the position
and the aggregates read, carrying the union of the fields either side
checks. Rows only one suite seeds are added by that test via ``add``.
"""

from __future__ import annotations

from typing import Any

from conftest import ACTOR
from manifestline.engine import Engine


def add(
    engine: Engine, seed: Any, entity: str, states: tuple[str, ...] = (), **fields: Any
) -> dict:
    """Seed one row and walk it through ``states``."""
    row = seed(entity, **fields)
    for state in states:
        engine.transition(ACTOR, entity, row["id"], state)
    return row


def cement_scenario(engine: Engine, seed: Any) -> str:
    """Cement consignment with silos, quality tests, bagging and a ticket."""
    parent = seed(
        "cement_consignment",
        reference="CC-1",
        material="cement",
        grade="c30",
        load_grams=1000000,
        freight_cents=200000,
    )
    add(
        engine,
        seed,
        "cement_consignment",
        ("cancelled",),
        reference="CC-2",
        material="aggregate",
        grade="m20",
        load_grams=500000,
        freight_cents=100000,
    )
    pid = parent["id"]
    for entity, states, fields in (
        (
            "cement_silo_allocation",
            ("filled",),
            {"cement_consignment": pid, "capacity_grams": 800000, "allocated_grams": 600000},
        ),
        (
            "cement_silo_allocation",
            ("filled", "drawn"),
            {"cement_consignment": pid, "capacity_grams": 200000, "allocated_grams": 200000},
        ),
        (
            "aggregate_quality_test",
            ("tested", "passed"),
            {"cement_consignment": pid, "test_type": "slump"},
        ),
        (
            "aggregate_quality_test",
            ("tested", "failed"),
            {"cement_consignment": pid, "test_type": "compressive"},
        ),
        (
            "cement_bagging_run",
            ("bagging", "palletised", "stored", "shipped"),
            {"cement_consignment": pid, "bag_count": 400, "bagging_cents": 12000},
        ),
        (
            "aggregate_weighbridge_ticket",
            ("weighed", "verified", "disputed"),
            {"cement_consignment": pid},
        ),
    ):
        add(engine, seed, entity, states, **fields)
    return pid


def film_scenario(engine: Engine, seed: Any) -> str:
    """Film shipment with camera packages, a permit, catering and dailies."""
    parent = seed(
        "film_shipment", reference="FS-1", department="camera", case_count=24, freight_cents=300000
    )
    add(
        engine,
        seed,
        "film_shipment",
        ("cancelled",),
        reference="FS-2",
        department="lighting",
        case_count=10,
        freight_cents=100000,
    )
    pid = parent["id"]
    for entity, states, fields in (
        (
            "film_camera_package",
            ("checked_out", "on_set"),
            {"film_shipment": pid, "lens_count": 6, "rental_cents": 50000, "format": "digital"},
        ),
        (
            "film_camera_package",
            ("checked_out", "on_set", "returned"),
            {"film_shipment": pid, "lens_count": 4, "rental_cents": 30000, "format": "film_35mm"},
        ),
        ("film_location_permit", ("reviewed", "approved", "active"), {"film_shipment": pid}),
        (
            "film_set_catering_run",
            ("prepared", "delivered", "served"),
            {"film_shipment": pid, "meal_count": 120, "catering_cents": 45000},
        ),
        ("film_dailies_transfer", ("ingested", "failed"), {"film_shipment": pid}),
    ):
        add(engine, seed, entity, states, **fields)
    return pid


def sports_scenario(engine: Engine, seed: Any) -> str:
    """Sports event consignment with timing, doping kits and scanners."""
    parent = seed(
        "sports_event_consignment",
        reference="SE-1",
        discipline="athletics",
        crate_count=40,
        freight_cents=500000,
    )
    add(
        engine,
        seed,
        "sports_event_consignment",
        ("cancelled",),
        reference="SE-2",
        discipline="football",
        crate_count=20,
        freight_cents=200000,
    )
    pid = parent["id"]
    add(
        engine,
        seed,
        "sports_timing_system",
        ("installed", "calibrated", "live"),
        sports_event_consignment=pid,
        sensor_count=32,
        system_type="photo_finish",
    )
    seed(
        "sports_timing_system",
        sports_event_consignment=pid,
        sensor_count=99,
        system_type="transponder",
    )
    for entity, states, fields in (
        (
            "sports_anti_doping_kit",
            ("collected", "sealed"),
            {"sports_event_consignment": pid, "sample_count": 40, "sample_type": "urine"},
        ),
        (
            "sports_anti_doping_kit",
            ("collected", "sealed", "lab_received", "analysed"),
            {"sports_event_consignment": pid, "sample_count": 60, "sample_type": "blood"},
        ),
        (
            "sports_ticket_scanner_batch",
            ("distributed", "scanning"),
            {"sports_event_consignment": pid, "scanner_count": 18, "gate_count": 6},
        ),
    ):
        add(engine, seed, entity, states, **fields)
    return pid


def orchestra_scenario(engine: Engine, seed: Any) -> str:
    """Orchestra tour consignment with cases, sheet music and tuning."""
    parent = seed(
        "orchestra_tour_consignment",
        reference="OT-1",
        ensemble="full_orchestra",
        case_count=60,
        freight_cents=700000,
    )
    add(
        engine,
        seed,
        "orchestra_tour_consignment",
        ("cancelled",),
        reference="OT-2",
        ensemble="chamber",
        case_count=20,
        freight_cents=200000,
    )
    pid = parent["id"]
    for entity, states, fields in (
        (
            "orchestra_instrument_case",
            ("packed", "loaded", "unloaded", "checked"),
            {"orchestra_tour_consignment": pid},
        ),
        ("orchestra_instrument_case", ("packed",), {"orchestra_tour_consignment": pid}),
        (
            "orchestra_sheet_music_set",
            ("shipped", "distributed"),
            {"orchestra_tour_consignment": pid, "part_count": 48},
        ),
        (
            "orchestra_sheet_music_set",
            ("shipped", "distributed", "collected"),
            {"orchestra_tour_consignment": pid, "part_count": 32},
        ),
        (
            "orchestra_musician_transfer",
            ("boarding", "en_route", "arrived"),
            {"orchestra_tour_consignment": pid, "musician_count": 56},
        ),
        (
            "orchestra_tuning_service",
            ("attended", "tuned", "certified"),
            {"orchestra_tour_consignment": pid, "piano_count": 2, "tuning_cents": 18000},
        ),
    ):
        add(engine, seed, entity, states, **fields)
    return pid


def motorsport_scenario(engine: Engine, seed: Any) -> str:
    """Motorsport consignment with carnets, tyres, spares and a return leg."""
    parent = seed(
        "motorsport_consignment",
        reference="MS-1",
        series="formula",
        cargo_kind="race_car",
        crate_count=30,
        freight_cents=800000,
    )
    add(
        engine,
        seed,
        "motorsport_consignment",
        ("cancelled",),
        reference="MS-2",
        series="rally",
        cargo_kind="spares",
        crate_count=10,
        freight_cents=100000,
    )
    pid = parent["id"]
    for entity, states, fields in (
        (
            "motorsport_carnet",
            ("lodged", "endorsed"),
            {"motorsport_consignment": pid, "guarantee_cents": 900000},
        ),
        (
            "motorsport_carnet",
            ("lodged", "expired"),
            {"motorsport_consignment": pid, "guarantee_cents": 111},
        ),
        (
            "motorsport_tyre_set",
            ("shipped", "fitted"),
            {"motorsport_consignment": pid, "compound": "soft", "set_count": 12},
        ),
    ):
        add(engine, seed, entity, states, **fields)
    seed("motorsport_tyre_set", motorsport_consignment=pid, compound="hard", set_count=99)
    for entity, states, fields in (
        (
            "motorsport_spares_case",
            ("checked", "dispatched", "received"),
            {"motorsport_consignment": pid, "part_count": 70},
        ),
        (
            "motorsport_spares_case",
            ("checked", "dispatched", "received", "restocked"),
            {"motorsport_consignment": pid, "part_count": 30},
        ),
        (
            "motorsport_return_leg",
            ("booked", "loaded", "in_transit", "closed"),
            {"motorsport_consignment": pid, "damage_count": 3},
        ),
    ):
        add(engine, seed, entity, states, **fields)
    return pid


def satellite_scenario(engine: Engine, seed: Any) -> str:
    """Satellite consignment with cleanroom packs, loggers and launch slots."""
    parent = seed(
        "satellite_consignment",
        reference="SAT-1",
        mission_class="leo",
        payload_kind="satellite",
        module_count=3,
        freight_cents=2000000,
    )
    add(
        engine,
        seed,
        "satellite_consignment",
        ("cancelled",),
        reference="SAT-2",
        mission_class="geo",
        payload_kind="adapter",
        module_count=1,
        freight_cents=500000,
    )
    pid = parent["id"]
    for entity, states, fields in (
        (
            "satellite_cleanroom_pack",
            ("purged", "sealed"),
            {"satellite_consignment": pid, "bag_count": 8, "cleanliness": "iso5"},
        ),
        (
            "satellite_cleanroom_pack",
            ("purged", "sealed", "opened"),
            {"satellite_consignment": pid, "bag_count": 99, "cleanliness": "iso7"},
        ),
        (
            "satellite_shock_logger",
            ("recording", "downloaded", "reviewed"),
            {"satellite_consignment": pid, "alarm_count": 2},
        ),
        (
            "satellite_launch_slot",
            ("confirmed", "manifested", "flown"),
            {
                "satellite_consignment": pid,
                "vehicle": "small_lift",
                "mass_grams": 500000,
                "slot_cents": 9000000,
            },
        ),
        (
            "satellite_launch_slot",
            ("confirmed", "manifested"),
            {
                "satellite_consignment": pid,
                "vehicle": "medium_lift",
                "mass_grams": 300000,
                "slot_cents": 6000000,
            },
        ),
        (
            "satellite_propellant_drum",
            ("filled", "certified", "delivered"),
            {"satellite_consignment": pid, "propellant": "hydrazine", "drum_count": 4},
        ),
    ):
        add(engine, seed, entity, states, **fields)
    return pid


def battery_scenario(engine: Engine, seed: Any) -> str:
    """Traction battery consignment with quarantine and second-life rows."""
    parent = seed(
        "traction_battery_consignment",
        reference="TB-1",
        chemistry="lfp",
        form_factor="pack",
        unit_count=200,
        freight_cents=600000,
    )
    add(
        engine,
        seed,
        "traction_battery_consignment",
        ("cancelled",),
        reference="TB-2",
        chemistry="nmc",
        form_factor="module",
        unit_count=50,
        freight_cents=100000,
    )
    pid = parent["id"]
    for entity, states, fields in (
        (
            "traction_battery_quarantine",
            ("isolated",),
            {
                "traction_battery_consignment": pid,
                "damage_kind": "swelling",
                "quarantined_units": 10,
                "quarantine_cents": 25000,
            },
        ),
        (
            "traction_battery_quarantine",
            ("isolated", "assessed"),
            {
                "traction_battery_consignment": pid,
                "damage_kind": "leak",
                "quarantined_units": 6,
                "quarantine_cents": 15000,
            },
        ),
        (
            "traction_battery_second_life",
            ("tested", "graded"),
            {"traction_battery_consignment": pid, "module_count": 40, "grade": "a"},
        ),
        (
            "traction_battery_second_life",
            ("tested", "graded", "redeployed"),
            {"traction_battery_consignment": pid, "module_count": 30, "grade": "b"},
        ),
        (
            "traction_battery_second_life",
            ("tested", "graded", "rejected"),
            {"traction_battery_consignment": pid, "module_count": 99, "grade": "reject"},
        ),
        (
            "traction_battery_recycling_batch",
            ("sorted", "discharged", "shredded", "refined"),
            {"traction_battery_consignment": pid, "batch_weight_grams": 800000},
        ),
        (
            "traction_battery_return_shipment",
            ("collected", "in_transit", "received", "credited"),
            {"traction_battery_consignment": pid, "pallet_count": 12, "return_cents": 34000},
        ),
    ):
        add(engine, seed, entity, states, **fields)
    return pid


def hydrogen_scenario(engine: Engine, seed: Any) -> str:
    """Hydrogen consignment with inspections, deliveries and a purity row."""
    parent = seed(
        "hydrogen_consignment",
        reference="H2-1",
        carrier_form="compressed_gas",
        end_use="refuelling",
        vessel_count=8,
        freight_cents=400000,
    )
    add(
        engine,
        seed,
        "hydrogen_consignment",
        ("cancelled",),
        reference="H2-2",
        carrier_form="liquid",
        end_use="industrial",
        vessel_count=4,
        freight_cents=100000,
    )
    pid = parent["id"]
    for entity, states, fields in (
        (
            "hydrogen_tube_trailer_inspection",
            ("inspected", "passed"),
            {"hydrogen_consignment": pid, "defect_count": 0},
        ),
        (
            "hydrogen_tube_trailer_inspection",
            ("inspected", "failed"),
            {"hydrogen_consignment": pid, "defect_count": 3},
        ),
        (
            "hydrogen_liquefaction_batch",
            ("liquefied", "stored", "loaded", "dispatched"),
            {"hydrogen_consignment": pid, "feed_grams": 900000},
        ),
        (
            "hydrogen_refuelling_delivery",
            ("routed", "delivered", "metered", "invoiced"),
            {
                "hydrogen_consignment": pid,
                "station_name": "Alpha",
                "dispensed_grams": 450000,
                "delivery_cents": 72000,
            },
        ),
        (
            "hydrogen_refuelling_delivery",
            ("routed", "delivered", "metered"),
            {
                "hydrogen_consignment": pid,
                "station_name": "Beta",
                "dispensed_grams": 50000,
                "delivery_cents": 8000,
            },
        ),
        (
            "hydrogen_purity_certificate",
            ("analysed", "rejected"),
            {"hydrogen_consignment": pid, "sampled_on": "2027-01-10", "grade": "industrial"},
        ),
    ):
        add(engine, seed, entity, states, **fields)
    return pid
