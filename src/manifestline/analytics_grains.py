"""Analytics Grains: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import assayed_health
from manifestline.engine import Engine


def quinoa_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Quinoa export logistics consignments by seed kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "quinoa_consignment",
        "seed_kind",
        "bag_count",
        "quinoa_moisture_assay",
        ("quinoa_harvest_lot", "harvest_grams", "polished", "supplier_name"),
        ("quinoa_export_declaration", "declaration_kind"),
    )


def lentil_trade_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Lentil trade logistics consignments by lentil kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "lentil_consignment",
        "lentil_kind",
        "bag_count",
        "lentil_moisture_assay",
        ("lentil_harvest_lot", "harvest_grams", "polished", "supplier_name"),
        ("lentil_trade_declaration", "declaration_kind"),
    )


def chickpea_trade_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Chickpea trade logistics consignments by chickpea kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "chickpea_consignment",
        "chickpea_kind",
        "bag_count",
        "chickpea_moisture_assay",
        ("chickpea_harvest_lot", "harvest_grams", "polished", "supplier_name"),
        ("chickpea_trade_declaration", "declaration_kind"),
    )


def soybean_trade_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Soybean trade logistics consignments by soybean kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "soybean_consignment",
        "soybean_kind",
        "bag_count",
        "soybean_protein_assay",
        ("soybean_harvest_lot", "harvest_grams", "graded", "supplier_name"),
        ("soybean_trade_declaration", "declaration_kind"),
    )


def maize_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Maize export logistics shipments by maize kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "maize_export_shipment",
        "maize_kind",
        "wagon_count",
        "maize_quality_assay",
        ("maize_elevator_lot", "elevator_grams", "loaded", "elevator_name"),
        ("maize_export_declaration", "declaration_kind"),
    )


def sorghum_trade_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Sorghum trade logistics consignments by sorghum kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "sorghum_consignment",
        "sorghum_kind",
        "bag_count",
        "sorghum_tannin_assay",
        ("sorghum_harvest_lot", "harvest_grams", "polished", "supplier_name"),
        ("sorghum_trade_declaration", "declaration_kind"),
    )


def millet_trade_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Millet trade logistics consignments by millet kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "millet_consignment",
        "millet_kind",
        "bag_count",
        "millet_moisture_assay",
        ("millet_harvest_lot", "harvest_grams", "polished", "supplier_name"),
        ("millet_trade_declaration", "declaration_kind"),
    )
