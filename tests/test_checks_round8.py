"""specialist reconciliation checks: seeded findings with exact details."""

from __future__ import annotations

from datetime import date
from typing import Any

from conftest import ACTOR, child_walker, seed_walk
from manifestline import checks_battery_minerals
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)


def _findings(engine: Engine, name: str) -> list[dict[str, Any]]:
    return checks_battery_minerals.REGISTRY[name](engine, ACTOR, TODAY)


def test_registry_names() -> None:
    assert sorted(checks_battery_minerals.REGISTRY) == [
        "ammonia-lot-tanks-short",
        "copper-concentrate-smelter-wagons-short",
        "graphite-lot-bags-short",
        "gypsum-lot-wagons-exceed-consignment",
        "lithium-isotank-containers-exceed-tankers",
        "manganese-stockyard-piles-exceed-holds",
        "methanol-vapour-recovery-bp-exceeds-full",
        "phosphate-lot-parcels-exceed-consignment",
        "potash-concentrate-grams-exceed-feed",
        "rare-earth-bonded-drums-exceed-consignment",
        "salt-stockpile-piles-exceed-holds",
        "soda-ash-bagged-bags-short",
    ]


def test_lithium_isotank_containers_exceed_tankers(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine, seed, "lithium_brine_consignment", ("pumped",), reference="LIT-1", tanker_count=12
    )
    walk = child_walker(engine, seed, "lithium_brine_consignment", parent["id"])
    walk("lithium_isotank_loading_order", "sealed", container_count=7)
    walk("lithium_isotank_loading_order", "despatched", container_count=6)
    walk("lithium_isotank_loading_order", "requested", container_count=99)
    clean = seed_walk(
        engine, seed, "lithium_brine_consignment", ("pumped",), reference="LIT-2", tanker_count=12
    )
    child_walker(engine, seed, "lithium_brine_consignment", clean["id"])(
        "lithium_isotank_loading_order", "filled", container_count=12
    )
    assert _findings(engine, "lithium-isotank-containers-exceed-tankers") == [
        {
            "check": "lithium-isotank-containers-exceed-tankers",
            "entity": "lithium_brine_consignment",
            "id": parent["id"],
            "detail": "isotank orders filled 13 containers against 12 tankers nominated",
        }
    ]


def test_rare_earth_bonded_drums_exceed_consignment(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine, seed, "rare_earth_consignment", ("packed",), reference="REE-1", drum_count=480
    )
    walk = child_walker(engine, seed, "rare_earth_consignment", parent["id"])
    walk("rare_earth_bonded_warehouse_receipt", "stored", drum_count=300)
    walk("rare_earth_bonded_warehouse_receipt", "released", drum_count=190)
    walk("rare_earth_bonded_warehouse_receipt", "expected", drum_count=99)
    clean = seed_walk(
        engine, seed, "rare_earth_consignment", ("packed",), reference="REE-2", drum_count=480
    )
    child_walker(engine, seed, "rare_earth_consignment", clean["id"])(
        "rare_earth_bonded_warehouse_receipt", "stored", drum_count=480
    )
    assert _findings(engine, "rare-earth-bonded-drums-exceed-consignment") == [
        {
            "check": "rare-earth-bonded-drums-exceed-consignment",
            "entity": "rare_earth_consignment",
            "id": parent["id"],
            "detail": "bonded warehouse holds 490 drums against 480 consigned",
        }
    ]


def test_graphite_lot_bags_short(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine,
        seed,
        "graphite_consignment",
        ("bagged", "shipped", "delivered"),
        reference="GRA-1",
        bag_count=2000,
    )
    walk = child_walker(engine, seed, "graphite_consignment", parent["id"])
    walk("graphite_flake_lot", "palletised", bag_count=1200)
    walk("graphite_flake_lot", "shipped", bag_count=600)
    walk("graphite_flake_lot", "screened", bag_count=999)
    clean = seed_walk(
        engine,
        seed,
        "graphite_consignment",
        ("bagged", "shipped", "delivered"),
        reference="GRA-2",
        bag_count=2000,
    )
    child_walker(engine, seed, "graphite_consignment", clean["id"])(
        "graphite_flake_lot", "shipped", bag_count=2000
    )
    assert _findings(engine, "graphite-lot-bags-short") == [
        {
            "check": "graphite-lot-bags-short",
            "entity": "graphite_consignment",
            "id": parent["id"],
            "detail": "flake lots packed 1800 of 2000 bags",
        }
    ]


