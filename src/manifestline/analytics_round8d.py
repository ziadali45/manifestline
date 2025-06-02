"""Health analytics for round-8d freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def cashew_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Cashew logistics consignments by kernel grade, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("cashew_consignment", ("carton_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("cashew_kernel_grading")
    done = q.totals("cashew_raw_nut_lot", ("raw_weight_grams",), ("peeled",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("cashew_consignment"),
        "consignments_by_kernel_grade": q.count("cashew_consignment", "kernel_grade"),
        "carton_count": loads["carton_count"],
        "freight_cents": loads["freight_cents"],
        "cashew_kernel_grading_by_state": checks,
        "cashew_kernel_grading_pass_bp": ratio_bp(passed, passed + failed),
        "peeled_raw_weight_grams": done["raw_weight_grams"],
        "peeled_raw_weight_grams_by_supplier_name": q.group(
            "cashew_raw_nut_lot",
            "supplier_name",
            "raw_weight_grams",
            ("peeled",),
        ),
        "cashew_phytosanitary_certificate_by_certificate_kind": q.count(
            "cashew_phytosanitary_certificate", "certificate_kind"
        ),
    }


def pistachio_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Pistachio logistics consignments by variety kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("pistachio_consignment", ("pack_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("pistachio_aflatoxin_assay")
    done = q.totals("pistachio_harvest_lot", ("harvest_grams",), ("sorted",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("pistachio_consignment"),
        "consignments_by_variety_kind": q.count("pistachio_consignment", "variety_kind"),
        "pack_count": loads["pack_count"],
        "freight_cents": loads["freight_cents"],
        "pistachio_aflatoxin_assay_by_state": checks,
        "pistachio_aflatoxin_assay_pass_bp": ratio_bp(passed, passed + failed),
        "sorted_harvest_grams": done["harvest_grams"],
        "sorted_harvest_grams_by_orchard_name": q.group(
            "pistachio_harvest_lot",
            "orchard_name",
            "harvest_grams",
            ("sorted",),
        ),
        "pistachio_export_declaration_by_declaration_kind": q.count(
            "pistachio_export_declaration", "declaration_kind"
        ),
    }


def olive_oil_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Olive oil logistics consignments by oil grade, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("olive_oil_consignment", ("bottle_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("olive_oil_acidity_assay")
    done = q.totals("olive_pressing_batch", ("oil_grams",), ("settled",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("olive_oil_consignment"),
        "consignments_by_oil_grade": q.count("olive_oil_consignment", "oil_grade"),
        "bottle_count": loads["bottle_count"],
        "freight_cents": loads["freight_cents"],
        "olive_oil_acidity_assay_by_state": checks,
        "olive_oil_acidity_assay_pass_bp": ratio_bp(passed, passed + failed),
        "settled_oil_grams": done["oil_grams"],
        "settled_oil_grams_by_mill_name": q.group(
            "olive_pressing_batch",
            "mill_name",
            "oil_grams",
            ("settled",),
        ),
        "olive_oil_origin_certificate_by_certification_kind": q.count(
            "olive_oil_origin_certificate", "certification_kind"
        ),
    }


def honey_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Honey export logistics consignments by honey kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("honey_consignment", ("drum_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("honey_moisture_assay")
    done = q.totals("honey_harvest_lot", ("harvest_grams",), ("settled",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("honey_consignment"),
        "consignments_by_honey_kind": q.count("honey_consignment", "honey_kind"),
        "drum_count": loads["drum_count"],
        "freight_cents": loads["freight_cents"],
        "honey_moisture_assay_by_state": checks,
        "honey_moisture_assay_pass_bp": ratio_bp(passed, passed + failed),
        "settled_harvest_grams": done["harvest_grams"],
        "settled_harvest_grams_by_apiary_name": q.group(
            "honey_harvest_lot",
            "apiary_name",
            "harvest_grams",
            ("settled",),
        ),
        "honey_authenticity_certificate_by_test_kind": q.count(
            "honey_authenticity_certificate", "test_kind"
        ),
    }


def cork_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Cork logistics consignments by cork kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("cork_consignment", ("bale_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("cork_tca_screening_certificate")
    done = q.totals("cork_bark_harvest_lot", ("bark_grams",), ("graded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("cork_consignment"),
        "consignments_by_cork_kind": q.count("cork_consignment", "cork_kind"),
        "bale_count": loads["bale_count"],
        "freight_cents": loads["freight_cents"],
        "cork_tca_screening_certificate_by_state": checks,
        "cork_tca_screening_certificate_pass_bp": ratio_bp(passed, passed + failed),
        "graded_bark_grams": done["bark_grams"],
        "graded_bark_grams_by_forest_name": q.group(
            "cork_bark_harvest_lot",
            "forest_name",
            "bark_grams",
            ("graded",),
        ),
        "cork_forest_certification_declaration_by_scheme_kind": q.count(
            "cork_forest_certification_declaration", "scheme_kind"
        ),
    }


def jute_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Jute logistics consignments by fibre kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("jute_consignment", ("bale_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("jute_moisture_assay")
    done = q.totals("jute_fibre_lot", ("fibre_grams",), ("spun",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("jute_consignment"),
        "consignments_by_fibre_kind": q.count("jute_consignment", "fibre_kind"),
        "bale_count": loads["bale_count"],
        "freight_cents": loads["freight_cents"],
        "jute_moisture_assay_by_state": checks,
        "jute_moisture_assay_pass_bp": ratio_bp(passed, passed + failed),
        "spun_fibre_grams": done["fibre_grams"],
        "spun_fibre_grams_by_supplier_name": q.group(
            "jute_fibre_lot",
            "supplier_name",
            "fibre_grams",
            ("spun",),
        ),
        "jute_export_declaration_by_declaration_kind": q.count(
            "jute_export_declaration", "declaration_kind"
        ),
    }
