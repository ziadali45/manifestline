"""Commodity reconciliation checks: tea through millet.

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
    "tea-packed-chests-exceed-consignment": _packed(
        "tea-packed-chests-exceed-consignment",
        "tea_consignment",
        ("blended", "shipped", "delivered"),
        "chest_count",
        "tea_chest_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "chest packing orders sealed {total} chests against {declared} consigned",
    ),
    "sesame-bagged-bags-exceed-consignment": _packed(
        "sesame-bagged-bags-exceed-consignment",
        "sesame_consignment",
        ("cleaned", "shipped", "delivered"),
        "bag_count",
        "sesame_bagging_order",
        ("filled", "stitched", "despatched"),
        "bagging orders stitched {total} sesame bags against {declared} consigned",
    ),
    "flax-pressed-bales-exceed-consignment": _packed(
        "flax-pressed-bales-exceed-consignment",
        "flax_consignment",
        ("scotched", "shipped", "delivered"),
        "bale_count",
        "flax_bale_pressing_order",
        ("pressed", "wrapped", "despatched"),
        "bale pressing orders wrapped {total} flax bales against {declared} consigned",
    ),
    "hemp-wrapped-bales-exceed-consignment": _packed(
        "hemp-wrapped-bales-exceed-consignment",
        "hemp_consignment",
        ("decorticated", "shipped", "delivered"),
        "bale_count",
        "hemp_bale_wrapping_order",
        ("wrapped", "strapped", "despatched"),
        "bale wrapping orders strapped {total} hemp bales against {declared} consigned",
    ),
    "sisal-pressed-bales-exceed-consignment": _packed(
        "sisal-pressed-bales-exceed-consignment",
        "sisal_consignment",
        ("graded", "shipped", "delivered"),
        "bale_count",
        "sisal_bale_pressing_order",
        ("pressed", "hooped", "despatched"),
        "bale pressing orders hooped {total} sisal bales against {declared} consigned",
    ),
    "coir-strapped-bales-exceed-consignment": _packed(
        "coir-strapped-bales-exceed-consignment",
        "coir_consignment",
        ("cured", "shipped", "delivered"),
        "bale_count",
        "coir_bale_strapping_order",
        ("compressed", "strapped", "despatched"),
        "bale strapping orders compressed {total} coir bales against {declared} consigned",
    ),
    "ramie-packed-bales-exceed-consignment": _packed(
        "ramie-packed-bales-exceed-consignment",
        "ramie_consignment",
        ("degummed", "shipped", "delivered"),
        "bale_count",
        "ramie_bale_packing_order",
        ("packed", "stitched", "despatched"),
        "bale packing orders stitched {total} ramie bales against {declared} consigned",
    ),
    "quinoa-packed-bags-exceed-consignment": _packed(
        "quinoa-packed-bags-exceed-consignment",
        "quinoa_consignment",
        ("packed", "shipped", "delivered"),
        "bag_count",
        "quinoa_packing_order",
        ("filled", "sealed", "despatched"),
        "packing orders sealed {total} quinoa bags against {declared} consigned",
    ),
    "lentil-packed-bags-exceed-consignment": _packed(
        "lentil-packed-bags-exceed-consignment",
        "lentil_consignment",
        ("packed", "shipped", "delivered"),
        "bag_count",
        "lentil_packing_order",
        ("filled", "sealed", "despatched"),
        "packing orders sealed {total} lentil bags against {declared} consigned",
    ),
    "chickpea-packed-bags-exceed-consignment": _packed(
        "chickpea-packed-bags-exceed-consignment",
        "chickpea_consignment",
        ("packed", "shipped", "delivered"),
        "bag_count",
        "chickpea_packing_order",
        ("filled", "sealed", "despatched"),
        "packing orders sealed {total} chickpea bags against {declared} consigned",
    ),
    "soybean-bagged-bags-exceed-consignment": _packed(
        "soybean-bagged-bags-exceed-consignment",
        "soybean_consignment",
        ("bagged", "shipped", "delivered"),
        "bag_count",
        "soybean_bagging_order",
        ("filled", "sealed", "despatched"),
        "bagging orders sealed {total} soybean bags against {declared} consigned",
    ),
    "maize-loaded-wagons-exceed-shipment": _packed(
        "maize-loaded-wagons-exceed-shipment",
        "maize_export_shipment",
        ("loaded", "shipped", "delivered"),
        "wagon_count",
        "maize_loading_order",
        ("staged", "loaded", "despatched"),
        "loading orders despatched {total} wagons against {declared} contracted for shipment",
    ),
    "sorghum-packed-bags-exceed-consignment": _packed(
        "sorghum-packed-bags-exceed-consignment",
        "sorghum_consignment",
        ("packed", "shipped", "delivered"),
        "bag_count",
        "sorghum_packing_order",
        ("filled", "sealed", "despatched"),
        "packing orders sealed {total} sorghum bags against {declared} consigned",
    ),
    "millet-packed-bags-exceed-consignment": _packed(
        "millet-packed-bags-exceed-consignment",
        "millet_consignment",
        ("packed", "shipped", "delivered"),
        "bag_count",
        "millet_packing_order",
        ("filled", "sealed", "despatched"),
        "packing orders sealed {total} millet bags against {declared} consigned",
    ),
}
tea_packed_chests_exceed_consignment = REGISTRY["tea-packed-chests-exceed-consignment"]
sesame_bagged_bags_exceed_consignment = REGISTRY["sesame-bagged-bags-exceed-consignment"]
flax_pressed_bales_exceed_consignment = REGISTRY["flax-pressed-bales-exceed-consignment"]
hemp_wrapped_bales_exceed_consignment = REGISTRY["hemp-wrapped-bales-exceed-consignment"]
sisal_pressed_bales_exceed_consignment = REGISTRY["sisal-pressed-bales-exceed-consignment"]
coir_strapped_bales_exceed_consignment = REGISTRY["coir-strapped-bales-exceed-consignment"]
ramie_packed_bales_exceed_consignment = REGISTRY["ramie-packed-bales-exceed-consignment"]
quinoa_packed_bags_exceed_consignment = REGISTRY["quinoa-packed-bags-exceed-consignment"]
lentil_packed_bags_exceed_consignment = REGISTRY["lentil-packed-bags-exceed-consignment"]
chickpea_packed_bags_exceed_consignment = REGISTRY["chickpea-packed-bags-exceed-consignment"]
soybean_bagged_bags_exceed_consignment = REGISTRY["soybean-bagged-bags-exceed-consignment"]
maize_loaded_wagons_exceed_shipment = REGISTRY["maize-loaded-wagons-exceed-shipment"]
sorghum_packed_bags_exceed_consignment = REGISTRY["sorghum-packed-bags-exceed-consignment"]
millet_packed_bags_exceed_consignment = REGISTRY["millet-packed-bags-exceed-consignment"]
