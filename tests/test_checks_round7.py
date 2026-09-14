"""specialist reconciliation checks: seeded findings with exact details."""

from __future__ import annotations

from datetime import date
from typing import Any

from conftest import ACTOR, child_walker, seed_walk
from manifestline import checks_materials_trade
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)


def _findings(engine: Engine, name: str) -> list[dict[str, Any]]:
    return checks_materials_trade.REGISTRY[name](engine, ACTOR, TODAY)


def test_registry_names() -> None:
    assert sorted(checks_materials_trade.REGISTRY) == [
        "aluminium-shipped-bundles-exceed-booked",
        "cotton-stored-bales-exceed-contract",
        "cruise-loaded-lots-exceed-pallets",
        "glass-packed-crates-short",
        "produce-dispatched-crates-exceed-harvest",
        "steel-coil-weight-exceeds-shipment",
        "timber-received-logs-short",
        "wine-broken-bottles-exceed-shipment",
    ]


def test_steel_coil_weight_exceeds_shipment(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine, seed, "steel_shipment", ("loaded",), reference="STL-1", weight_grams=1000000
    )
    walk = child_walker(engine, seed, "steel_shipment", parent["id"])
    walk("steel_coil", "loaded", weight_grams=700000)
    walk("steel_coil", "delivered", weight_grams=400000)
    walk("steel_coil", "received", weight_grams=999999)
    clean = seed_walk(
        engine, seed, "steel_shipment", ("loaded",), reference="STL-2", weight_grams=2000000
    )
    child_walker(engine, seed, "steel_shipment", clean["id"])(
        "steel_coil", "loaded", weight_grams=1500000
    )
    assert _findings(engine, "steel-coil-weight-exceeds-shipment") == [
        {
            "check": "steel-coil-weight-exceeds-shipment",
            "entity": "steel_shipment",
            "id": parent["id"],
            "detail": "loaded coil weight 1100000g exceeds shipment weight 1000000g",
        }
    ]


def test_timber_received_logs_short(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine,
        seed,
        "timber_shipment",
        ("confirmed", "loaded", "delivered"),
        reference="TIM-1",
        log_count=2400,
    )
    walk = child_walker(engine, seed, "timber_shipment", parent["id"])
    walk("log_yard_receipt", "stored", received_log_count=1800)
    walk("log_yard_receipt", "booked", received_log_count=999)
    clean = seed_walk(
        engine,
        seed,
        "timber_shipment",
        ("confirmed", "loaded", "delivered"),
        reference="TIM-2",
        log_count=100,
    )
    child_walker(engine, seed, "timber_shipment", clean["id"])(
        "log_yard_receipt", "received", received_log_count=100
    )
    assert _findings(engine, "timber-received-logs-short") == [
        {
            "check": "timber-received-logs-short",
            "entity": "timber_shipment",
            "id": parent["id"],
            "detail": "received 1800 of 2400 logs",
        }
    ]


def test_produce_dispatched_crates_exceed_harvest(engine: Engine, seed) -> None:
    parent = seed("produce_shipment", reference="PRO-1")
    walk = child_walker(engine, seed, "produce_shipment", parent["id"])
    walk("produce_harvest_lot", "shipped", crate_count=1750)
    walk("produce_harvest_lot", "registered", crate_count=999)
    walk("produce_dispatch_note", "dispatched", crate_count=1900)
    walk("produce_dispatch_note", "drafted", crate_count=999)
    clean = seed("produce_shipment", reference="PRO-2")
    clean_walk = child_walker(engine, seed, "produce_shipment", clean["id"])
    clean_walk("produce_harvest_lot", "packed", crate_count=500)
    clean_walk("produce_dispatch_note", "arrived", crate_count=500)
    assert _findings(engine, "produce-dispatched-crates-exceed-harvest") == [
        {
            "check": "produce-dispatched-crates-exceed-harvest",
            "entity": "produce_shipment",
            "id": parent["id"],
            "detail": "dispatched 1900 crates against 1750 harvested",
        }
    ]


def test_wine_broken_bottles_exceed_shipment(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine, seed, "wine_shipment", ("packed",), reference="WIN-1", bottle_count=9600
    )
    walk = child_walker(engine, seed, "wine_shipment", parent["id"])
    walk("bottle_breakage_claim", "approved", broken_count=9000)
    walk("bottle_breakage_claim", "settled", broken_count=900)
    walk("bottle_breakage_claim", "raised", broken_count=999)
    clean = seed_walk(
        engine, seed, "wine_shipment", ("packed",), reference="WIN-2", bottle_count=9600
    )
    child_walker(engine, seed, "wine_shipment", clean["id"])(
        "bottle_breakage_claim", "approved", broken_count=120
    )
    assert _findings(engine, "wine-broken-bottles-exceed-shipment") == [
        {
            "check": "wine-broken-bottles-exceed-shipment",
            "entity": "wine_shipment",
            "id": parent["id"],
            "detail": "approved breakage 9900 bottles exceeds shipment 9600 bottles",
        }
    ]