def test_phosphate_lot_parcels_exceed_consignment(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine, seed, "phosphate_consignment", ("loaded",), reference="PHO-1", parcel_count=36
    )
    walk = child_walker(engine, seed, "phosphate_consignment", parent["id"])
    walk("phosphate_rock_lot", "loaded", parcel_count=20)
    walk("phosphate_rock_lot", "shipped", parcel_count=17)
    walk("phosphate_rock_lot", "crushed", parcel_count=99)
    clean = seed_walk(
        engine, seed, "phosphate_consignment", ("loaded",), reference="PHO-2", parcel_count=36
    )
    child_walker(engine, seed, "phosphate_consignment", clean["id"])(
        "phosphate_rock_lot", "loaded", parcel_count=36
    )
    assert _findings(engine, "phosphate-lot-parcels-exceed-consignment") == [
        {
            "check": "phosphate-lot-parcels-exceed-consignment",
            "entity": "phosphate_consignment",
            "id": parent["id"],
            "detail": "rock lots loaded 37 parcels against 36 contracted",
        }
    ]


def test_potash_concentrate_grams_exceed_feed(engine: Engine, seed) -> None:
    parent = seed("potash_consignment", reference="POT-1")
    walk = child_walker(engine, seed, "potash_consignment", parent["id"])
    walk("potash_flotation_run", "dried", feed_grams=900000, concentrate_grams=950000)
    walk("potash_flotation_run", "floated", feed_grams=100000, concentrate_grams=80000)
    walk("potash_flotation_run", "conditioning", feed_grams=1, concentrate_grams=999999)
    clean = seed("potash_consignment", reference="POT-2")
    child_walker(engine, seed, "potash_consignment", clean["id"])(
        "potash_flotation_run", "dried", feed_grams=1000000, concentrate_grams=620000
    )
    assert _findings(engine, "potash-concentrate-grams-exceed-feed") == [
        {
            "check": "potash-concentrate-grams-exceed-feed",
            "entity": "potash_consignment",
            "id": parent["id"],
            "detail": "floated 1030000g of concentrate from 1000000g of feed",
        }
    ]


def test_ammonia_lot_tanks_short(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine,
        seed,
        "ammonia_consignment",
        ("loaded", "shipped", "delivered"),
        reference="AMM-1",
        tank_count=8,
    )
    walk = child_walker(engine, seed, "ammonia_consignment", parent["id"])
    walk("ammonia_refrigerated_lot", "shipped", tank_count=5)
    walk("ammonia_refrigerated_lot", "loaded", tank_count=2)
    walk("ammonia_refrigerated_lot", "cooled", tank_count=99)
    clean = seed_walk(
        engine,
        seed,
        "ammonia_consignment",
        ("loaded", "shipped", "delivered"),
        reference="AMM-2",
        tank_count=8,
    )
    child_walker(engine, seed, "ammonia_consignment", clean["id"])(
        "ammonia_refrigerated_lot", "shipped", tank_count=8
    )
    assert _findings(engine, "ammonia-lot-tanks-short") == [
        {
            "check": "ammonia-lot-tanks-short",
            "entity": "ammonia_consignment",
            "id": parent["id"],
            "detail": "refrigerated lots loaded 7 of 8 tanks",
        }
    ]


def test_methanol_vapour_recovery_bp_exceeds_full(engine: Engine, seed) -> None:
    parent = seed("methanol_consignment", reference="MET-1")
    walk = child_walker(engine, seed, "methanol_consignment", parent["id"])
    walk("methanol_vapour_recovery_record", "completed", recovery_bp=6200)
    walk("methanol_vapour_recovery_record", "recovering", recovery_bp=4100)
    walk("methanol_vapour_recovery_record", "planned", recovery_bp=999)
    clean = seed("methanol_consignment", reference="MET-2")
    clean_walk = child_walker(engine, seed, "methanol_consignment", clean["id"])
    clean_walk("methanol_vapour_recovery_record", "completed", recovery_bp=6000)
    clean_walk("methanol_vapour_recovery_record", "recovering", recovery_bp=4000)
    assert _findings(engine, "methanol-vapour-recovery-bp-exceeds-full") == [
        {
            "check": "methanol-vapour-recovery-bp-exceeds-full",
            "entity": "methanol_consignment",
            "id": parent["id"],
            "detail": "vapour recovery shares total 10300bp over a full 10000bp recovery",
        }
    ]


def test_soda_ash_bagged_bags_short(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine,
        seed,
        "soda_ash_consignment",
        ("bagged", "shipped", "delivered"),
        reference="SOD-1",
        bag_count=5000,
    )
    walk = child_walker(engine, seed, "soda_ash_consignment", parent["id"])
    walk("soda_ash_bagging_run", "sealed", bag_count=3000)
    walk("soda_ash_bagging_run", "palletised", bag_count=1500)
    walk("soda_ash_bagging_run", "bagging", bag_count=999)
    clean = seed_walk(
        engine,
        seed,
        "soda_ash_consignment",
        ("bagged", "shipped", "delivered"),
        reference="SOD-2",
        bag_count=5000,
    )
    child_walker(engine, seed, "soda_ash_consignment", clean["id"])(
        "soda_ash_bagging_run", "palletised", bag_count=5000
    )
    assert _findings(engine, "soda-ash-bagged-bags-short") == [
        {
            "check": "soda-ash-bagged-bags-short",
            "entity": "soda_ash_consignment",
            "id": parent["id"],
            "detail": "bagging runs sealed 4500 of 5000 bags",
        }
    ]


