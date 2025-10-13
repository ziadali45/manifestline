"""Analytics Fibres: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import assayed_health
from manifestline.engine import Engine


def tea_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Tea export logistics consignments by leaf kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("tea_consignment", ("chest_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("tea_tasting_assay")
    done = q.totals("tea_garden_lot", ("leaf_grams",), ("accepted",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("tea_consignment"),
        "consignments_by_leaf_kind": q.count("tea_consignment", "leaf_kind"),
        "chest_count": loads["chest_count"],
        "freight_cents": loads["freight_cents"],
        "tea_tasting_assay_by_state": checks,
        "tea_tasting_assay_pass_bp": ratio_bp(passed, passed + failed),
        "accepted_leaf_grams": done["leaf_grams"],
        "accepted_leaf_grams_by_garden_name": q.group(
            "tea_garden_lot",
            "garden_name",
            "leaf_grams",
            ("accepted",),
        ),
        "tea_export_certificate_by_certificate_kind": q.count(
            "tea_export_certificate", "certificate_kind"
        ),
    }


def sesame_seed_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Sesame seed logistics consignments by seed kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("sesame_consignment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("sesame_purity_assay")
    done = q.totals("sesame_harvest_lot", ("seed_grams",), ("accepted",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("sesame_consignment"),
        "consignments_by_seed_kind": q.count("sesame_consignment", "seed_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "sesame_purity_assay_by_state": checks,
        "sesame_purity_assay_pass_bp": ratio_bp(passed, passed + failed),
        "accepted_seed_grams": done["seed_grams"],
        "accepted_seed_grams_by_farm_name": q.group(
            "sesame_harvest_lot",
            "farm_name",
            "seed_grams",
            ("accepted",),
        ),
        "sesame_export_declaration_by_filing_kind": q.count(
            "sesame_export_declaration", "filing_kind"
        ),
    }


def flax_fibre_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Flax fibre logistics consignments by retting kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("flax_consignment", ("bale_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("flax_fineness_assay")
    done = q.totals("flax_straw_lot", ("straw_grams",), ("scotched",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("flax_consignment"),
        "consignments_by_retting_kind": q.count("flax_consignment", "retting_kind"),
        "bale_count": loads["bale_count"],
        "freight_cents": loads["freight_cents"],
        "flax_fineness_assay_by_state": checks,
        "flax_fineness_assay_pass_bp": ratio_bp(passed, passed + failed),
        "scotched_straw_grams": done["straw_grams"],
        "scotched_straw_grams_by_grower_name": q.group(
            "flax_straw_lot",
            "grower_name",
            "straw_grams",
            ("scotched",),
        ),
        "flax_origin_declaration_by_provenance_kind": q.count(
            "flax_origin_declaration", "provenance_kind"
        ),
    }


def hemp_fibre_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Hemp fibre logistics consignments by cultivar kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("hemp_consignment", ("bale_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("hemp_thc_assay")
    done = q.totals("hemp_stalk_lot", ("stalk_grams",), ("decorticated",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("hemp_consignment"),
        "consignments_by_cultivar_kind": q.count("hemp_consignment", "cultivar_kind"),
        "bale_count": loads["bale_count"],
        "freight_cents": loads["freight_cents"],
        "hemp_thc_assay_by_state": checks,
        "hemp_thc_assay_pass_bp": ratio_bp(passed, passed + failed),
        "decorticated_stalk_grams": done["stalk_grams"],
        "decorticated_stalk_grams_by_grower_name": q.group(
            "hemp_stalk_lot",
            "grower_name",
            "stalk_grams",
            ("decorticated",),
        ),
        "hemp_licence_declaration_by_licence_kind": q.count(
            "hemp_licence_declaration", "licence_kind"
        ),
    }


def sisal_fibre_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Sisal fibre logistics consignments by grade kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("sisal_consignment", ("bale_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("sisal_tensile_assay")
    done = q.totals("sisal_leaf_lot", ("leaf_grams",), ("brushed",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("sisal_consignment"),
        "consignments_by_grade_kind": q.count("sisal_consignment", "grade_kind"),
        "bale_count": loads["bale_count"],
        "freight_cents": loads["freight_cents"],
        "sisal_tensile_assay_by_state": checks,
        "sisal_tensile_assay_pass_bp": ratio_bp(passed, passed + failed),
        "brushed_leaf_grams": done["leaf_grams"],
        "brushed_leaf_grams_by_estate_name": q.group(
            "sisal_leaf_lot",
            "estate_name",
            "leaf_grams",
            ("brushed",),
        ),
        "sisal_export_certificate_by_certificate_kind": q.count(
            "sisal_export_certificate", "certificate_kind"
        ),
    }


def coir_fibre_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Coir fibre logistics consignments by coir kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("coir_consignment", ("bale_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("coir_salt_assay")
    done = q.totals("coir_husk_lot", ("husk_grams",), ("defibred",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("coir_consignment"),
        "consignments_by_coir_kind": q.count("coir_consignment", "coir_kind"),
        "bale_count": loads["bale_count"],
        "freight_cents": loads["freight_cents"],
        "coir_salt_assay_by_state": checks,
        "coir_salt_assay_pass_bp": ratio_bp(passed, passed + failed),
        "defibred_husk_grams": done["husk_grams"],
        "defibred_husk_grams_by_grove_name": q.group(
            "coir_husk_lot",
            "grove_name",
            "husk_grams",
            ("defibred",),
        ),
        "coir_export_declaration_by_filing_kind": q.count("coir_export_declaration", "filing_kind"),
    }


def ramie_fibre_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Ramie fibre logistics consignments by cultivar kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("ramie_consignment", ("bale_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("ramie_gum_assay")
    done = q.totals("ramie_ribbon_lot", ("ribbon_grams",), ("degummed",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("ramie_consignment"),
        "consignments_by_cultivar_kind": q.count("ramie_consignment", "cultivar_kind"),
        "bale_count": loads["bale_count"],
        "freight_cents": loads["freight_cents"],
        "ramie_gum_assay_by_state": checks,
        "ramie_gum_assay_pass_bp": ratio_bp(passed, passed + failed),
        "degummed_ribbon_grams": done["ribbon_grams"],
        "degummed_ribbon_grams_by_grower_name": q.group(
            "ramie_ribbon_lot",
            "grower_name",
            "ribbon_grams",
            ("degummed",),
        ),
        "ramie_origin_certificate_by_certificate_kind": q.count(
            "ramie_origin_certificate", "certificate_kind"
        ),
    }