def test_aluminium_shipped_bundles_exceed_booked(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine,
        seed,
        "aluminium_consignment",
        ("loaded",),
        reference="ALU-1",
        bundle_count=2,
    )
    walk = child_walker(engine, seed, "aluminium_consignment", parent["id"])
    for _ in range(3):
        walk("aluminium_ingot_bundle", "shipped")
    walk("aluminium_ingot_bundle", "assembled")
    clean = seed_walk(
        engine,
        seed,
        "aluminium_consignment",
        ("loaded",),
        reference="ALU-2",
        bundle_count=2,
    )
    clean_walk = child_walker(engine, seed, "aluminium_consignment", clean["id"])
    clean_walk("aluminium_ingot_bundle", "shipped")
    clean_walk("aluminium_ingot_bundle", "shipped")
    assert _findings(engine, "aluminium-shipped-bundles-exceed-booked") == [
        {
            "check": "aluminium-shipped-bundles-exceed-booked",
            "entity": "aluminium_consignment",
            "id": parent["id"],
            "detail": "shipped 3 bundles against 2 booked",
        }
    ]


def test_cotton_stored_bales_exceed_contract(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine, seed, "cotton_contract", ("allocated",), reference="COT-1", bale_count=480
    )
    walk = child_walker(engine, seed, "cotton_contract", parent["id"])
    walk("cotton_warehouse_receipt", "stored", bale_count=400)
    walk("cotton_warehouse_receipt", "released", bale_count=120)
    walk("cotton_warehouse_receipt", "expected", bale_count=999)
    clean = seed_walk(
        engine, seed, "cotton_contract", ("allocated",), reference="COT-2", bale_count=480
    )
    child_walker(engine, seed, "cotton_contract", clean["id"])(
        "cotton_warehouse_receipt", "stored", bale_count=480
    )
    assert _findings(engine, "cotton-stored-bales-exceed-contract") == [
        {
            "check": "cotton-stored-bales-exceed-contract",
            "entity": "cotton_contract",
            "id": parent["id"],
            "detail": "stored 520 bales against 480 contracted",
        }
    ]


def test_glass_packed_crates_short(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine,
        seed,
        "glass_ceramic_consignment",
        ("packed", "in_transit"),
        reference="GLS-1",
        crate_count=320,
    )
    walk = child_walker(engine, seed, "glass_ceramic_consignment", parent["id"])
    walk("glass_ceramic_crate_pack", "shipped", crate_count=288)
    walk("glass_ceramic_crate_pack", "planned", crate_count=999)
    clean = seed_walk(
        engine,
        seed,
        "glass_ceramic_consignment",
        ("packed", "in_transit"),
        reference="GLS-2",
        crate_count=100,
    )
    child_walker(engine, seed, "glass_ceramic_consignment", clean["id"])(
        "glass_ceramic_crate_pack", "sealed", crate_count=100
    )
    assert _findings(engine, "glass-packed-crates-short") == [
        {
            "check": "glass-packed-crates-short",
            "entity": "glass_ceramic_consignment",
            "id": parent["id"],
            "detail": "packed 288 of 320 crates",
        }
    ]


def test_cruise_loaded_lots_exceed_pallets(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine,
        seed,
        "cruise_supply_order",
        ("confirmed", "loaded"),
        reference="CRU-1",
        pallet_count=2,
    )
    walk = child_walker(engine, seed, "cruise_supply_order", parent["id"])
    walk("cruise_supply_provision_lot", "loaded")
    walk("cruise_supply_provision_lot", "accepted")
    walk("cruise_supply_provision_lot", "loaded")
    walk("cruise_supply_provision_lot", "picked")
    clean = seed_walk(
        engine,
        seed,
        "cruise_supply_order",
        ("confirmed", "loaded"),
        reference="CRU-2",
        pallet_count=2,
    )
    clean_walk = child_walker(engine, seed, "cruise_supply_order", clean["id"])
    clean_walk("cruise_supply_provision_lot", "loaded")
    clean_walk("cruise_supply_provision_lot", "accepted")
    assert _findings(engine, "cruise-loaded-lots-exceed-pallets") == [
        {
            "check": "cruise-loaded-lots-exceed-pallets",
            "entity": "cruise_supply_order",
            "id": parent["id"],
            "detail": "loaded 3 provision lots on 2 pallets",
        }
    ]


def test_checks_empty_when_clean(engine: Engine, seed) -> None:
    assert len(checks_materials_trade.REGISTRY) == 8
    assert {name: _findings(engine, name) for name in checks_materials_trade.REGISTRY} == {
        name: [] for name in checks_materials_trade.REGISTRY
    }
