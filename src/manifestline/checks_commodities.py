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

from manifestline.checks_common import compare_declared as _compare
from manifestline.checks_common import summed as _summed
from manifestline.engine import Engine

CheckFunc = Callable[[Engine, str, date], list[dict[str, Any]]]


def _packed(
    engine: Engine,
    actor: str,
    name: str,
    parent: str,
    parent_states: tuple[str, ...],
    field: str,
    child: str,
    child_states: tuple[str, ...],
    detail: str,
) -> list[dict[str, Any]]:
    """Declared parent count vs summed packed/despatch child count."""
    return _compare(
        engine,
        actor,
        name=name,
        entity=parent,
        states=parent_states,
        field=field,
        accounted=_summed(engine, actor, child, parent, field, child_states),
        exceeds=True,
        detail=lambda total, declared: detail.format(total=total, declared=declared),
    )


def tea_packed_chests_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "tea-packed-chests-exceed-consignment",
        "tea_consignment",
        ("blended", "shipped", "delivered"),
        "chest_count",
        "tea_chest_packing_order",
        ("lined", "filled", "sealed", "despatched"),
        "chest packing orders sealed {total} chests against {declared} consigned",
    )


def sesame_bagged_bags_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "sesame-bagged-bags-exceed-consignment",
        "sesame_consignment",
        ("cleaned", "shipped", "delivered"),
        "bag_count",
        "sesame_bagging_order",
        ("filled", "stitched", "despatched"),
        "bagging orders stitched {total} sesame bags against {declared} consigned",
    )


def flax_pressed_bales_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "flax-pressed-bales-exceed-consignment",
        "flax_consignment",
        ("scotched", "shipped", "delivered"),
        "bale_count",
        "flax_bale_pressing_order",
        ("pressed", "wrapped", "despatched"),
        "bale pressing orders wrapped {total} flax bales against {declared} consigned",
    )


def hemp_wrapped_bales_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "hemp-wrapped-bales-exceed-consignment",
        "hemp_consignment",
        ("decorticated", "shipped", "delivered"),
        "bale_count",
        "hemp_bale_wrapping_order",
        ("wrapped", "strapped", "despatched"),
        "bale wrapping orders strapped {total} hemp bales against {declared} consigned",
    )


def sisal_pressed_bales_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "sisal-pressed-bales-exceed-consignment",
        "sisal_consignment",
        ("graded", "shipped", "delivered"),
        "bale_count",
        "sisal_bale_pressing_order",
        ("pressed", "hooped", "despatched"),
        "bale pressing orders hooped {total} sisal bales against {declared} consigned",
    )


def coir_strapped_bales_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "coir-strapped-bales-exceed-consignment",
        "coir_consignment",
        ("cured", "shipped", "delivered"),
        "bale_count",
        "coir_bale_strapping_order",
        ("compressed", "strapped", "despatched"),
        "bale strapping orders compressed {total} coir bales against {declared} consigned",
    )


def ramie_packed_bales_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "ramie-packed-bales-exceed-consignment",
        "ramie_consignment",
        ("degummed", "shipped", "delivered"),
        "bale_count",
        "ramie_bale_packing_order",
        ("packed", "stitched", "despatched"),
        "bale packing orders stitched {total} ramie bales against {declared} consigned",
    )


def quinoa_packed_bags_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "quinoa-packed-bags-exceed-consignment",
        "quinoa_consignment",
        ("packed", "shipped", "delivered"),
        "bag_count",
        "quinoa_packing_order",
        ("filled", "sealed", "despatched"),
        "packing orders sealed {total} quinoa bags against {declared} consigned",
    )


def lentil_packed_bags_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "lentil-packed-bags-exceed-consignment",
        "lentil_consignment",
        ("packed", "shipped", "delivered"),
        "bag_count",
        "lentil_packing_order",
        ("filled", "sealed", "despatched"),
        "packing orders sealed {total} lentil bags against {declared} consigned",
    )


def chickpea_packed_bags_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "chickpea-packed-bags-exceed-consignment",
        "chickpea_consignment",
        ("packed", "shipped", "delivered"),
        "bag_count",
        "chickpea_packing_order",
        ("filled", "sealed", "despatched"),
        "packing orders sealed {total} chickpea bags against {declared} consigned",
    )


def soybean_bagged_bags_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "soybean-bagged-bags-exceed-consignment",
        "soybean_consignment",
        ("bagged", "shipped", "delivered"),
        "bag_count",
        "soybean_bagging_order",
        ("filled", "sealed", "despatched"),
        "bagging orders sealed {total} soybean bags against {declared} consigned",
    )


def maize_loaded_wagons_exceed_shipment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "maize-loaded-wagons-exceed-shipment",
        "maize_export_shipment",
        ("loaded", "shipped", "delivered"),
        "wagon_count",
        "maize_loading_order",
        ("staged", "loaded", "despatched"),
        "loading orders despatched {total} wagons against {declared} contracted for shipment",
    )


def sorghum_packed_bags_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "sorghum-packed-bags-exceed-consignment",
        "sorghum_consignment",
        ("packed", "shipped", "delivered"),
        "bag_count",
        "sorghum_packing_order",
        ("filled", "sealed", "despatched"),
        "packing orders sealed {total} sorghum bags against {declared} consigned",
    )


def millet_packed_bags_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _packed(
        engine,
        actor,
        "millet-packed-bags-exceed-consignment",
        "millet_consignment",
        ("packed", "shipped", "delivered"),
        "bag_count",
        "millet_packing_order",
        ("filled", "sealed", "despatched"),
        "packing orders sealed {total} millet bags against {declared} consigned",
    )


REGISTRY: dict[str, CheckFunc] = {
    "tea-packed-chests-exceed-consignment": tea_packed_chests_exceed_consignment,
    "sesame-bagged-bags-exceed-consignment": sesame_bagged_bags_exceed_consignment,
    "flax-pressed-bales-exceed-consignment": flax_pressed_bales_exceed_consignment,
    "hemp-wrapped-bales-exceed-consignment": hemp_wrapped_bales_exceed_consignment,
    "sisal-pressed-bales-exceed-consignment": sisal_pressed_bales_exceed_consignment,
    "coir-strapped-bales-exceed-consignment": coir_strapped_bales_exceed_consignment,
    "ramie-packed-bales-exceed-consignment": ramie_packed_bales_exceed_consignment,
    "quinoa-packed-bags-exceed-consignment": quinoa_packed_bags_exceed_consignment,
    "lentil-packed-bags-exceed-consignment": lentil_packed_bags_exceed_consignment,
    "chickpea-packed-bags-exceed-consignment": chickpea_packed_bags_exceed_consignment,
    "soybean-bagged-bags-exceed-consignment": soybean_bagged_bags_exceed_consignment,
    "maize-loaded-wagons-exceed-shipment": maize_loaded_wagons_exceed_shipment,
    "sorghum-packed-bags-exceed-consignment": sorghum_packed_bags_exceed_consignment,
    "millet-packed-bags-exceed-consignment": millet_packed_bags_exceed_consignment,
}
