"""specialist reconciliation checks over the new specialist areas.

Each check compares a parent record's declared quantity with the
aggregated child records that should account for it; an empty list is a
clean answer. Aggregation stays in SQL through the engine primitives.
"""

from __future__ import annotations

from collections.abc import Callable
from datetime import date
from typing import Any

from manifestline.checks_common import compare_declared as _compare
from manifestline.checks_common import finding as _finding
from manifestline.checks_common import summed as _summed
from manifestline.engine import Engine
from manifestline.validation import FULL_BP

CheckFunc = Callable[[Engine, str, date], list[dict[str, Any]]]


def lithium_isotank_containers_exceed_tankers(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="lithium-isotank-containers-exceed-tankers",
        entity="lithium_brine_consignment",
        states=("pumped", "shipped", "delivered"),
        field="tanker_count",
        accounted=_summed(
            engine,
            actor,
            "lithium_isotank_loading_order",
            "lithium_brine_consignment",
            "container_count",
            ("filled", "sealed", "despatched"),
        ),
        exceeds=True,
        detail=lambda total, declared: (
            f"isotank orders filled {total} containers against {declared} tankers nominated"
        ),
    )


def rare_earth_bonded_drums_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="rare-earth-bonded-drums-exceed-consignment",
        entity="rare_earth_consignment",
        states=("packed", "shipped", "delivered"),
        field="drum_count",
        accounted=_summed(
            engine,
            actor,
            "rare_earth_bonded_warehouse_receipt",
            "rare_earth_consignment",
            "drum_count",
            ("received", "stored", "released"),
        ),
        exceeds=True,
        detail=lambda total, declared: (
            f"bonded warehouse holds {total} drums against {declared} consigned"
        ),
    )


def graphite_lot_bags_short(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="graphite-lot-bags-short",
        entity="graphite_consignment",
        states=("delivered",),
        field="bag_count",
        accounted=_summed(
            engine,
            actor,
            "graphite_flake_lot",
            "graphite_consignment",
            "bag_count",
            ("bagged", "palletised", "shipped"),
        ),
        exceeds=False,
        detail=lambda total, declared: f"flake lots packed {total} of {declared} bags",
    )


def phosphate_lot_parcels_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="phosphate-lot-parcels-exceed-consignment",
        entity="phosphate_consignment",
        states=("loaded", "shipped", "delivered"),
        field="parcel_count",
        accounted=_summed(
            engine,
            actor,
            "phosphate_rock_lot",
            "phosphate_consignment",
            "parcel_count",
            ("loaded", "shipped"),
        ),
        exceeds=True,
        detail=lambda total, declared: (
            f"rock lots loaded {total} parcels against {declared} contracted"
        ),
    )


def potash_concentrate_grams_exceed_feed(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    concentrate = _summed(
        engine,
        actor,
        "potash_flotation_run",
        "potash_consignment",
        "concentrate_grams",
        ("floated", "dried"),
    )
    feed = _summed(
        engine,
        actor,
        "potash_flotation_run",
        "potash_consignment",
        "feed_grams",
        ("floated", "dried"),
    )
    return [
        _finding(
            "potash-concentrate-grams-exceed-feed",
            "potash_consignment",
            parent_id,
            f"floated {total}g of concentrate from {feed.get(parent_id, 0)}g of feed",
        )
        for parent_id, total in concentrate.items()
        if total > feed.get(parent_id, 0)
    ]


def ammonia_lot_tanks_short(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="ammonia-lot-tanks-short",
        entity="ammonia_consignment",
        states=("delivered",),
        field="tank_count",
        accounted=_summed(
            engine,
            actor,
            "ammonia_refrigerated_lot",
            "ammonia_consignment",
            "tank_count",
            ("loaded", "shipped"),
        ),
        exceeds=False,
        detail=lambda total, declared: f"refrigerated lots loaded {total} of {declared} tanks",
    )


def methanol_vapour_recovery_bp_exceeds_full(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    recovered = _summed(
        engine,
        actor,
        "methanol_vapour_recovery_record",
        "methanol_consignment",
        "recovery_bp",
        ("recovering", "completed"),
    )
    return [
        _finding(
            "methanol-vapour-recovery-bp-exceeds-full",
            "methanol_consignment",
            parent_id,
            f"vapour recovery shares total {total}bp over a full {FULL_BP}bp recovery",
        )
        for parent_id, total in recovered.items()
        if total > FULL_BP
    ]


def soda_ash_bagged_bags_short(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="soda-ash-bagged-bags-short",
        entity="soda_ash_consignment",
        states=("delivered",),
        field="bag_count",
        accounted=_summed(
            engine,
            actor,
            "soda_ash_bagging_run",
            "soda_ash_consignment",
            "bag_count",
            ("sealed", "palletised"),
        ),
        exceeds=False,
        detail=lambda total, declared: f"bagging runs sealed {total} of {declared} bags",
    )


def salt_stockpile_piles_exceed_holds(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="salt-stockpile-piles-exceed-holds",
        entity="salt_bulk_consignment",
        states=("stockpiled", "shipped", "delivered"),
        field="hold_count",
        accounted=_summed(
            engine,
            actor,
            "salt_stockpile_lot",
            "salt_bulk_consignment",
            "pile_count",
            ("stockpiled", "loaded"),
        ),
        exceeds=True,
        detail=lambda total, declared: f"stockpiles hold {total} piles for {declared} vessel holds",
    )


def gypsum_lot_wagons_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="gypsum-lot-wagons-exceed-consignment",
        entity="gypsum_consignment",
        states=("crushed", "shipped", "delivered"),
        field="wagon_count",
        accounted=_summed(
            engine,
            actor,
            "gypsum_quarry_lot",
            "gypsum_consignment",
            "wagon_count",
            ("screened", "loaded"),
        ),
        exceeds=True,
        detail=lambda total, declared: (
            f"quarry lots screened {total} wagons against {declared} consigned"
        ),
    )


def copper_concentrate_smelter_wagons_short(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="copper-concentrate-smelter-wagons-short",
        entity="copper_concentrate_consignment",
        states=("discharged",),
        field="hold_count",
        accounted=_summed(
            engine,
            actor,
            "copper_concentrate_smelter_delivery",
            "copper_concentrate_consignment",
            "wagon_count",
            ("despatched", "delivered"),
        ),
        exceeds=False,
        detail=lambda total, declared: (
            f"despatched {total} wagons against {declared} holds discharged"
        ),
    )


def manganese_stockyard_piles_exceed_holds(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="manganese-stockyard-piles-exceed-holds",
        entity="manganese_ore_consignment",
        states=("stockpiled", "shipped", "discharged"),
        field="hold_count",
        accounted=_summed(
            engine,
            actor,
            "manganese_ore_port_stockyard_receipt",
            "manganese_ore_consignment",
            "pile_count",
            ("received", "stored", "released"),
        ),
        exceeds=True,
        detail=lambda total, declared: (
            f"port stockyard holds {total} piles for {declared} vessel holds"
        ),
    )


REGISTRY: dict[str, CheckFunc] = {
    "lithium-isotank-containers-exceed-tankers": lithium_isotank_containers_exceed_tankers,
    "rare-earth-bonded-drums-exceed-consignment": rare_earth_bonded_drums_exceed_consignment,
    "graphite-lot-bags-short": graphite_lot_bags_short,
    "phosphate-lot-parcels-exceed-consignment": phosphate_lot_parcels_exceed_consignment,
    "potash-concentrate-grams-exceed-feed": potash_concentrate_grams_exceed_feed,
    "ammonia-lot-tanks-short": ammonia_lot_tanks_short,
    "methanol-vapour-recovery-bp-exceeds-full": methanol_vapour_recovery_bp_exceeds_full,
    "soda-ash-bagged-bags-short": soda_ash_bagged_bags_short,
    "salt-stockpile-piles-exceed-holds": salt_stockpile_piles_exceed_holds,
    "gypsum-lot-wagons-exceed-consignment": gypsum_lot_wagons_exceed_consignment,
    "copper-concentrate-smelter-wagons-short": copper_concentrate_smelter_wagons_short,
    "manganese-stockyard-piles-exceed-holds": manganese_stockyard_piles_exceed_holds,
}
