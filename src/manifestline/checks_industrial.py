"""Freight reconciliation checks: semiconductors through medical imaging.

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
    "chip-packed-cassettes-exceed-consignment": _packed(
        "chip-packed-cassettes-exceed-consignment",
        "chip_consignment",
        ("packed", "shipped", "delivered"),
        "cassette_count",
        "chip_moisture_packing_order",
        ("filled", "barrier_sealed", "despatched"),
        "moisture packing orders sealed {total} cassettes against {declared} consigned",
    ),
    "turbine-component-secured-pieces-exceed-consignment": _packed(
        "turbine-component-secured-pieces-exceed-consignment",
        "turbine_component_consignment",
        ("marshalled", "shipped", "delivered"),
        "piece_count",
        "turbine_component_securing_order",
        ("cradled", "lashed", "despatched"),
        "securing orders lashed {total} turbine components against {declared} consigned",
    ),
    "rolling-stock-coupled-vehicles-exceed-consignment": _packed(
        "rolling-stock-coupled-vehicles-exceed-consignment",
        "rolling_stock_consignment",
        ("formed", "shipped", "delivered"),
        "vehicle_count",
        "rolling_stock_coupling_order",
        ("coupled", "brake_checked", "despatched"),
        "coupling orders despatched {total} vehicles against {declared} consigned",
    ),
    "ship-engine-crated-engines-exceed-consignment": _packed(
        "ship-engine-crated-engines-exceed-consignment",
        "ship_engine_consignment",
        ("crated", "shipped", "delivered"),
        "engine_count",
        "ship_engine_crating_order",
        ("cradled", "crated", "despatched"),
        "crating orders despatched {total} engines against {declared} consigned",
    ),
    "power-transformer-braced-units-exceed-consignment": _packed(
        "power-transformer-braced-units-exceed-consignment",
        "power_transformer_consignment",
        ("preserved", "shipped", "delivered"),
        "unit_count",
        "power_transformer_bracing_order",
        ("braced", "sheeted", "despatched"),
        "bracing orders despatched {total} transformer units against {declared} consigned",
    ),
    "data-centre-packed-racks-exceed-consignment": _packed(
        "data-centre-packed-racks-exceed-consignment",
        "data_centre_consignment",
        ("integrated", "shipped", "delivered"),
        "rack_count",
        "data_centre_shock_packing_order",
        ("foamed", "crated", "despatched"),
        "shock packing orders despatched {total} racks against {declared} consigned",
    ),
    "medical-imaging-crated-scanners-exceed-consignment": _packed(
        "medical-imaging-crated-scanners-exceed-consignment",
        "medical_imaging_consignment",
        ("shielded", "shipped", "delivered"),
        "scanner_count",
        "medical_imaging_crating_order",
        ("braced", "crated", "despatched"),
        "crating orders despatched {total} scanners against {declared} consigned",
    ),
}
chip_packed_cassettes_exceed_consignment = REGISTRY["chip-packed-cassettes-exceed-consignment"]
turbine_component_secured_pieces_exceed_consignment = REGISTRY[
    "turbine-component-secured-pieces-exceed-consignment"
]
rolling_stock_coupled_vehicles_exceed_consignment = REGISTRY[
    "rolling-stock-coupled-vehicles-exceed-consignment"
]
ship_engine_crated_engines_exceed_consignment = REGISTRY[
    "ship-engine-crated-engines-exceed-consignment"
]
power_transformer_braced_units_exceed_consignment = REGISTRY[
    "power-transformer-braced-units-exceed-consignment"
]
data_centre_packed_racks_exceed_consignment = REGISTRY[
    "data-centre-packed-racks-exceed-consignment"
]
medical_imaging_crated_scanners_exceed_consignment = REGISTRY[
    "medical-imaging-crated-scanners-exceed-consignment"
]
