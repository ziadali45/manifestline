"""Analytics SpecialistD: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import assayed_health
from manifestline.engine import Engine


def cashew_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Cashew logistics consignments by kernel grade, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "cashew_consignment",
        "kernel_grade",
        "carton_count",
        "cashew_kernel_grading",
        ("cashew_raw_nut_lot", "raw_weight_grams", "peeled", "supplier_name"),
        ("cashew_phytosanitary_certificate", "certificate_kind"),
    )


def pistachio_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Pistachio logistics consignments by variety kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "pistachio_consignment",
        "variety_kind",
        "pack_count",
        "pistachio_aflatoxin_assay",
        ("pistachio_harvest_lot", "harvest_grams", "sorted", "orchard_name"),
        ("pistachio_export_declaration", "declaration_kind"),
    )


def olive_oil_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Olive oil logistics consignments by oil grade, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "olive_oil_consignment",
        "oil_grade",
        "bottle_count",
        "olive_oil_acidity_assay",
        ("olive_pressing_batch", "oil_grams", "settled", "mill_name"),
        ("olive_oil_origin_certificate", "certification_kind"),
    )


def honey_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Honey export logistics consignments by honey kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "honey_consignment",
        "honey_kind",
        "drum_count",
        "honey_moisture_assay",
        ("honey_harvest_lot", "harvest_grams", "settled", "apiary_name"),
        ("honey_authenticity_certificate", "test_kind"),
    )


def cork_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Cork logistics consignments by cork kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "cork_consignment",
        "cork_kind",
        "bale_count",
        "cork_tca_screening_certificate",
        ("cork_bark_harvest_lot", "bark_grams", "graded", "forest_name"),
        ("cork_forest_certification_declaration", "scheme_kind"),
    )


def jute_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Jute logistics consignments by fibre kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "jute_consignment",
        "fibre_kind",
        "bale_count",
        "jute_moisture_assay",
        ("jute_fibre_lot", "fibre_grams", "spun", "supplier_name"),
        ("jute_export_declaration", "declaration_kind"),
    )
