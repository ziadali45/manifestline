"""Health analytics for round-7 freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def solar_panel_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Solar panel consignments by module kind, flash tests and pallet lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "solar_panel_consignment", ("module_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("solar_panel_flash_test")
    done = q.totals("solar_panel_pallet_lot", ("lot_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("solar_panel_consignment"),
        "consignments_by_module_kind": q.count("solar_panel_consignment", "module_kind"),
        "module_count": loads["module_count"],
        "freight_cents": loads["freight_cents"],
        "flash_tests_by_state": checks,
        "flash_tests_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_lot_weight_grams": done["lot_weight_grams"],
        "despatched_bundle_grams_by_structure": q.group(
            "solar_mounting_structure_bundle",
            "structure_kind",
            "bundle_weight_grams",
            ("despatched", "delivered"),
        ),
        "inverter_crates_by_kind": q.count("solar_inverter_crate", "inverter_kind"),
    }


def spice_trade_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Spice consignments by spice kind, residue tests and sterilisation runs."""
    q = _Scope(engine, actor)
    loads = q.totals("spice_consignment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("spice_residue_test")
    done = q.totals("spice_bag_lot", ("lot_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("spice_consignment"),
        "consignments_by_spice_kind": q.count("spice_consignment", "spice_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "residue_tests_by_state": checks,
        "residue_tests_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_lot_weight_grams": done["lot_weight_grams"],
        "passed_batch_grams_by_plant": q.group(
            "spice_steam_sterilisation_run",
            "plant_name",
            "batch_grams",
            ("passed",),
        ),
        "consignments_by_pack_form": q.count("spice_consignment", "pack_form"),
    }


def tobacco_leaf_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Tobacco leaf consignments by leaf kind, moisture tests and auction lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "tobacco_leaf_consignment", ("case_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("tobacco_leaf_moisture_test")
    done = q.totals("tobacco_leaf_case_pack", ("pack_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("tobacco_leaf_consignment"),
        "consignments_by_leaf_kind": q.count("tobacco_leaf_consignment", "leaf_kind"),
        "case_count": loads["case_count"],
        "freight_cents": loads["freight_cents"],
        "moisture_tests_by_state": checks,
        "moisture_tests_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_pack_weight_grams": done["pack_weight_grams"],
        "sold_lot_grams_by_floor": q.group(
            "tobacco_leaf_auction_lot",
            "auction_floor",
            "lot_weight_grams",
            ("sold", "settled"),
        ),
        "fumigation_treatments_by_fumigant": q.count(
            "tobacco_leaf_fumigation_treatment", "fumigant"
        ),
    }


def wool_trade_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Wool consignments by wool kind, core tests and auction lots."""
    q = _Scope(engine, actor)
    loads = q.totals("wool_consignment", ("bale_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("wool_core_test_certificate")
    done = q.totals("wool_bale_lot", ("lot_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("wool_consignment"),
        "consignments_by_wool_kind": q.count("wool_consignment", "wool_kind"),
        "bale_count": loads["bale_count"],
        "freight_cents": loads["freight_cents"],
        "core_test_certificates_by_state": checks,
        "core_test_certificates_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_lot_weight_grams": done["lot_weight_grams"],
        "sold_lot_grams_by_sale_centre": q.group(
            "wool_auction_lot",
            "sale_centre",
            "lot_weight_grams",
            ("sold", "settled"),
        ),
        "mulesing_declarations_by_status": q.count("wool_mulesing_declaration", "status_kind"),
    }
