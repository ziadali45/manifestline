"""Analytics SpecialistB: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import health_spec
from manifestline.engine import Engine


def methanol_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Methanol consignments by grade kind, purity assays and shore tank lots."""
    return health_spec(
        _Scope(engine, actor),
        ("methanol_consignment", "grade_kind", "tank_count", "consignments"),
        ("methanol_purity_assay", "purity_assays_by_state", "purity_assays_pass_bp"),
        ("methanol_shore_tank_lot", "lot_weight_grams", ("loaded",), "loaded_lot_weight_grams"),
        (
            "methanol_bunkering_delivery",
            "vessel_name",
            "delivery_grams",
            ("delivered", "completed"),
            "delivered_grams_by_vessel_name",
        ),
        (
            "methanol_dangerous_goods_declaration",
            "hazard_class",
            "dangerous_goods_declarations_by_hazard_class",
        ),
    )


def soda_ash_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Soda ash consignments by soda kind, assays and silo lots."""
    return health_spec(
        _Scope(engine, actor),
        ("soda_ash_consignment", "soda_kind", "bag_count", "consignments"),
        ("soda_ash_assay_certificate", "assays_by_state", "assays_pass_bp"),
        ("soda_ash_silo_lot", "lot_weight_grams", ("loaded",), "loaded_lot_weight_grams"),
        (
            "soda_ash_bagging_run",
            "bag_kind",
            "filled_grams",
            ("sealed", "palletised"),
            "filled_grams_by_bag_kind",
        ),
        ("soda_ash_export_declaration", "end_use_kind", "export_declarations_by_end_use"),
    )


def salt_bulk_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Salt consignments by salt kind, purity assays and stockpile lots."""
    return health_spec(
        _Scope(engine, actor),
        ("salt_bulk_consignment", "salt_kind", "hold_count", "consignments"),
        ("salt_purity_assay", "purity_assays_by_state", "purity_assays_pass_bp"),
        ("salt_stockpile_lot", "lot_weight_grams", ("loaded",), "loaded_lot_weight_grams"),
        (
            "salt_deicing_delivery",
            "depot_name",
            "delivery_grams",
            ("despatched", "delivered"),
            "delivered_grams_by_depot_name",
        ),
        ("salt_food_safety_declaration", "standard_kind", "food_safety_declarations_by_standard"),
    )


def gypsum_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Gypsum consignments by gypsum kind, purity assays and quarry lots."""
    return health_spec(
        _Scope(engine, actor),
        ("gypsum_consignment", "gypsum_kind", "wagon_count", "consignments"),
        ("gypsum_purity_assay", "purity_assays_by_state", "purity_assays_pass_bp"),
        ("gypsum_quarry_lot", "lot_weight_grams", ("loaded",), "loaded_lot_weight_grams"),
        (
            "gypsum_board_plant_delivery",
            "plant_name",
            "delivery_grams",
            ("despatched", "delivered"),
            "delivered_grams_by_plant_name",
        ),
        ("gypsum_radioactivity_declaration", "source_kind", "radioactivity_declarations_by_source"),
    )


def copper_concentrate_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Copper concentrate consignments by kind, assays and stockpile lots."""
    return health_spec(
        _Scope(engine, actor),
        ("copper_concentrate_consignment", "concentrate_kind", "hold_count", "consignments"),
        ("copper_concentrate_assay_certificate", "assays_by_state", "assays_pass_bp"),
        (
            "copper_concentrate_stockpile_lot",
            "lot_weight_grams",
            ("loaded",),
            "loaded_lot_weight_grams",
        ),
        (
            "copper_concentrate_smelter_delivery",
            "smelter_name",
            "delivery_grams",
            ("despatched", "delivered"),
            "delivered_grams_by_smelter_name",
        ),
        (
            "copper_concentrate_imsbc_declaration",
            "cargo_group",
            "imsbc_declarations_by_cargo_group",
        ),
    )


def manganese_ore_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Manganese ore consignments by ore kind, assays and stockpile lots."""
    return health_spec(
        _Scope(engine, actor),
        ("manganese_ore_consignment", "ore_kind", "hold_count", "consignments"),
        ("manganese_ore_assay_certificate", "assays_by_state", "assays_pass_bp"),
        ("manganese_ore_stockpile_lot", "lot_weight_grams", ("loaded",), "loaded_lot_weight_grams"),
        (
            "manganese_ore_ferroalloy_delivery",
            "plant_name",
            "delivery_grams",
            ("despatched", "delivered"),
            "delivered_grams_by_plant_name",
        ),
        ("manganese_ore_export_declaration", "end_use_kind", "export_declarations_by_end_use"),
    )
