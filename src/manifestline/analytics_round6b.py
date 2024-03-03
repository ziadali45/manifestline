"""Analytics Round6B analytics over round-6 freight areas."""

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
