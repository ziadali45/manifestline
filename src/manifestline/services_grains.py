"""Services Grains: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import assayed_position
from manifestline.services_common import bound as _bound


def quinoa_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one quinoa consignment."""
    return assayed_position(
        _bound(engine, actor, "quinoa_consignment", parent_id),
        ("seed_kind", "pack_kind", "bag_count"),
        "quinoa_moisture_assay",
        ("quinoa_harvest_lot", ("bag_count", "lot_cents"), ("polished",)),
        ("quinoa_warehouse_receipt", "bag_count", ("stored", "released")),
        ("quinoa_packing_order", ("bag_count", "packed_grams"), ("despatched",)),
        (
            "polished_bags",
            "polished_lot_cents",
            "despatched_bags",
            "despatched_packed_grams",
            "despatched_bags_bp",
            "stored_bags",
        ),
    )


def lentil_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one lentil consignment."""
    return assayed_position(
        _bound(engine, actor, "lentil_consignment", parent_id),
        ("lentil_kind", "pack_kind", "bag_count"),
        "lentil_moisture_assay",
        ("lentil_harvest_lot", ("bag_count", "lot_cents"), ("polished",)),
        ("lentil_warehouse_receipt", "bag_count", ("stored", "released")),
        ("lentil_packing_order", ("bag_count", "packed_grams"), ("despatched",)),
        (
            "polished_bags",
            "polished_lot_cents",
            "despatched_bags",
            "despatched_packed_grams",
            "despatched_bags_bp",
            "stored_bags",
        ),
    )


def chickpea_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one chickpea consignment."""
    return assayed_position(
        _bound(engine, actor, "chickpea_consignment", parent_id),
        ("chickpea_kind", "pack_kind", "bag_count"),
        "chickpea_moisture_assay",
        ("chickpea_harvest_lot", ("bag_count", "lot_cents"), ("polished",)),
        ("chickpea_warehouse_receipt", "bag_count", ("stored", "released")),
        ("chickpea_packing_order", ("bag_count", "packed_grams"), ("despatched",)),
        (
            "polished_bags",
            "polished_lot_cents",
            "despatched_bags",
            "despatched_packed_grams",
            "despatched_bags_bp",
            "stored_bags",
        ),
    )


def soybean_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one soybean consignment."""
    return assayed_position(
        _bound(engine, actor, "soybean_consignment", parent_id),
        ("soybean_kind", "format_kind", "bag_count"),
        "soybean_protein_assay",
        ("soybean_harvest_lot", ("bag_count", "lot_cents"), ("graded",)),
        ("soybean_warehouse_receipt", "bag_count", ("stored", "released")),
        ("soybean_bagging_order", ("bag_count", "bagged_grams"), ("despatched",)),
        (
            "graded_bags",
            "graded_lot_cents",
            "despatched_bags",
            "despatched_bagged_grams",
            "despatched_bags_bp",
            "stored_bags",
        ),
    )


def maize_export_shipment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one maize export shipment."""
    return assayed_position(
        _bound(engine, actor, "maize_export_shipment", parent_id),
        ("maize_kind", "grade_class", "wagon_count"),
        "maize_quality_assay",
        ("maize_elevator_lot", ("wagon_count", "lot_cents"), ("loaded",)),
        ("maize_silo_receipt", "wagon_count", ("stored", "released")),
        ("maize_loading_order", ("wagon_count", "loaded_grams"), ("despatched",)),
        (
            "loaded_wagons",
            "loaded_lot_cents",
            "despatched_wagons",
            "despatched_loaded_grams",
            "despatched_wagons_bp",
            "stored_wagons",
        ),
    )


def sorghum_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one sorghum consignment."""
    return assayed_position(
        _bound(engine, actor, "sorghum_consignment", parent_id),
        ("sorghum_kind", "pack_kind", "bag_count"),
        "sorghum_tannin_assay",
        ("sorghum_harvest_lot", ("bag_count", "lot_cents"), ("polished",)),
        ("sorghum_warehouse_receipt", "bag_count", ("stored", "released")),
        ("sorghum_packing_order", ("bag_count", "packed_grams"), ("despatched",)),
        (
            "polished_bags",
            "polished_lot_cents",
            "despatched_bags",
            "despatched_packed_grams",
            "despatched_bags_bp",
            "stored_bags",
        ),
    )


def millet_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one millet consignment."""
    return assayed_position(
        _bound(engine, actor, "millet_consignment", parent_id),
        ("millet_kind", "pack_kind", "bag_count"),
        "millet_moisture_assay",
        ("millet_harvest_lot", ("bag_count", "lot_cents"), ("polished",)),
        ("millet_warehouse_receipt", "bag_count", ("stored", "released")),
        ("millet_packing_order", ("bag_count", "packed_grams"), ("despatched",)),
        (
            "polished_bags",
            "polished_lot_cents",
            "despatched_bags",
            "despatched_packed_grams",
            "despatched_bags_bp",
            "stored_bags",
        ),
    )
