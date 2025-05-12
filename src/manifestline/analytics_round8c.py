"""Health analytics for round-8c freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def iron_ore_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Iron ore logistics shipments by ore kind, assays and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("iron_ore_shipment", ("wagon_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("iron_ore_assay_certificate")
    done = q.totals("iron_ore_stockpile_lot", ("lot_weight_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "shipments_by_state": q.count("iron_ore_shipment"),
        "shipments_by_ore_kind": q.count("iron_ore_shipment", "ore_kind"),
        "wagon_count": loads["wagon_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assay_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_lot_weight_grams": done["lot_weight_grams"],
        "grouped_grams_by_rail_operator": q.group(
            "iron_ore_train_rake",
            "rail_operator",
            "rake_weight_grams",
            ("loaded", "departed"),
        ),
        "declarations_by_moisture_basis": q.count(
            "iron_ore_moisture_declaration", "moisture_basis"
        ),
    }


def coking_coal_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Coking coal logistics shipments by coal kind, assays and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("coking_coal_shipment", ("wagon_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("coking_coal_quality_certificate")
    done = q.totals("coking_coal_wash_lot", ("lot_weight_grams",), ("stockpiled",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "shipments_by_state": q.count("coking_coal_shipment"),
        "shipments_by_coal_kind": q.count("coking_coal_shipment", "coal_kind"),
        "wagon_count": loads["wagon_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assay_pass_bp": ratio_bp(passed, passed + failed),
        "stockpiled_lot_weight_grams": done["lot_weight_grams"],
        "grouped_grams_by_rail_operator": q.group(
            "coking_coal_rail_consist",
            "rail_operator",
            "consist_grams",
            ("loaded", "departed"),
        ),
        "declarations_by_hazard_kind": q.count(
            "coking_coal_dangerous_goods_declaration", "hazard_kind"
        ),
    }


def wood_pellet_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Wood pellet logistics shipments by pellet kind, assays and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("wood_pellet_shipment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("wood_pellet_quality_certificate")
    done = q.totals("wood_pellet_production_lot", ("lot_weight_grams",), ("bagged",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "shipments_by_state": q.count("wood_pellet_shipment"),
        "shipments_by_pellet_kind": q.count("wood_pellet_shipment", "pellet_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assay_pass_bp": ratio_bp(passed, passed + failed),
        "bagged_lot_weight_grams": done["lot_weight_grams"],
        "grouped_grams_by_loader_name": q.group(
            "wood_pellet_vessel_loading_order",
            "loader_name",
            "loaded_grams",
            ("trimmed", "completed"),
        ),
        "declarations_by_scheme_kind": q.count(
            "wood_pellet_sustainability_declaration", "scheme_kind"
        ),
    }


def wheat_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Wheat export logistics shipments by wheat kind, assays and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("wheat_export_shipment", ("wagon_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("wheat_quality_certificate")
    done = q.totals("wheat_elevator_lot", ("lot_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "shipments_by_state": q.count("wheat_export_shipment"),
        "shipments_by_wheat_kind": q.count("wheat_export_shipment", "wheat_kind"),
        "wagon_count": loads["wagon_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assay_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_lot_weight_grams": done["lot_weight_grams"],
        "grouped_grams_by_loader_name": q.group(
            "wheat_barge_loading_order",
            "loader_name",
            "loaded_grams",
            ("trimmed", "completed"),
        ),
        "declarations_by_treatment_kind": q.count(
            "wheat_phytosanitary_certificate", "treatment_kind"
        ),
    }


def rice_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Rice export logistics shipments by rice kind, assays and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("rice_export_shipment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("rice_quality_certificate")
    done = q.totals("rice_milling_lot", ("lot_weight_grams",), ("bagged",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "shipments_by_state": q.count("rice_export_shipment"),
        "shipments_by_rice_kind": q.count("rice_export_shipment", "rice_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assay_pass_bp": ratio_bp(passed, passed + failed),
        "bagged_lot_weight_grams": done["lot_weight_grams"],
        "grouped_grams_by_depot_name": q.group(
            "rice_container_stuffing_order",
            "depot_name",
            "stuffed_grams",
            ("sealed", "despatched"),
        ),
        "declarations_by_origin_kind": q.count("rice_origin_declaration", "origin_kind"),
    }


def barley_malt_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Barley malt logistics shipments by malt kind, assays and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("barley_malt_shipment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("barley_malt_analysis_certificate")
    done = q.totals("barley_malting_lot", ("lot_weight_grams",), ("bagged",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "shipments_by_state": q.count("barley_malt_shipment"),
        "shipments_by_malt_kind": q.count("barley_malt_shipment", "malt_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assay_pass_bp": ratio_bp(passed, passed + failed),
        "bagged_lot_weight_grams": done["lot_weight_grams"],
        "grouped_grams_by_line_name": q.group(
            "barley_malt_bagging_order",
            "line_name",
            "bagged_grams",
            ("sealed", "despatched"),
        ),
        "declarations_by_hazard_kind": q.count(
            "barley_malt_food_safety_declaration", "hazard_kind"
        ),
    }
