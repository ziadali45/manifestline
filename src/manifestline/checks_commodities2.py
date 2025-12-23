"""Commodity reconciliation checks: zinc concentrate through perlite.

Each check compares a parent consignment's declared packed quantity
with the packed/despatch child orders that should account for it;
an empty list is a clean answer. Aggregation stays in SQL through
the engine primitives in checks_common.
"""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.checks_commodities import CheckFunc, _packed
from manifestline.engine import Engine


def zinc_bagged_bags_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "zinc-bagged-bags-exceed-consignment",
        "zinc_concentrate_consignment",
        ("stockpiled", "shipped", "delivered"),
        "bag_count",
        "zinc_concentrate_bagging_order",
        ("filled", "sealed", "despatched"),
        "bagging orders sealed {total} zinc concentrate bags against {declared} consigned",
    )


def lead_sealed_bags_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "lead-sealed-bags-exceed-consignment",
        "lead_concentrate_consignment",
        ("sealed", "shipped", "delivered"),
        "bag_count",
        "lead_concentrate_sealed_bagging_order",
        ("filled", "sealed", "despatched"),
        "sealed bagging orders filled {total} lead concentrate bags against {declared} consigned",
    )


def tin_drummed_drums_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "tin-drummed-drums-exceed-consignment",
        "tin_concentrate_consignment",
        ("drummed", "shipped", "delivered"),
        "drum_count",
        "tin_concentrate_drumming_order",
        ("filled", "sealed", "despatched"),
        "drumming orders sealed {total} tin concentrate drums against {declared} consigned",
    )


def cobalt_drummed_drums_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "cobalt-drummed-drums-exceed-consignment",
        "cobalt_consignment",
        ("drummed", "shipped", "delivered"),
        "drum_count",
        "cobalt_drumming_order",
        ("filled", "sealed", "despatched"),
        "drumming orders sealed {total} cobalt drums against {declared} consigned",
    )


def tungsten_drummed_drums_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "tungsten-drummed-drums-exceed-consignment",
        "tungsten_consignment",
        ("drummed", "shipped", "delivered"),
        "drum_count",
        "tungsten_drumming_order",
        ("filled", "sealed", "despatched"),
        "drumming orders sealed {total} tungsten drums against {declared} consigned",
    )


def molybdenum_drummed_drums_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "molybdenum-drummed-drums-exceed-consignment",
        "molybdenum_consignment",
        ("drummed", "shipped", "delivered"),
        "drum_count",
        "molybdenum_drumming_order",
        ("filled", "sealed", "despatched"),
        "drumming orders sealed {total} molybdenum drums against {declared} consigned",
    )


def vanadium_drummed_drums_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "vanadium-drummed-drums-exceed-consignment",
        "vanadium_consignment",
        ("drummed", "shipped", "delivered"),
        "drum_count",
        "vanadium_drumming_order",
        ("filled", "sealed", "despatched"),
        "drumming orders sealed {total} vanadium drums against {declared} consigned",
    )


def slate_crated_crates_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "slate-crated-crates-exceed-consignment",
        "slate_consignment",
        ("split", "shipped", "delivered"),
        "crate_count",
        "slate_crating_order",
        ("packed", "strapped", "despatched"),
        "crating orders strapped {total} slate crates against {declared} consigned",
    )


def limestone_loaded_wagons_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "limestone-loaded-wagons-exceed-consignment",
        "limestone_consignment",
        ("crushed", "shipped", "delivered"),
        "wagon_count",
        "limestone_loading_order",
        ("loaded", "weighed", "despatched"),
        "loading orders weighed {total} limestone wagons against {declared} consigned",
    )


def silica_bagged_bulk_bags_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "silica-bagged-bulk-bags-exceed-consignment",
        "silica_sand_consignment",
        ("washed", "shipped", "delivered"),
        "bulk_bag_count",
        "silica_sand_bagging_order",
        ("bagged", "palletised", "despatched"),
        "bagging orders palletised {total} silica sand bulk bags against {declared} consigned",
    )


def feldspar_bagged_bulk_bags_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "feldspar-bagged-bulk-bags-exceed-consignment",
        "feldspar_consignment",
        ("milled", "shipped", "delivered"),
        "bulk_bag_count",
        "feldspar_bagging_order",
        ("bagged", "palletised", "despatched"),
        "bagging orders palletised {total} feldspar bulk bags against {declared} consigned",
    )


def kaolin_palletised_pallets_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "kaolin-palletised-pallets-exceed-consignment",
        "kaolin_consignment",
        ("refined", "shipped", "delivered"),
        "pallet_count",
        "kaolin_bagging_order",
        ("bagged", "palletised", "despatched"),
        "bagging orders palletised {total} kaolin pallets against {declared} consigned",
    )


def bentonite_bagged_bulk_bags_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "bentonite-bagged-bulk-bags-exceed-consignment",
        "bentonite_consignment",
        ("activated", "shipped", "delivered"),
        "bulk_bag_count",
        "bentonite_bagging_order",
        ("bagged", "palletised", "despatched"),
        "bagging orders palletised {total} bentonite bulk bags against {declared} consigned",
    )


def perlite_bagged_bulk_bags_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "perlite-bagged-bulk-bags-exceed-consignment",
        "perlite_consignment",
        ("expanded", "shipped", "delivered"),
        "bulk_bag_count",
        "perlite_bagging_order",
        ("bagged", "palletised", "despatched"),
        "bagging orders palletised {total} perlite bulk bags against {declared} consigned",
    )


REGISTRY: dict[str, CheckFunc] = {
    "zinc-bagged-bags-exceed-consignment": zinc_bagged_bags_exceed_consignment,
    "lead-sealed-bags-exceed-consignment": lead_sealed_bags_exceed_consignment,
    "tin-drummed-drums-exceed-consignment": tin_drummed_drums_exceed_consignment,
    "cobalt-drummed-drums-exceed-consignment": cobalt_drummed_drums_exceed_consignment,
    "tungsten-drummed-drums-exceed-consignment": tungsten_drummed_drums_exceed_consignment,
    "molybdenum-drummed-drums-exceed-consignment": molybdenum_drummed_drums_exceed_consignment,
    "vanadium-drummed-drums-exceed-consignment": vanadium_drummed_drums_exceed_consignment,
    "slate-crated-crates-exceed-consignment": slate_crated_crates_exceed_consignment,
    "limestone-loaded-wagons-exceed-consignment": limestone_loaded_wagons_exceed_consignment,
    "silica-bagged-bulk-bags-exceed-consignment": silica_bagged_bulk_bags_exceed_consignment,
    "feldspar-bagged-bulk-bags-exceed-consignment": feldspar_bagged_bulk_bags_exceed_consignment,
    "kaolin-palletised-pallets-exceed-consignment": kaolin_palletised_pallets_exceed_consignment,
    "bentonite-bagged-bulk-bags-exceed-consignment": bentonite_bagged_bulk_bags_exceed_consignment,
    "perlite-bagged-bulk-bags-exceed-consignment": perlite_bagged_bulk_bags_exceed_consignment,
}
