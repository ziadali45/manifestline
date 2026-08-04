"""Commodity reconciliation checks: iron ore export through ethanol.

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
    "iron-ore-export-loaded-wagons-exceed-consignment": _packed(
        "iron-ore-export-loaded-wagons-exceed-consignment",
        "iron_ore_export_consignment",
        ("stockpiled", "loaded", "delivered"),
        "wagon_count",
        "iron_ore_export_wagon_loading_order",
        ("filled", "trimmed", "despatched"),
        "wagon loading orders trimmed {total} wagons against {declared} consigned",
    ),
    "bauxite-loaded-barges-exceed-consignment": _packed(
        "bauxite-loaded-barges-exceed-consignment",
        "bauxite_consignment",
        ("washed", "shipped", "delivered"),
        "barge_count",
        "bauxite_barge_loading_order",
        ("filled", "trimmed", "despatched"),
        "barge loading orders trimmed {total} barges against {declared} consigned",
    ),
    "alumina-bagged-bags-exceed-consignment": _packed(
        "alumina-bagged-bags-exceed-consignment",
        "alumina_consignment",
        ("bagged", "shipped", "delivered"),
        "bag_count",
        "alumina_bagging_order",
        ("filled", "sealed", "palletised", "despatched"),
        "bagging orders sealed {total} alumina bags against {declared} consigned",
    ),
    "urea-palletised-pallets-exceed-consignment": _packed(
        "urea-palletised-pallets-exceed-consignment",
        "urea_consignment",
        ("conditioned", "shipped", "delivered"),
        "pallet_count",
        "urea_palletising_order",
        ("stacked", "wrapped", "labelled", "despatched"),
        "palletising orders wrapped {total} urea pallets against {declared} consigned",
    ),
    "sulphur-loaded-hoppers-exceed-consignment": _packed(
        "sulphur-loaded-hoppers-exceed-consignment",
        "sulphur_consignment",
        ("formed", "shipped", "delivered"),
        "hopper_count",
        "sulphur_hopper_loading_order",
        ("filled", "sealed", "despatched"),
        "hopper loading orders sealed {total} sulphur hoppers against {declared} consigned",
    ),
    "bitumen-filled-drums-exceed-consignment": _packed(
        "bitumen-filled-drums-exceed-consignment",
        "bitumen_consignment",
        ("heated", "shipped", "delivered"),
        "drum_count",
        "bitumen_drum_filling_order",
        ("filled", "sealed", "despatched"),
        "drum filling orders sealed {total} bitumen drums against {declared} consigned",
    ),
    "ethanol-loaded-tanks-exceed-consignment": _packed(
        "ethanol-loaded-tanks-exceed-consignment",
        "ethanol_consignment",
        ("denatured", "shipped", "delivered"),
        "tank_count",
        "ethanol_tank_loading_order",
        ("filled", "sealed", "despatched"),
        "tank loading orders sealed {total} ethanol tanks against {declared} consigned",
    ),
}
iron_ore_export_loaded_wagons_exceed_consignment = REGISTRY[
    "iron-ore-export-loaded-wagons-exceed-consignment"
]
bauxite_loaded_barges_exceed_consignment = REGISTRY["bauxite-loaded-barges-exceed-consignment"]
alumina_bagged_bags_exceed_consignment = REGISTRY["alumina-bagged-bags-exceed-consignment"]
urea_palletised_pallets_exceed_consignment = REGISTRY["urea-palletised-pallets-exceed-consignment"]
sulphur_loaded_hoppers_exceed_consignment = REGISTRY["sulphur-loaded-hoppers-exceed-consignment"]
bitumen_filled_drums_exceed_consignment = REGISTRY["bitumen-filled-drums-exceed-consignment"]
ethanol_loaded_tanks_exceed_consignment = REGISTRY["ethanol-loaded-tanks-exceed-consignment"]
