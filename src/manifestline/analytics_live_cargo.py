"""Analytics SpecialistB analytics over specialist freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def tyre_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Tyre consignments by class, batch inspections and fleet fitting."""
    q = _Scope(engine, actor)
    loads = q.totals("tyre_consignment", ("pallet_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("tyre_batch_inspection")
    dispatched = q.totals("tyre_retread_run", ("tread_rubber_grams",), ("dispatched",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("tyre_consignment"),
        "consignments_by_tyre_class": q.count("tyre_consignment", "tyre_class"),
        "pallet_count": loads["pallet_count"],
        "freight_cents": loads["freight_cents"],
        "tyre_batch_inspection_by_state": checks,
        "check_pass_bp": ratio_bp(passed, passed + failed),
        "dispatched_tread_rubber_grams": dispatched["tread_rubber_grams"],
        "pallet_positions_by_warehouse": q.group(
            "tyre_warehouse_allocation",
            "warehouse_name",
            "pallet_positions",
            ("picked", "shipped"),
        ),
        "warranty_claims_by_kind": q.count("tyre_warranty_claim", "claim_kind"),
    }


def equine_transport_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Equine consignments by horse class, vet checks and stabling."""
    q = _Scope(engine, actor)
    loads = q.totals("equine_consignment", ("horse_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("equine_vet_check")
    occupied = q.totals("equine_stable_allocation", ("stall_count",), ("occupied",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("equine_consignment"),
        "consignments_by_horse_class": q.count("equine_consignment", "horse_class"),
        "horse_count": loads["horse_count"],
        "freight_cents": loads["freight_cents"],
        "equine_vet_check_by_state": checks,
        "check_pass_bp": ratio_bp(passed, passed + failed),
        "occupied_stalls": occupied["stall_count"],
        "feed_grams_by_kind": q.group(
            "equine_feed_supply", "feed_kind", "feed_grams", ("fed", "reconciled")
        ),
        "passport_checks_by_document": q.count("equine_passport_check", "document_kind"),
    }


def floriculture_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Floriculture consignments by flower kind, grading and cold rooms."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "floriculture_consignment", ("stem_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("floriculture_quality_grade")
    dispatched = q.totals("floriculture_cold_room", ("crate_count",), ("dispatched",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("floriculture_consignment"),
        "consignments_by_flower_kind": q.count("floriculture_consignment", "flower_kind"),
        "stem_count": loads["stem_count"],
        "freight_cents": loads["freight_cents"],
        "floriculture_quality_grade_by_state": checks,
        "check_pass_bp": ratio_bp(passed, passed + failed),
        "dispatched_crates": dispatched["crate_count"],
        "buckets_by_florist": q.group(
            "floriculture_delivery_round",
            "florist_name",
            "bucket_count",
            ("delivered", "signed"),
        ),
        "certificates_by_pest": q.count("floriculture_phytosanitary_certificate", "pest_kind"),
    }


def seafood_cold_chain_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Seafood consignments by species, temperature checks and icing."""
    q = _Scope(engine, actor)
    loads = q.totals("seafood_consignment", ("crate_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("seafood_temperature_check")
    loaded = q.totals("seafood_ice_supply", ("ice_grams",), ("loaded", "reconciled"))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("seafood_consignment"),
        "consignments_by_species": q.count("seafood_consignment", "species"),
        "crate_count": loads["crate_count"],
        "freight_cents": loads["freight_cents"],
        "seafood_temperature_check_by_state": checks,
        "check_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_ice_grams": loaded["ice_grams"],
        "crates_by_market": q.group(
            "seafood_market_delivery",
            "market_name",
            "delivered_crates",
            ("weighed", "invoiced"),
        ),
        "audits_by_kind": q.count("seafood_hygiene_audit", "audit_kind"),
    }


def beverage_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Beverage consignments by kind, keg pool and cold chain."""
    q = _Scope(engine, actor)
    loads = q.totals("beverage_consignment", ("case_count", "freight_cents"), (), ("cancelled",))
    inspections = q.count("beverage_bottle_inspection")
    dispatched = q.totals("beverage_keg_pool", ("keg_count",), ("dispatched",))
    passed, failed = inspections.get("passed", 0), inspections.get("failed", 0)
    return {
        "consignments_by_state": q.count("beverage_consignment"),
        "consignments_by_beverage_kind": q.count("beverage_consignment", "beverage_kind"),
        "case_count": loads["case_count"],
        "freight_cents": loads["freight_cents"],
        "inspections_by_state": inspections,
        "inspection_pass_bp": ratio_bp(passed, passed + failed),
        "dispatched_keg_count": dispatched["keg_count"],
        "crate_count_by_outlet_name": q.group(
            "beverage_route_delivery",
            "outlet_name",
            "crate_count",
            ("signed", "invoiced"),
        ),
        "beverage_cold_chain_audit_by_auditor_name": q.count(
            "beverage_cold_chain_audit", "auditor_name"
        ),
    }


def cosmetics_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Cosmetics consignments by family, expiry checks and sample kits."""
    q = _Scope(engine, actor)
    loads = q.totals("cosmetics_consignment", ("carton_count", "freight_cents"), (), ("cancelled",))
    inspections = q.count("cosmetics_expiry_check")
    dispatched = q.totals("cosmetics_sample_kit", ("kit_count",), ("shipped", "delivered"))
    passed, failed = inspections.get("passed", 0), inspections.get("failed", 0)
    return {
        "consignments_by_state": q.count("cosmetics_consignment"),
        "consignments_by_product_family": q.count("cosmetics_consignment", "product_family"),
        "carton_count": loads["carton_count"],
        "freight_cents": loads["freight_cents"],
        "inspections_by_state": inspections,
        "inspection_pass_bp": ratio_bp(passed, passed + failed),
        "dispatched_kit_count": dispatched["kit_count"],
        "label_count_by_market": q.group(
            "cosmetics_label_compliance",
            "market",
            "label_count",
            ("approved",),
        ),
        "cosmetics_sample_kit_by_campaign_name": q.count("cosmetics_sample_kit", "campaign_name"),
    }


def footwear_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Footwear consignments by kind, carton QC and store allocation."""
    q = _Scope(engine, actor)
    loads = q.totals("footwear_consignment", ("pair_count", "freight_cents"), (), ("cancelled",))
    inspections = q.count("footwear_carton_qc")
    dispatched = q.totals(
        "footwear_store_allocation", ("allocated_pair_count",), ("shipped", "delivered")
    )
    passed, failed = inspections.get("passed", 0), inspections.get("failed", 0)
    return {
        "consignments_by_state": q.count("footwear_consignment"),
        "consignments_by_footwear_kind": q.count("footwear_consignment", "footwear_kind"),
        "pair_count": loads["pair_count"],
        "freight_cents": loads["freight_cents"],
        "inspections_by_state": inspections,
        "inspection_pass_bp": ratio_bp(passed, passed + failed),
        "dispatched_allocated_pair_count": dispatched["allocated_pair_count"],
        "allocated_pair_count_by_store_name": q.group(
            "footwear_store_allocation",
            "store_name",
            "allocated_pair_count",
            ("shipped", "delivered"),
        ),
        "footwear_moisture_test_by_method": q.count("footwear_moisture_test", "method"),
    }


def rail_wagon_leasing_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Wagon leases by kind, inspections and maintenance."""
    q = _Scope(engine, actor)
    loads = q.totals("rail_wagon_lease", ("wagon_count", "freight_cents"), (), ("cancelled",))
    inspections = q.count("rail_wagon_inspection")
    dispatched = q.totals("rail_wagon_maintenance_job", ("parts_count",), ("completed",))
    passed, failed = inspections.get("passed", 0), inspections.get("failed", 0)
    return {
        "consignments_by_state": q.count("rail_wagon_lease"),
        "consignments_by_wagon_kind": q.count("rail_wagon_lease", "wagon_kind"),
        "wagon_count": loads["wagon_count"],
        "freight_cents": loads["freight_cents"],
        "inspections_by_state": inspections,
        "inspection_pass_bp": ratio_bp(passed, passed + failed),
        "dispatched_parts_count": dispatched["parts_count"],
        "invoice_cents_by_billing_period": q.group(
            "rail_wagon_hire_invoice",
            "billing_period",
            "invoice_cents",
            ("issued", "paid"),
        ),
        "rail_wagon_cleaning_certificate_by_cleaning_kind": q.count(
            "rail_wagon_cleaning_certificate", "cleaning_kind"
        ),
    }
