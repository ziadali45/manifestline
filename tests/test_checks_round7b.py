"""specialist reconciliation checks: seeded findings with exact details."""

from __future__ import annotations

from datetime import date
from typing import Any

from conftest import ACTOR, child_walker, seed_walk
from manifestline import checks_agri_health
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)


def _findings(engine: Engine, name: str) -> list[dict[str, Any]]:
    return checks_agri_health.REGISTRY[name](engine, ACTOR, TODAY)


def test_registry_names() -> None:
    assert sorted(checks_agri_health.REGISTRY) == [
        "clinical-trial-depot-pallets-exceed-shippers",
        "edible-oil-allocated-grams-exceed-parcel",
        "farm-machinery-delivered-units-exceed-consignment",
        "flexitank-discharged-grams-exceed-loaded",
        "frozen-meat-affected-cartons-exceed-consignment",
        "general-average-contribution-bp-exceeds-full",
        "nickel-packed-drums-short",
        "stone-stored-crates-exceed-consignment",
    ]


def test_farm_machinery_delivered_units_exceed_consignment(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine, seed, "farm_machinery_consignment", ("loaded",), reference="FRM-1", unit_count=14
    )
    walk = child_walker(engine, seed, "farm_machinery_consignment", parent["id"])
    walk("farm_machinery_dealer_delivery", "accepted", unit_count=9)
    walk("farm_machinery_dealer_delivery", "delivered", unit_count=6)
    walk("farm_machinery_dealer_delivery", "scheduled", unit_count=99)
    clean = seed_walk(
        engine, seed, "farm_machinery_consignment", ("loaded",), reference="FRM-2", unit_count=14
    )
    child_walker(engine, seed, "farm_machinery_consignment", clean["id"])(
        "farm_machinery_dealer_delivery", "accepted", unit_count=14
    )
    assert _findings(engine, "farm-machinery-delivered-units-exceed-consignment") == [
        {
            "check": "farm-machinery-delivered-units-exceed-consignment",
            "entity": "farm_machinery_consignment",
            "id": parent["id"],
            "detail": "dealer-delivered 15 units against 14 consigned",
        }
    ]


def test_clinical_trial_depot_pallets_exceed_shippers(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine, seed, "clinical_trial_shipment", ("packed",), reference="CLN-1", shipper_count=27
    )
    walk = child_walker(engine, seed, "clinical_trial_shipment", parent["id"])
    walk("clinical_trial_depot_receipt", "stored", pallet_count=20)
    walk("clinical_trial_depot_receipt", "released", pallet_count=8)
    walk("clinical_trial_depot_receipt", "expected", pallet_count=99)
    clean = seed_walk(
        engine, seed, "clinical_trial_shipment", ("packed",), reference="CLN-2", shipper_count=27
    )
    child_walker(engine, seed, "clinical_trial_shipment", clean["id"])(
        "clinical_trial_depot_receipt", "stored", pallet_count=27
    )
    assert _findings(engine, "clinical-trial-depot-pallets-exceed-shippers") == [
        {
            "check": "clinical-trial-depot-pallets-exceed-shippers",
            "entity": "clinical_trial_shipment",
            "id": parent["id"],
            "detail": "depot received 28 pallets from 27 shippers",
        }
    ]


def test_edible_oil_allocated_grams_exceed_parcel(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine,
        seed,
        "edible_oil_shipment",
        ("pumped",),
        reference="OIL-1",
        parcel_grams=42500000,
    )
    walk = child_walker(engine, seed, "edible_oil_shipment", parent["id"])
    walk("edible_oil_shore_tank_allocation", "stored", allocated_grams=30000000)
    walk("edible_oil_shore_tank_allocation", "receiving", allocated_grams=13000000)
    walk("edible_oil_shore_tank_allocation", "reserved", allocated_grams=99000000)
    clean = seed_walk(
        engine,
        seed,
        "edible_oil_shipment",
        ("pumped",),
        reference="OIL-2",
        parcel_grams=42500000,
    )
    child_walker(engine, seed, "edible_oil_shipment", clean["id"])(
        "edible_oil_shore_tank_allocation", "stored", allocated_grams=42500000
    )
    assert _findings(engine, "edible-oil-allocated-grams-exceed-parcel") == [
        {
            "check": "edible-oil-allocated-grams-exceed-parcel",
            "entity": "edible_oil_shipment",
            "id": parent["id"],
            "detail": "shore tanks allocated 43000000g against a 42500000g parcel",
        }
    ]


def test_flexitank_discharged_grams_exceed_loaded(engine: Engine, seed) -> None:
    parent = seed("flexitank_shipment", reference="FLX-1")
    walk = child_walker(engine, seed, "flexitank_shipment", parent["id"])
    walk("flexitank_loading_record", "sealed", loaded_grams=380000000)
    walk("flexitank_loading_record", "loading", loaded_grams=99000000)
    walk("flexitank_discharge_record", "heel_measured", discharged_grams=390000000)
    walk("flexitank_discharge_record", "connected", discharged_grams=99000000)
    clean = seed("flexitank_shipment", reference="FLX-2")
    clean_walk = child_walker(engine, seed, "flexitank_shipment", clean["id"])
    clean_walk("flexitank_loading_record", "loaded", loaded_grams=100000000)
    clean_walk("flexitank_discharge_record", "discharged", discharged_grams=100000000)
    assert _findings(engine, "flexitank-discharged-grams-exceed-loaded") == [
        {
            "check": "flexitank-discharged-grams-exceed-loaded",
            "entity": "flexitank_shipment",
            "id": parent["id"],
            "detail": "discharged 390000000g against 380000000g loaded",
        }
    ]


