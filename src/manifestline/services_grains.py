"""Services Grains: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import position_head
from manifestline.validation import ratio_bp


def quinoa_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one quinoa consignment."""
    q = _bound(engine, actor, "quinoa_consignment", parent_id)
    test = q.states("quinoa_moisture_assay")
    lot = q.totals("quinoa_harvest_lot", ("bag_count", "lot_cents"), ("polished",))
    warehouse = q.totals("quinoa_warehouse_receipt", ("bag_count",), ("stored", "released"))
    packed = q.totals("quinoa_packing_order", ("bag_count", "packed_grams"), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "seed_kind", "pack_kind", "bag_count") | {
        "polished_bags": lot["bag_count"],
        "polished_lot_cents": lot["lot_cents"],
        "despatched_bags": packed["bag_count"],
        "despatched_packed_grams": packed["packed_grams"],
        "despatched_bags_bp": ratio_bp(packed["bag_count"], q.row["bag_count"]),
        "stored_bags": warehouse["bag_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def lentil_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one lentil consignment."""
    q = _bound(engine, actor, "lentil_consignment", parent_id)
    test = q.states("lentil_moisture_assay")
    lot = q.totals("lentil_harvest_lot", ("bag_count", "lot_cents"), ("polished",))
    warehouse = q.totals("lentil_warehouse_receipt", ("bag_count",), ("stored", "released"))
    packed = q.totals("lentil_packing_order", ("bag_count", "packed_grams"), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "lentil_kind", "pack_kind", "bag_count") | {
        "polished_bags": lot["bag_count"],
        "polished_lot_cents": lot["lot_cents"],
        "despatched_bags": packed["bag_count"],
        "despatched_packed_grams": packed["packed_grams"],
        "despatched_bags_bp": ratio_bp(packed["bag_count"], q.row["bag_count"] or 0)),
        "stored_bags": warehouse["bag_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def chickpea_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one chickpea consignment."""
    q = _bound(engine, actor, "chickpea_consignment", parent_id)
    test = q.states("chickpea_moisture_assay")
    lot = q.totals("chickpea_harvest_lot", ("bag_count", "lot_cents"), ("polished",))
    warehouse = q.totals("chickpea_warehouse_receipt", ("bag_count",), ("stored", "released"))
    packed = q.totals("chickpea_packing_order", ("bag_count", "packed_grams"), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "chickpea_kind", "pack_kind", "bag_count") | {
        "polished_bags": lot["bag_count"],
        "polished_lot_cents": lot["lot_cents"],
        "despatched_bags": packed["bag_count"],
        "despatched_packed_grams": packed["packed_grams"],
        "despatched_bags_bp": ratio_bp(packed["bag_count"], q.row["bag_count"] or 0)),
        "stored_bags": warehouse["bag_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def soybean_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one soybean consignment."""
    q = _bound(engine, actor, "soybean_consignment", parent_id)
    test = q.states("soybean_protein_assay")
    lot = q.totals("soybean_harvest_lot", ("bag_count", "lot_cents"), ("graded",))
    warehouse = q.totals("soybean_warehouse_receipt", ("bag_count",), ("stored", "released"))
    packed = q.totals("soybean_bagging_order", ("bag_count", "bagged_grams"), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "soybean_kind", "format_kind", "bag_count") | {
        "graded_bags": lot["bag_count"],
        "graded_lot_cents": lot["lot_cents"],
        "despatched_bags": packed["bag_count"],
        "despatched_bagged_grams": packed["bagged_grams"],
        "despatched_bags_bp": ratio_bp(packed["bag_count"], q.row["bag_count"] or 0)),
        "stored_bags": warehouse["bag_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def maize_export_shipment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one maize export shipment."""
    q = _bound(engine, actor, "maize_export_shipment", parent_id)
    test = q.states("maize_quality_assay")
    lot = q.totals("maize_elevator_lot", ("wagon_count", "lot_cents"), ("loaded",))
    warehouse = q.totals("maize_silo_receipt", ("wagon_count",), ("stored", "released"))
    packed = q.totals("maize_loading_order", ("wagon_count", "loaded_grams"), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "maize_kind", "grade_class", "wagon_count") | {
        "loaded_wagons": lot["wagon_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "despatched_wagons": packed["wagon_count"],
        "despatched_loaded_grams": packed["loaded_grams"],
        "despatched_wagons_bp": ratio_bp(packed["wagon_count"], q.row["wagon_count"] or 0)),
        "stored_wagons": warehouse["wagon_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def sorghum_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one sorghum consignment."""
    q = _bound(engine, actor, "sorghum_consignment", parent_id)
    test = q.states("sorghum_tannin_assay")
    lot = q.totals("sorghum_harvest_lot", ("bag_count", "lot_cents"), ("polished",))
    warehouse = q.totals("sorghum_warehouse_receipt", ("bag_count",), ("stored", "released"))
    packed = q.totals("sorghum_packing_order", ("bag_count", "packed_grams"), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "sorghum_kind", "pack_kind", "bag_count") | {
        "polished_bags": lot["bag_count"],
        "polished_lot_cents": lot["lot_cents"],
        "despatched_bags": packed["bag_count"],
        "despatched_packed_grams": packed["packed_grams"],
        "despatched_bags_bp": ratio_bp(packed["bag_count"], q.row["bag_count"] or 0)),
        "stored_bags": warehouse["bag_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def millet_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one millet consignment."""
    q = _bound(engine, actor, "millet_consignment", parent_id)
    test = q.states("millet_moisture_assay")
    lot = q.totals("millet_harvest_lot", ("bag_count", "lot_cents"), ("polished",))
    warehouse = q.totals("millet_warehouse_receipt", ("bag_count",), ("stored", "released"))
    packed = q.totals("millet_packing_order", ("bag_count", "packed_grams"), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "millet_kind", "pack_kind", "bag_count") | {
        "polished_bags": lot["bag_count"],
        "polished_lot_cents": lot["lot_cents"],
        "despatched_bags": packed["bag_count"],
        "despatched_packed_grams": packed["packed_grams"],
        "despatched_bags_bp": ratio_bp(packed["bag_count"], q.row["bag_count"] or 0)),
        "stored_bags": warehouse["bag_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }
