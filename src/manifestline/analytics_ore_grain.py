"""Analytics SpecialistC: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import health_spec
from manifestline.engine import Engine


def iron_ore_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Iron ore logistics shipments by ore kind, assays and lots."""
    return health_spec(
        _Scope(engine, actor),
        ("iron_ore_shipment", "ore_kind", "wagon_count", "shipments"),
        ("iron_ore_assay_certificate", "assays_by_state", "assay_pass_bp"),
        ("iron_ore_stockpile_lot", "lot_weight_grams", ("loaded",), "loaded_lot_weight_grams"),
        (
            "iron_ore_train_rake",
            "rail_operator",
            "rake_weight_grams",
            ("loaded", "departed"),
            "grouped_grams_by_rail_operator",
        ),
        ("iron_ore_moisture_declaration", "moisture_basis", "declarations_by_moisture_basis"),
    )


def coking_coal_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Coking coal logistics shipments by coal kind, assays and lots."""
    return health_spec(
        _Scope(engine, actor),
        ("coking_coal_shipment", "coal_kind", "wagon_count", "shipments"),
        ("coking_coal_quality_certificate", "assays_by_state", "assay_pass_bp"),
        (
            "coking_coal_wash_lot",
            "lot_weight_grams",
            ("stockpiled",),
            "stockpiled_lot_weight_grams",
        ),
        (
            "coking_coal_rail_consist",
            "rail_operator",
            "consist_grams",
            ("loaded", "departed"),
            "grouped_grams_by_rail_operator",
        ),
        ("coking_coal_dangerous_goods_declaration", "hazard_kind", "declarations_by_hazard_kind"),
    )


def wood_pellet_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Wood pellet logistics shipments by pellet kind, assays and lots."""
    return health_spec(
        _Scope(engine, actor),
        ("wood_pellet_shipment", "pellet_kind", "bag_count", "shipments"),
        ("wood_pellet_quality_certificate", "assays_by_state", "assay_pass_bp"),
        ("wood_pellet_production_lot", "lot_weight_grams", ("bagged",), "bagged_lot_weight_grams"),
        (
            "wood_pellet_vessel_loading_order",
            "loader_name",
            "loaded_grams",
            ("trimmed", "completed"),
            "grouped_grams_by_loader_name",
        ),
        ("wood_pellet_sustainability_declaration", "scheme_kind", "declarations_by_scheme_kind"),
    )


def wheat_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Wheat export logistics shipments by wheat kind, assays and lots."""
    return health_spec(
        _Scope(engine, actor),
        ("wheat_export_shipment", "wheat_kind", "wagon_count", "shipments"),
        ("wheat_quality_certificate", "assays_by_state", "assay_pass_bp"),
        ("wheat_elevator_lot", "lot_weight_grams", ("shipped",), "shipped_lot_weight_grams"),
        (
            "wheat_barge_loading_order",
            "loader_name",
            "loaded_grams",
            ("trimmed", "completed"),
            "grouped_grams_by_loader_name",
        ),
        ("wheat_phytosanitary_certificate", "treatment_kind", "declarations_by_treatment_kind"),
    )


def rice_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Rice export logistics shipments by rice kind, assays and lots."""
    return health_spec(
        _Scope(engine, actor),
        ("rice_export_shipment", "rice_kind", "bag_count", "shipments"),
        ("rice_quality_certificate", "assays_by_state", "assay_pass_bp"),
        ("rice_milling_lot", "lot_weight_grams", ("bagged",), "bagged_lot_weight_grams"),
        (
            "rice_container_stuffing_order",
            "depot_name",
            "stuffed_grams",
            ("sealed", "despatched"),
            "grouped_grams_by_depot_name",
        ),
        ("rice_origin_declaration", "origin_kind", "declarations_by_origin_kind"),
    )


def barley_malt_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Barley malt logistics shipments by malt kind, assays and lots."""
    return health_spec(
        _Scope(engine, actor),
        ("barley_malt_shipment", "malt_kind", "bag_count", "shipments"),
        ("barley_malt_analysis_certificate", "assays_by_state", "assay_pass_bp"),
        ("barley_malting_lot", "lot_weight_grams", ("bagged",), "bagged_lot_weight_grams"),
        (
            "barley_malt_bagging_order",
            "line_name",
            "bagged_grams",
            ("sealed", "despatched"),
            "grouped_grams_by_line_name",
        ),
        ("barley_malt_food_safety_declaration", "hazard_kind", "declarations_by_hazard_kind"),
    )
