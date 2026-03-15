"""Commodity reconciliation checks: zinc through perlite.

Each check compares a parent consignment's declared packed quantity
with the packed/despatch child orders that should account for it;
an empty list is a clean answer. Aggregation stays in SQL through
the engine primitives in checks_common.
"""

from __future__ import annotations

from collections.abc import Callable
from datetime import date
from typing import Any

from manifestline.checks_common import packed_exceeds_check as _packed
from manifestline.engine import Engine

CheckFunc = Callable[[Engine, str, date], list[dict[str, Any]]]

REGISTRY: dict[str, CheckFunc] = {
    "zinc-bagged-bags-exceed-consignment": _packed(
        "zinc-bagged-bags-exceed-consignment",
        "zinc_concentrate_consignment",
        ("stockpiled", "shipped", "delivered"),
        "bag_count",
        "zinc_concentrate_bagging_order",
        ("filled", "sealed", "despatched"),
        "bagging orders sealed {total} zinc concentrate bags against {declared} consigned",
    ),
    "lead-sealed-bags-exceed-consignment": _packed(
        "lead-sealed-bags-exceed-consignment",
        "lead_concentrate_consignment",
        ("sealed", "shipped", "delivered"),
        "bag_count",
        "lead_concentrate_sealed_bagging_order",
        ("filled", "sealed", "despatched"),
        "sealed bagging orders filled {total} lead concentrate bags against {declared} consigned",
    ),
    "tin-drummed-drums-exceed-consignment": _packed(
        "tin-drummed-drums-exceed-consignment",
        "tin_concentrate_consignment",
        ("drummed", "shipped", "delivered"),
        "drum_count",
        "tin_concentrate_drumming_order",
        ("filled", "sealed", "despatched"),
        "drumming orders sealed {total} tin concentrate drums against {declared} consigned",
    ),
    "cobalt-drummed-drums-exceed-consignment": _packed(
        "cobalt-drummed-drums-exceed-consignment",
        "cobalt_consignment",
        ("drummed", "shipped", "delivered"),
        "drum_count",
        "cobalt_drumming_order",
        ("filled", "sealed", "despatched"),
        "drumming orders sealed {total} cobalt drums against {declared} consigned",
    ),
    "tungsten-drummed-drums-exceed-consignment": _packed(
        "tungsten-drummed-drums-exceed-consignment",
        "tungsten_consignment",
        ("drummed", "shipped", "delivered"),
        "drum_count",
        "tungsten_drumming_order",
        ("filled", "sealed", "despatched"),
        "drumming orders sealed {total} tungsten drums against {declared} consigned",
    ),
    "molybdenum-drummed-drums-exceed-consignment": _packed(
        "molybdenum-drummed-drums-exceed-consignment",
        "molybdenum_consignment",
        ("drummed", "shipped", "delivered"),
        "drum_count",
        "molybdenum_drumming_order",
        ("filled", "sealed", "despatched"),
        "drumming orders sealed {total} molybdenum drums against {declared} consigned",
    ),
    "vanadium-drummed-drums-exceed-consignment": _packed(
        "vanadium-drummed-drums-exceed-consignment",
        "vanadium_consignment",
        ("drummed", "shipped", "delivered"),
        "drum_count",
        "vanadium_drumming_order",
        ("filled", "sealed", "despatched"),
        "drumming orders sealed {total} vanadium drums against {declared} consigned",
    ),
    "slate-crated-crates-exceed-consignment": _packed(
        "slate-crated-crates-exceed-consignment",
        "slate_consignment",
        ("split", "shipped", "delivered"),
        "crate_count",
        "slate_crating_order",
        ("packed", "strapped", "despatched"),
        "crating orders strapped {total} slate crates against {declared} consigned",
    ),
    "limestone-loaded-wagons-exceed-consignment": _packed(
        "limestone-loaded-wagons-exceed-consignment",
        "limestone_consignment",
        ("crushed", "shipped", "delivered"),
        "wagon_count",
        "limestone_loading_order",
        ("loaded", "weighed", "despatched"),
        "loading orders weighed {total} limestone wagons against {declared} consigned",
    ),
    "silica-bagged-bulk-bags-exceed-consignment": _packed(
        "silica-bagged-bulk-bags-exceed-consignment",
        "silica_sand_consignment",
        ("washed", "shipped", "delivered"),
        "bulk_bag_count",
        "silica_sand_bagging_order",
        ("bagged", "palletised", "despatched"),
        "bagging orders palletised {total} silica sand bulk bags against {declared} consigned",
    ),
    "feldspar-bagged-bulk-bags-exceed-consignment": _packed(
        "feldspar-bagged-bulk-bags-exceed-consignment",
        "feldspar_consignment",
        ("milled", "shipped", "delivered"),
        "bulk_bag_count",
        "feldspar_bagging_order",
        ("bagged", "palletised", "despatched"),
        "bagging orders palletised {total} feldspar bulk bags against {declared} consigned",
    ),
    "kaolin-palletised-pallets-exceed-consignment": _packed(
        "kaolin-palletised-pallets-exceed-consignment",
        "kaolin_consignment",
        ("refined", "shipped", "delivered"),
        "pallet_count",
        "kaolin_bagging_order",
        ("bagged", "palletised", "despatched"),
        "bagging orders palletised {total} kaolin pallets against {declared} consigned",
    ),
    "bentonite-bagged-bulk-bags-exceed-consignment": _packed(
        "bentonite-bagged-bulk-bags-exceed-consignment",
        "bentonite_consignment",
        ("activated", "shipped", "delivered"),
        "bulk_bag_count",
        "bentonite_bagging_order",
        ("bagged", "palletised", "despatched"),
        "bagging orders palletised {total} bentonite bulk bags against {declared} consigned",
    ),
    "perlite-bagged-bulk-bags-exceed-consignment": _packed(
        "perlite-bagged-bulk-bags-exceed-consignment",
        "perlite_consignment",
        ("expanded", "shipped", "delivered"),
        "bulk_bag_count",
        "perlite_bagging_order",
        ("bagged", "palletised", "despatched"),
        "bagging orders palletised {total} perlite bulk bags against {declared} consigned",
    ),
}
zinc_bagged_bags_exceed_consignment = REGISTRY["zinc-bagged-bags-exceed-consignment"]
lead_sealed_bags_exceed_consignment = REGISTRY["lead-sealed-bags-exceed-consignment"]
tin_drummed_drums_exceed_consignment = REGISTRY["tin-drummed-drums-exceed-consignment"]
cobalt_drummed_drums_exceed_consignment = REGISTRY["cobalt-drummed-drums-exceed-consignment"]
tungsten_drummed_drums_exceed_consignment = REGISTRY["tungsten-drummed-drums-exceed-consignment"]
molybdenum_drummed_drums_exceed_consignment = REGISTRY[
    "molybdenum-drummed-drums-exceed-consignment"
]
vanadium_drummed_drums_exceed_consignment = REGISTRY["vanadium-drummed-drums-exceed-consignment"]
slate_crated_crates_exceed_consignment = REGISTRY["slate-crated-crates-exceed-consignment"]
limestone_loaded_wagons_exceed_consignment = REGISTRY["limestone-loaded-wagons-exceed-consignment"]
silica_bagged_bulk_bags_exceed_consignment = REGISTRY["silica-bagged-bulk-bags-exceed-consignment"]
feldspar_bagged_bulk_bags_exceed_consignment = REGISTRY[
    "feldspar-bagged-bulk-bags-exceed-consignment"
]
kaolin_palletised_pallets_exceed_consignment = REGISTRY[
    "kaolin-palletised-pallets-exceed-consignment"
]
bentonite_bagged_bulk_bags_exceed_consignment = REGISTRY[
    "bentonite-bagged-bulk-bags-exceed-consignment"
]
perlite_bagged_bulk_bags_exceed_consignment = REGISTRY[
    "perlite-bagged-bulk-bags-exceed-consignment"
]
