"""Fruit reconciliation checks: banana through berry.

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
    "banana-packed-cartons-exceed-consignment": _packed(
        "banana-packed-cartons-exceed-consignment",
        "banana_consignment",
        ("packed", "shipped", "delivered"),
        "carton_count",
        "banana_carton_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "carton packing orders sealed {total} banana cartons against {declared} consigned",
    ),
    "citrus-packed-cartons-exceed-consignment": _packed(
        "citrus-packed-cartons-exceed-consignment",
        "citrus_consignment",
        ("waxed", "shipped", "delivered"),
        "carton_count",
        "citrus_carton_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "carton packing orders sealed {total} citrus cartons against {declared} consigned",
    ),
    "avocado-packed-trays-exceed-consignment": _packed(
        "avocado-packed-trays-exceed-consignment",
        "avocado_consignment",
        ("graded", "shipped", "delivered"),
        "tray_count",
        "avocado_tray_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "tray packing orders sealed {total} avocado trays against {declared} consigned",
    ),
    "mango-packed-cartons-exceed-consignment": _packed(
        "mango-packed-cartons-exceed-consignment",
        "mango_consignment",
        ("treated", "shipped", "delivered"),
        "carton_count",
        "mango_carton_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "carton packing orders sealed {total} mango cartons against {declared} consigned",
    ),
    "pineapple-packed-cartons-exceed-consignment": _packed(
        "pineapple-packed-cartons-exceed-consignment",
        "pineapple_consignment",
        ("crowned", "shipped", "delivered"),
        "carton_count",
        "pineapple_carton_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "carton packing orders sealed {total} pineapple cartons against {declared} consigned",
    ),
    "grape-packed-cartons-exceed-consignment": _packed(
        "grape-packed-cartons-exceed-consignment",
        "grape_consignment",
        ("cooled", "shipped", "delivered"),
        "carton_count",
        "grape_carton_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "carton packing orders sealed {total} grape cartons against {declared} consigned",
    ),
    "berry-packed-punnets-exceed-consignment": _packed(
        "berry-packed-punnets-exceed-consignment",
        "berry_consignment",
        ("chilled", "shipped", "delivered"),
        "punnet_count",
        "berry_punnet_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "punnet packing orders sealed {total} berry punnets against {declared} consigned",
    ),
}
banana_packed_cartons_exceed_consignment = REGISTRY["banana-packed-cartons-exceed-consignment"]
citrus_packed_cartons_exceed_consignment = REGISTRY["citrus-packed-cartons-exceed-consignment"]
avocado_packed_trays_exceed_consignment = REGISTRY["avocado-packed-trays-exceed-consignment"]
mango_packed_cartons_exceed_consignment = REGISTRY["mango-packed-cartons-exceed-consignment"]
pineapple_packed_cartons_exceed_consignment = REGISTRY[
    "pineapple-packed-cartons-exceed-consignment"
]
grape_packed_cartons_exceed_consignment = REGISTRY["grape-packed-cartons-exceed-consignment"]
berry_packed_punnets_exceed_consignment = REGISTRY["berry-packed-punnets-exceed-consignment"]