def test_salt_stockpile_piles_exceed_holds(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine, seed, "salt_bulk_consignment", ("stockpiled",), reference="SAL-1", hold_count=5
    )
    walk = child_walker(engine, seed, "salt_bulk_consignment", parent["id"])
    walk("salt_stockpile_lot", "stockpiled", pile_count=4)
    walk("salt_stockpile_lot", "loaded", pile_count=2)
    walk("salt_stockpile_lot", "washed", pile_count=99)
    clean = seed_walk(
        engine, seed, "salt_bulk_consignment", ("stockpiled",), reference="SAL-2", hold_count=5
    )
    child_walker(engine, seed, "salt_bulk_consignment", clean["id"])(
        "salt_stockpile_lot", "stockpiled", pile_count=5
    )
    assert _findings(engine, "salt-stockpile-piles-exceed-holds") == [
        {
            "check": "salt-stockpile-piles-exceed-holds",
            "entity": "salt_bulk_consignment",
            "id": parent["id"],
            "detail": "stockpiles hold 6 piles for 5 vessel holds",
        }
    ]


def test_gypsum_lot_wagons_exceed_consignment(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine, seed, "gypsum_consignment", ("crushed",), reference="GYP-1", wagon_count=140
    )
    walk = child_walker(engine, seed, "gypsum_consignment", parent["id"])
    walk("gypsum_quarry_lot", "loaded", wagon_count=90)
    walk("gypsum_quarry_lot", "screened", wagon_count=55)
    walk("gypsum_quarry_lot", "crushed", wagon_count=999)
    clean = seed_walk(
        engine, seed, "gypsum_consignment", ("crushed",), reference="GYP-2", wagon_count=140
    )
    child_walker(engine, seed, "gypsum_consignment", clean["id"])(
        "gypsum_quarry_lot", "loaded", wagon_count=140
    )
    assert _findings(engine, "gypsum-lot-wagons-exceed-consignment") == [
        {
            "check": "gypsum-lot-wagons-exceed-consignment",
            "entity": "gypsum_consignment",
            "id": parent["id"],
            "detail": "quarry lots screened 145 wagons against 140 consigned",
        }
    ]


def test_copper_concentrate_smelter_wagons_short(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine,
        seed,
        "copper_concentrate_consignment",
        ("stockpiled", "shipped", "discharged"),
        reference="COP-1",
        hold_count=24,
    )
    walk = child_walker(engine, seed, "copper_concentrate_consignment", parent["id"])
    walk("copper_concentrate_smelter_delivery", "delivered", wagon_count=9)
    walk("copper_concentrate_smelter_delivery", "despatched", wagon_count=10)
    walk("copper_concentrate_smelter_delivery", "loaded", wagon_count=99)
    clean = seed_walk(
        engine,
        seed,
        "copper_concentrate_consignment",
        ("stockpiled", "shipped", "discharged"),
        reference="COP-2",
        hold_count=24,
    )
    child_walker(engine, seed, "copper_concentrate_consignment", clean["id"])(
        "copper_concentrate_smelter_delivery", "delivered", wagon_count=24
    )
    assert _findings(engine, "copper-concentrate-smelter-wagons-short") == [
        {
            "check": "copper-concentrate-smelter-wagons-short",
            "entity": "copper_concentrate_consignment",
            "id": parent["id"],
            "detail": "despatched 19 wagons against 24 holds discharged",
        }
    ]


def test_manganese_stockyard_piles_exceed_holds(engine: Engine, seed) -> None:
    parent = seed_walk(
        engine,
        seed,
        "manganese_ore_consignment",
        ("stockpiled",),
        reference="MAN-1",
        hold_count=7,
    )
    walk = child_walker(engine, seed, "manganese_ore_consignment", parent["id"])
    walk("manganese_ore_port_stockyard_receipt", "stored", pile_count=5)
    walk("manganese_ore_port_stockyard_receipt", "released", pile_count=3)
    walk("manganese_ore_port_stockyard_receipt", "expected", pile_count=99)
    clean = seed_walk(
        engine,
        seed,
        "manganese_ore_consignment",
        ("stockpiled",),
        reference="MAN-2",
        hold_count=7,
    )
    child_walker(engine, seed, "manganese_ore_consignment", clean["id"])(
        "manganese_ore_port_stockyard_receipt", "stored", pile_count=7
    )
    assert _findings(engine, "manganese-stockyard-piles-exceed-holds") == [
        {
            "check": "manganese-stockyard-piles-exceed-holds",
            "entity": "manganese_ore_consignment",
            "id": parent["id"],
            "detail": "port stockyard holds 8 piles for 7 vessel holds",
        }
    ]


def test_checks_empty_when_clean(engine: Engine, seed) -> None:
    assert len(checks_battery_minerals.REGISTRY) == 12
    assert {name: _findings(engine, name) for name in checks_battery_minerals.REGISTRY} == {
        name: [] for name in checks_battery_minerals.REGISTRY
    }
