"""Round-8c services: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import position_head
from manifestline.validation import ratio_bp


def iron_ore_shipment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one iron ore shipment."""
    q = _bound(engine, actor, "iron_ore_shipment", parent_id)
    test = q.states("iron_ore_assay_certificate")
    lot = q.totals("iron_ore_stockpile_lot", ("wagon_count", "handling_cents"), ("loaded",))
    stored = q.totals("iron_ore_port_stockyard_receipt", ("wagon_count",), ("stored", "reclaimed"))
    extra = q.totals("iron_ore_ship_loader_run", ("loaded_grams",), ("completed",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "ore_kind", "grade_class", "wagon_count") | {
        "loaded_lot_wagon_count": lot["wagon_count"],
        "loaded_lot_cents": lot["handling_cents"],
        "loaded_lot_bp": ratio_bp(lot["wagon_count"], int(q.row["wagon_count"] or 0)),
        "stored_wagon_count": stored["wagon_count"],
        "loaded_grams": extra["loaded_grams"],
        "assay_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }


def coking_coal_shipment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one coking coal shipment."""
    q = _bound(engine, actor, "coking_coal_shipment", parent_id)
    test = q.states("coking_coal_quality_certificate")
    lot = q.totals("coking_coal_wash_lot", ("wagon_count", "washing_cents"), ("stockpiled",))
    stored = q.totals("coking_coal_stockpile_receipt", ("wagon_count",), ("stored", "reclaimed"))
    extra = q.totals("coking_coal_port_loading_order", ("loaded_grams",), ("completed",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "coal_kind", "rank_class", "wagon_count") | {
        "stockpiled_lot_wagon_count": lot["wagon_count"],
        "stockpiled_lot_cents": lot["washing_cents"],
        "stockpiled_lot_bp": ratio_bp(lot["wagon_count"], int(q.row["wagon_count"] or 0)),
        "stored_wagon_count": stored["wagon_count"],
        "loaded_grams": extra["loaded_grams"],
        "assay_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }


def wood_pellet_shipment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one wood pellet shipment."""
    q = _bound(engine, actor, "wood_pellet_shipment", parent_id)
    test = q.states("wood_pellet_quality_certificate")
    lot = q.totals("wood_pellet_production_lot", ("bag_count", "production_cents"), ("bagged",))
    stored = q.totals("wood_pellet_silo_receipt", ("bag_count",), ("stored", "released"))
    extra = q.totals("wood_pellet_bagging_run", ("bagged_grams",), ("palletised",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "pellet_kind", "certification_class", "bag_count") | {
        "bagged_lot_bag_count": lot["bag_count"],
        "bagged_lot_cents": lot["production_cents"],
        "bagged_lot_bp": ratio_bp(lot["bag_count"], int(q.row["bag_count"] or 0)),
        "stored_bag_count": stored["bag_count"],
        "bagged_grams": extra["bagged_grams"],
        "assay_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }


def wheat_export_shipment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one wheat export shipment."""
    q = _bound(engine, actor, "wheat_export_shipment", parent_id)
    test = q.states("wheat_quality_certificate")
    lot = q.totals("wheat_elevator_lot", ("wagon_count", "handling_cents"), ("shipped",))
    stored = q.totals("wheat_silo_receipt", ("wagon_count",), ("stored", "released"))
    extra = q.totals("wheat_barge_loading_order", ("loaded_grams",), ("completed",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "wheat_kind", "grade_class", "wagon_count") | {
        "shipped_lot_wagon_count": lot["wagon_count"],
        "shipped_lot_cents": lot["handling_cents"],
        "shipped_lot_bp": ratio_bp(lot["wagon_count"], int(q.row["wagon_count"] or 0)),
        "stored_wagon_count": stored["wagon_count"],
        "loaded_grams": extra["loaded_grams"],
        "assay_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }


def rice_export_shipment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one rice export shipment."""
    q = _bound(engine, actor, "rice_export_shipment", parent_id)
    test = q.states("rice_quality_certificate")
    lot = q.totals("rice_milling_lot", ("bag_count", "milling_cents"), ("bagged",))
    stored = q.totals("rice_warehouse_receipt", ("bag_count",), ("stored", "released"))
    extra = q.totals("rice_container_stuffing_order", ("stuffed_grams",), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "rice_kind", "grade_class", "bag_count") | {
        "bagged_lot_bag_count": lot["bag_count"],
        "bagged_lot_cents": lot["milling_cents"],
        "bagged_lot_bp": ratio_bp(lot["bag_count"], int(q.row["bag_count"] or 0)),
        "stored_bag_count": stored["bag_count"],
        "stuffed_grams": extra["stuffed_grams"],
        "assay_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }


def barley_malt_shipment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one barley malt shipment."""
    q = _bound(engine, actor, "barley_malt_shipment", parent_id)
    test = q.states("barley_malt_analysis_certificate")
    lot = q.totals("barley_malting_lot", ("bag_count", "malting_cents"), ("bagged",))
    stored = q.totals("barley_malt_silo_receipt", ("bag_count",), ("stored", "released"))
    extra = q.totals("barley_kilning_run", ("kilned_grams",), ("cooled",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "malt_kind", "barley_class", "bag_count") | {
        "bagged_lot_bag_count": lot["bag_count"],
        "bagged_lot_cents": lot["malting_cents"],
        "bagged_lot_bp": ratio_bp(lot["bag_count"], int(q.row["bag_count"] or 0)),
        "stored_bag_count": stored["bag_count"],
        "kilned_grams": extra["kilned_grams"],
        "assay_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }
