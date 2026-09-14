"""Analytics SpecialistD analytics over specialist freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def aluminium_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Aluminium consignments by product form, coil inspections and packs."""
    q = _Scope(engine, actor)
    loads = q.totals("aluminium_consignment", ("bundle_count", "freight_cents"), (), ("cancelled",))
    inspections = q.count("aluminium_coil_inspection")
    shipped = q.totals("aluminium_ingot_bundle", ("bundle_weight_grams",), ("shipped",))
    passed, failed = inspections.get("passed", 0), inspections.get("failed", 0)
    return {
        "consignments_by_state": q.count("aluminium_consignment"),
        "consignments_by_product_form": q.count("aluminium_consignment", "product_form"),
        "bundle_count": loads["bundle_count"],
        "freight_cents": loads["freight_cents"],
        "coil_inspections_by_state": inspections,
        "coil_inspection_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_bundle_weight_grams": shipped["bundle_weight_grams"],
        "despatched_pack_grams_by_profile": q.group(
            "aluminium_extrusion_pack",
            "profile_name",
            "pack_weight_grams",
            ("despatched", "delivered"),
        ),
        "mill_certificates_by_test_kind": q.count("aluminium_mill_certificate", "test_kind"),
    }


def cotton_trade_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Cotton contracts by staple class, fibre tests and bale lots."""
    q = _Scope(engine, actor)
    loads = q.totals("cotton_contract", ("bale_count", "freight_cents"), (), ("cancelled",))
    tests = q.count("cotton_fibre_test")
    shipped = q.totals("cotton_bale_lot", ("lot_weight_grams",), ("shipped",))
    certified, failed = tests.get("certified", 0), tests.get("failed", 0)
    return {
        "contracts_by_state": q.count("cotton_contract"),
        "contracts_by_staple_class": q.count("cotton_contract", "staple_class"),
        "bale_count": loads["bale_count"],
        "freight_cents": loads["freight_cents"],
        "fibre_tests_by_state": tests,
        "fibre_test_certified_bp": ratio_bp(certified, certified + failed),
        "shipped_lot_weight_grams": shipped["lot_weight_grams"],
        "shipped_lot_grams_by_gin": q.group(
            "cotton_bale_lot",
            "gin_name",
            "lot_weight_grams",
            ("shipped",),
        ),
        "bale_lots_by_grade": q.count("cotton_bale_lot", "grade"),
    }


def glass_ceramics_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Glass and ceramic consignments by family, breakage and kiln batches."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "glass_ceramic_consignment",
        ("crate_count", "freight_cents"),
        (),
        ("cancelled",),
    )
    inspections = q.count("glass_ceramic_breakage_inspection")
    shipped = q.totals("glass_ceramic_crate_pack", ("pack_weight_grams",), ("shipped",))
    passed, failed = inspections.get("passed", 0), inspections.get("failed", 0)
    return {
        "consignments_by_state": q.count("glass_ceramic_consignment"),
        "consignments_by_product_family": q.count("glass_ceramic_consignment", "product_family"),
        "crate_count": loads["crate_count"],
        "freight_cents": loads["freight_cents"],
        "breakage_inspections_by_state": inspections,
        "breakage_inspection_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_pack_weight_grams": shipped["pack_weight_grams"],
        "graded_batch_grams_by_kiln": q.group(
            "glass_ceramic_kiln_batch",
            "kiln_name",
            "batch_weight_grams",
            ("graded",),
        ),
        "crate_packs_by_packing_kind": q.count("glass_ceramic_crate_pack", "packing_kind"),
    }


def cruise_ship_supply_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Cruise supply orders by category, cold-chain checks and provision lots."""
    q = _Scope(engine, actor)
    loads = q.totals("cruise_supply_order", ("pallet_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("cruise_supply_cold_chain_check")
    accepted = q.totals("cruise_supply_provision_lot", ("lot_weight_grams",), ("accepted",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "orders_by_state": q.count("cruise_supply_order"),
        "orders_by_supply_category": q.count("cruise_supply_order", "supply_category"),
        "pallet_count": loads["pallet_count"],
        "freight_cents": loads["freight_cents"],
        "cold_chain_checks_by_state": checks,
        "cold_chain_pass_bp": ratio_bp(passed, passed + failed),
        "accepted_lot_weight_grams": accepted["lot_weight_grams"],
        "issued_store_grams_by_store": q.group(
            "cruise_supply_bonded_store_issue",
            "store_name",
            "issue_weight_grams",
            ("issued", "reconciled"),
        ),
        "provision_lots_by_storage_zone": q.count("cruise_supply_provision_lot", "storage_zone"),
    }
