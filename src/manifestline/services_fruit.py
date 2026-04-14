"""Fruit services: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import assayed_position
from manifestline.services_common import bound as _bound


def banana_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one banana export logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "banana_consignment", parent_id),
        ("cultivar_kind", "pack_kind", "carton_count"),
        "banana_ripeness_assay",
        ("banana_plantation_lot", ("carton_count", "fruit_cents"), ("accepted",)),
        ("banana_cold_store_receipt", "carton_count", ("chilled", "released")),
        ("banana_carton_packing_order", ("carton_count", "packed_fruit_grams"), ("despatched",)),
    )


def citrus_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one citrus export logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "citrus_consignment", parent_id),
        ("variety_kind", "pack_kind", "carton_count"),
        "citrus_brix_assay",
        ("citrus_grove_lot", ("carton_count", "fruit_cents"), ("accepted",)),
        ("citrus_cold_store_receipt", "carton_count", ("chilled", "released")),
        ("citrus_carton_packing_order", ("carton_count", "packed_fruit_grams"), ("despatched",)),
    )


def avocado_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one avocado export logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "avocado_consignment", parent_id),
        ("variety_kind", "pack_kind", "tray_count"),
        "avocado_dry_matter_assay",
        ("avocado_orchard_lot", ("tray_count", "fruit_cents"), ("accepted",)),
        ("avocado_cold_store_receipt", "tray_count", ("chilled", "released")),
        ("avocado_tray_packing_order", ("tray_count", "packed_fruit_grams"), ("despatched",)),
    )


def mango_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one mango export logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "mango_consignment", parent_id),
        ("variety_kind", "pack_kind", "carton_count"),
        "mango_brix_assay",
        ("mango_orchard_lot", ("carton_count", "fruit_cents"), ("accepted",)),
        ("mango_cold_store_receipt", "carton_count", ("chilled", "released")),
        ("mango_carton_packing_order", ("carton_count", "packed_fruit_grams"), ("despatched",)),
    )


def pineapple_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one pineapple export logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "pineapple_consignment", parent_id),
        ("variety_kind", "pack_kind", "carton_count"),
        "pineapple_brix_assay",
        ("pineapple_field_lot", ("carton_count", "fruit_cents"), ("accepted",)),
        ("pineapple_cold_store_receipt", "carton_count", ("chilled", "released")),
        ("pineapple_carton_packing_order", ("carton_count", "packed_fruit_grams"), ("despatched",)),
    )


def grape_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one grape export logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "grape_consignment", parent_id),
        ("variety_kind", "pack_kind", "carton_count"),
        "grape_brix_assay",
        ("grape_vineyard_lot", ("carton_count", "fruit_cents"), ("accepted",)),
        ("grape_cold_store_receipt", "carton_count", ("chilled", "released")),
        ("grape_carton_packing_order", ("carton_count", "packed_fruit_grams"), ("despatched",)),
    )


def berry_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one berry export logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "berry_consignment", parent_id),
        ("berry_kind", "pack_kind", "punnet_count"),
        "berry_firmness_assay",
        ("berry_field_lot", ("punnet_count", "fruit_cents"), ("accepted",)),
        ("berry_cold_store_receipt", "punnet_count", ("chilled", "released")),
        ("berry_punnet_packing_order", ("punnet_count", "packed_berry_grams"), ("despatched",)),
    )
