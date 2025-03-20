"""Health analytics for round-8a freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def lithium_brine_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Lithium brine logistics consignments by brine kind, assays and lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "lithium_brine_consignment", ("tanker_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("lithium_brine_assay_certificate")
    done = q.totals("lithium_carbonate_lot", ("lot_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("lithium_brine_consignment"),
        "consignments_by_brine_kind": q.count("lithium_brine_consignment", "brine_kind"),
        "tanker_count": loads["tanker_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assays_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_lot_weight_grams": done["lot_weight_grams"],
        "bagged_output_grams_by_converter_name": q.group(
            "lithium_hydroxide_conversion_run",
            "converter_name",
            "output_grams",
            ("bagged",),
        ),
        "declarations_by_permit_kind": q.count("lithium_export_permit_declaration", "permit_kind"),
    }


def rare_earth_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Rare earth logistics consignments by oxide kind, assays and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("rare_earth_consignment", ("drum_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("rare_earth_purity_assay")
    done = q.totals("rare_earth_oxide_lot", ("lot_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("rare_earth_consignment"),
        "consignments_by_oxide_kind": q.count("rare_earth_consignment", "oxide_kind"),
        "drum_count": loads["drum_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assays_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_lot_weight_grams": done["lot_weight_grams"],
        "drummed_oxide_grams_by_plant_name": q.group(
            "rare_earth_separation_run",
            "plant_name",
            "oxide_grams",
            ("drummed",),
        ),
        "declarations_by_quota_kind": q.count("rare_earth_export_quota_declaration", "quota_kind"),
    }


def graphite_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Graphite logistics consignments by graphite kind, assays and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("graphite_consignment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("graphite_carbon_assay")
    done = q.totals("graphite_flake_lot", ("lot_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("graphite_consignment"),
        "consignments_by_graphite_kind": q.count("graphite_consignment", "graphite_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assays_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_lot_weight_grams": done["lot_weight_grams"],
        "classified_spherical_grams_by_plant_name": q.group(
            "graphite_spheronisation_run",
            "plant_name",
            "spherical_grams",
            ("classified",),
        ),
        "declarations_by_control_kind": q.count(
            "graphite_export_control_declaration", "control_kind"
        ),
    }


def phosphate_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Phosphate logistics consignments by phosphate kind, assays and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("phosphate_consignment", ("parcel_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("phosphate_p2o5_assay")
    done = q.totals("phosphate_rock_lot", ("lot_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("phosphate_consignment"),
        "consignments_by_phosphate_kind": q.count("phosphate_consignment", "phosphate_kind"),
        "parcel_count": loads["parcel_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assays_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_lot_weight_grams": done["lot_weight_grams"],
        "dried_concentrate_grams_by_plant_name": q.group(
            "phosphate_beneficiation_run",
            "plant_name",
            "concentrate_grams",
            ("dried",),
        ),
        "declarations_by_cadmium_class": q.count("phosphate_cadmium_declaration", "cadmium_class"),
    }


def potash_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Potash logistics consignments by potash kind, assays and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("potash_consignment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("potash_k2o_assay")
    done = q.totals("potash_granular_lot", ("lot_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("potash_consignment"),
        "consignments_by_potash_kind": q.count("potash_consignment", "potash_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assays_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_lot_weight_grams": done["lot_weight_grams"],
        "dried_concentrate_grams_by_plant_name": q.group(
            "potash_flotation_run",
            "plant_name",
            "concentrate_grams",
            ("dried",),
        ),
        "declarations_by_origin_kind": q.count("potash_origin_declaration", "origin_kind"),
    }


def ammonia_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Ammonia logistics consignments by ammonia kind, assays and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("ammonia_consignment", ("tank_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("ammonia_purity_assay")
    done = q.totals("ammonia_refrigerated_lot", ("lot_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("ammonia_consignment"),
        "consignments_by_ammonia_kind": q.count("ammonia_consignment", "ammonia_kind"),
        "tank_count": loads["tank_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assays_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_lot_weight_grams": done["lot_weight_grams"],
        "stored_ammonia_grams_by_plant_name": q.group(
            "ammonia_synthesis_run",
            "plant_name",
            "ammonia_grams",
            ("stored",),
        ),
        "declarations_by_hazard_class": q.count("ammonia_hazard_declaration", "hazard_class"),
    }
