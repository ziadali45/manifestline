"""Health analytics for round-8b freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def methanol_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Methanol consignments by grade kind, purity assays and shore tank lots."""
    q = _Scope(engine, actor)
    loads = q.totals("methanol_consignment", ("tank_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("methanol_purity_assay")
    done = q.totals("methanol_shore_tank_lot", ("lot_weight_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("methanol_consignment"),
        "consignments_by_grade_kind": q.count("methanol_consignment", "grade_kind"),
        "tank_count": loads["tank_count"],
        "freight_cents": loads["freight_cents"],
        "purity_assays_by_state": checks,
        "purity_assays_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_lot_weight_grams": done["lot_weight_grams"],
        "delivered_grams_by_vessel_name": q.group(
            "methanol_bunkering_delivery",
            "vessel_name",
            "delivery_grams",
            ("delivered", "completed"),
        ),
        "dangerous_goods_declarations_by_hazard_class": q.count(
            "methanol_dangerous_goods_declaration", "hazard_class"
        ),
    }


def soda_ash_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Soda ash consignments by soda kind, assays and silo lots."""
    q = _Scope(engine, actor)
    loads = q.totals("soda_ash_consignment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("soda_ash_assay_certificate")
    done = q.totals("soda_ash_silo_lot", ("lot_weight_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("soda_ash_consignment"),
        "consignments_by_soda_kind": q.count("soda_ash_consignment", "soda_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assays_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_lot_weight_grams": done["lot_weight_grams"],
        "filled_grams_by_bag_kind": q.group(
            "soda_ash_bagging_run",
            "bag_kind",
            "filled_grams",
            ("sealed", "palletised"),
        ),
        "export_declarations_by_end_use": q.count("soda_ash_export_declaration", "end_use_kind"),
    }


def salt_bulk_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Salt consignments by salt kind, purity assays and stockpile lots."""
    q = _Scope(engine, actor)
    loads = q.totals("salt_bulk_consignment", ("hold_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("salt_purity_assay")
    done = q.totals("salt_stockpile_lot", ("lot_weight_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("salt_bulk_consignment"),
        "consignments_by_salt_kind": q.count("salt_bulk_consignment", "salt_kind"),
        "hold_count": loads["hold_count"],
        "freight_cents": loads["freight_cents"],
        "purity_assays_by_state": checks,
        "purity_assays_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_lot_weight_grams": done["lot_weight_grams"],
        "delivered_grams_by_depot_name": q.group(
            "salt_deicing_delivery",
            "depot_name",
            "delivery_grams",
            ("despatched", "delivered"),
        ),
        "food_safety_declarations_by_standard": q.count(
            "salt_food_safety_declaration", "standard_kind"
        ),
    }


def gypsum_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Gypsum consignments by gypsum kind, purity assays and quarry lots."""
    q = _Scope(engine, actor)
    loads = q.totals("gypsum_consignment", ("wagon_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("gypsum_purity_assay")
    done = q.totals("gypsum_quarry_lot", ("lot_weight_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("gypsum_consignment"),
        "consignments_by_gypsum_kind": q.count("gypsum_consignment", "gypsum_kind"),
        "wagon_count": loads["wagon_count"],
        "freight_cents": loads["freight_cents"],
        "purity_assays_by_state": checks,
        "purity_assays_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_lot_weight_grams": done["lot_weight_grams"],
        "delivered_grams_by_plant_name": q.group(
            "gypsum_board_plant_delivery",
            "plant_name",
            "delivery_grams",
            ("despatched", "delivered"),
        ),
        "radioactivity_declarations_by_source": q.count(
            "gypsum_radioactivity_declaration", "source_kind"
        ),
    }


def copper_concentrate_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Copper concentrate consignments by kind, assays and stockpile lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "copper_concentrate_consignment", ("hold_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("copper_concentrate_assay_certificate")
    done = q.totals("copper_concentrate_stockpile_lot", ("lot_weight_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("copper_concentrate_consignment"),
        "consignments_by_concentrate_kind": q.count(
            "copper_concentrate_consignment", "concentrate_kind"
        ),
        "hold_count": loads["hold_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assays_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_lot_weight_grams": done["lot_weight_grams"],
        "delivered_grams_by_smelter_name": q.group(
            "copper_concentrate_smelter_delivery",
            "smelter_name",
            "delivery_grams",
            ("despatched", "delivered"),
        ),
        "imsbc_declarations_by_cargo_group": q.count(
            "copper_concentrate_imsbc_declaration", "cargo_group"
        ),
    }


def manganese_ore_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Manganese ore consignments by ore kind, assays and stockpile lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "manganese_ore_consignment", ("hold_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("manganese_ore_assay_certificate")
    done = q.totals("manganese_ore_stockpile_lot", ("lot_weight_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("manganese_ore_consignment"),
        "consignments_by_ore_kind": q.count("manganese_ore_consignment", "ore_kind"),
        "hold_count": loads["hold_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assays_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_lot_weight_grams": done["lot_weight_grams"],
        "delivered_grams_by_plant_name": q.group(
            "manganese_ore_ferroalloy_delivery",
            "plant_name",
            "delivery_grams",
            ("despatched", "delivered"),
        ),
        "export_declarations_by_end_use": q.count(
            "manganese_ore_export_declaration", "end_use_kind"
        ),
    }
