"""Fruit analytics: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import assayed_health
from manifestline.engine import Engine


def banana_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Banana Export Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "banana_consignment",
        "cultivar_kind",
        "carton_count",
        "banana_ripeness_assay",
        ("banana_plantation_lot", "bunch_grams", "accepted", "plantation_name"),
        ("banana_export_certificate", "certificate_kind"),
        "consignments",
    )


def citrus_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Citrus Export Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "citrus_consignment",
        "variety_kind",
        "carton_count",
        "citrus_brix_assay",
        ("citrus_grove_lot", "fruit_grams", "accepted", "grove_name"),
        ("citrus_export_certificate", "certificate_kind"),
        "consignments",
    )


def avocado_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Avocado Export Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "avocado_consignment",
        "variety_kind",
        "tray_count",
        "avocado_dry_matter_assay",
        ("avocado_orchard_lot", "fruit_grams", "accepted", "orchard_name"),
        ("avocado_export_certificate", "certificate_kind"),
        "consignments",
    )


def mango_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Mango Export Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "mango_consignment",
        "variety_kind",
        "carton_count",
        "mango_brix_assay",
        ("mango_orchard_lot", "fruit_grams", "accepted", "orchard_name"),
        ("mango_export_certificate", "certificate_kind"),
        "consignments",
    )


def pineapple_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Pineapple Export Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "pineapple_consignment",
        "variety_kind",
        "carton_count",
        "pineapple_brix_assay",
        ("pineapple_field_lot", "fruit_grams", "accepted", "field_name"),
        ("pineapple_export_certificate", "certificate_kind"),
        "consignments",
    )


def grape_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Grape Export Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "grape_consignment",
        "variety_kind",
        "carton_count",
        "grape_brix_assay",
        ("grape_vineyard_lot", "bunch_grams", "accepted", "vineyard_name"),
        ("grape_export_certificate", "certificate_kind"),
        "consignments",
    )


def berry_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Berry Export Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "berry_consignment",
        "berry_kind",
        "punnet_count",
        "berry_firmness_assay",
        ("berry_field_lot", "berry_grams", "accepted", "field_name"),
        ("berry_export_certificate", "certificate_kind"),
        "consignments",
    )
