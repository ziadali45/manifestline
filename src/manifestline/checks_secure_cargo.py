"""Reconciliation checks: vaccine through watch and jewellery.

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
    "vaccine-packed-shippers-exceed-consignment": _packed(
        "vaccine-packed-shippers-exceed-consignment",
        "vaccine_consignment",
        ("packed", "shipped", "delivered"),
        "shipper_count",
        "vaccine_shipper_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "packing orders sealed {total} shippers against {declared} consigned",
    ),
    "blood-product-packed-coolers-exceed-consignment": _packed(
        "blood-product-packed-coolers-exceed-consignment",
        "blood_product_consignment",
        ("packed", "shipped", "delivered"),
        "cooler_count",
        "blood_product_cooler_packing_order",
        ("conditioned", "filled", "sealed", "despatched"),
        "packing orders sealed {total} coolers against {declared} consigned",
    ),
    "organ-transport-packed-cases-exceed-consignment": _packed(
        "organ-transport-packed-cases-exceed-consignment",
        "organ_transport_consignment",
        ("packed", "shipped", "delivered"),
        "case_count",
        "organ_transport_case_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "packing orders sealed {total} cases against {declared} consigned",
    ),
    "currency-shipment-packed-cassettes-exceed-consignment": _packed(
        "currency-shipment-packed-cassettes-exceed-consignment",
        "currency_shipment_consignment",
        ("counted", "shipped", "delivered"),
        "cassette_count",
        "currency_shipment_cassette_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "packing orders sealed {total} cassettes against {declared} consigned",
    ),
    "bullion-packed-crates-exceed-consignment": _packed(
        "bullion-packed-crates-exceed-consignment",
        "bullion_consignment",
        ("assayed", "shipped", "delivered"),
        "crate_count",
        "bullion_crate_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "packing orders sealed {total} crates against {declared} consigned",
    ),
    "gemstone-packed-parcels-exceed-consignment": _packed(
        "gemstone-packed-parcels-exceed-consignment",
        "gemstone_consignment",
        ("sorted", "shipped", "delivered"),
        "parcel_count",
        "gemstone_parcel_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "packing orders sealed {total} parcels against {declared} consigned",
    ),
    "watch-jewellery-packed-boxes-exceed-consignment": _packed(
        "watch-jewellery-packed-boxes-exceed-consignment",
        "watch_jewellery_consignment",
        ("inspected", "shipped", "delivered"),
        "box_count",
        "watch_jewellery_box_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "packing orders sealed {total} boxes against {declared} consigned",
    ),
}
vaccine_packed_shippers_exceed_consignment = REGISTRY["vaccine-packed-shippers-exceed-consignment"]
blood_product_packed_coolers_exceed_consignment = REGISTRY[
    "blood-product-packed-coolers-exceed-consignment"
]
organ_transport_packed_cases_exceed_consignment = REGISTRY[
    "organ-transport-packed-cases-exceed-consignment"
]
currency_shipment_packed_cassettes_exceed_consignment = REGISTRY[
    "currency-shipment-packed-cassettes-exceed-consignment"
]
bullion_packed_crates_exceed_consignment = REGISTRY["bullion-packed-crates-exceed-consignment"]
gemstone_packed_parcels_exceed_consignment = REGISTRY["gemstone-packed-parcels-exceed-consignment"]
watch_jewellery_packed_boxes_exceed_consignment = REGISTRY[
    "watch-jewellery-packed-boxes-exceed-consignment"
]