def test_frozen_meat_affected_cartons_exceed_consignment(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine,
        seed,
        "frozen_meat_consignment",
        ("loaded",),
        reference="MEA-1",
        carton_count=2400,
    )
    walk = child_walker(engine, seed, "frozen_meat_consignment", parent["id"])
    walk("frozen_meat_temperature_excursion", "failed", affected_cartons=1500)
    walk("frozen_meat_temperature_excursion", "condemned", affected_cartons=1000)
    walk("frozen_meat_temperature_excursion", "detected", affected_cartons=999)
    clean = seed_walk(
        engine,
        seed,
        "frozen_meat_consignment",
        ("loaded",),
        reference="MEA-2",
        carton_count=2400,
    )
    child_walker(engine, seed, "frozen_meat_consignment", clean["id"])(
        "frozen_meat_temperature_excursion", "failed", affected_cartons=100
    )
    assert _findings(engine, "frozen-meat-affected-cartons-exceed-consignment") == [
        {
            "check": "frozen-meat-affected-cartons-exceed-consignment",
            "entity": "frozen_meat_consignment",
            "id": parent["id"],
            "detail": "excursions affected 2500 cartons of 2400 consigned",
        }
    ]


def test_general_average_contribution_bp_exceeds_full(engine: Engine, seed) -> None:
    parent = seed("general_average_case", reference="GAV-1")
    walk = child_walker(engine, seed, "general_average_case", parent["id"])
    walk("general_average_contribution", "invoiced", contribution_bp=6200)
    walk("general_average_contribution", "paid", contribution_bp=4100)
    walk("general_average_contribution", "written_off", contribution_bp=999)
    clean = seed("general_average_case", reference="GAV-2")
    clean_walk = child_walker(engine, seed, "general_average_case", clean["id"])
    clean_walk("general_average_contribution", "assessed", contribution_bp=6000)
    clean_walk("general_average_contribution", "invoiced", contribution_bp=4000)
    assert _findings(engine, "general-average-contribution-bp-exceeds-full") == [
        {
            "check": "general-average-contribution-bp-exceeds-full",
            "entity": "general_average_case",
            "id": parent["id"],
            "detail": "assessed contributions total 10300bp over a full 10000bp apportionment",
        }
    ]


def test_stone_stored_crates_exceed_consignment(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine, seed, "stone_consignment", ("loaded",), reference="STN-1", crate_count=80
    )
    walk = child_walker(engine, seed, "stone_consignment", parent["id"])
    walk("stone_warehouse_receipt", "stored", crate_count=70)
    walk("stone_warehouse_receipt", "received", crate_count=15)
    walk("stone_warehouse_receipt", "expected", crate_count=999)
    clean = seed_walk(
        engine, seed, "stone_consignment", ("loaded",), reference="STN-2", crate_count=80
    )
    child_walker(engine, seed, "stone_consignment", clean["id"])(
        "stone_warehouse_receipt", "stored", crate_count=80
    )
    assert _findings(engine, "stone-stored-crates-exceed-consignment") == [
        {
            "check": "stone-stored-crates-exceed-consignment",
            "entity": "stone_consignment",
            "id": parent["id"],
            "detail": "stored 85 crates against 80 consigned",
        }
    ]


def test_nickel_packed_drums_short(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine,
        seed,
        "nickel_consignment",
        ("loaded", "in_transit", "delivered"),
        reference="NIC-1",
        drum_count=1200,
    )
    walk = child_walker(engine, seed, "nickel_consignment", parent["id"])
    walk("nickel_drum_pack", "despatched", drum_count=1000)
    walk("nickel_drum_pack", "planned", drum_count=999)
    clean = seed_walk(
        engine,
        seed,
        "nickel_consignment",
        ("loaded", "in_transit", "delivered"),
        reference="NIC-2",
        drum_count=1200,
    )
    child_walker(engine, seed, "nickel_consignment", clean["id"])(
        "nickel_drum_pack", "delivered", drum_count=1200
    )
    assert _findings(engine, "nickel-packed-drums-short") == [
        {
            "check": "nickel-packed-drums-short",
            "entity": "nickel_consignment",
            "id": parent["id"],
            "detail": "packed 1000 of 1200 drums",
        }
    ]


def test_checks_empty_when_clean(engine: Engine, seed) -> None:
    assert len(checks_agri_health.REGISTRY) == 8
    assert {name: _findings(engine, name) for name in checks_agri_health.REGISTRY} == {
        name: [] for name in checks_agri_health.REGISTRY
    }
