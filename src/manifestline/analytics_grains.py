"""Analytics Grains: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def quinoa_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Quinoa export logistics consignments by seed kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("quinoa_consignment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("quinoa_moisture_assay")
    done = q.totals("quinoa_harvest_lot", ("harvest_grams",), ("polished",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("quinoa_consignment"),
        "consignments_by_seed_kind": q.count("quinoa_consignment", "seed_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "quinoa_moisture_assay_by_state": checks,
        "quinoa_moisture_assay_pass_bp": ratio_bp(passed, passed + failed),
        "polished_harvest_grams": done["harvest_grams"],
        "polished_harvest_grams_by_supplier_name": q.group(
            "quinoa_harvest_lot",
            "supplier_name",
            "harvest_grams",
            ("polished",),
        ),
        "quinoa_export_declaration_by_declaration_kind": q.count(
            "quinoa_export_declaration", "declaration_kind"
        ),
    }


def lentil_trade_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Lentil trade logistics consignments by lentil kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("lentil_consignment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("lentil_moisture_assay")
    done = q.totals("lentil_harvest_lot", ("harvest_grams",), ("polished",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("lentil_consignment"),
        "consignments_by_lentil_kind": q.count("lentil_consignment", "lentil_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "lentil_moisture_assay_by_state": checks,
        "lentil_moisture_assay_pass_bp": ratio_bp(passed, passed + failed),
        "polished_harvest_grams": done["harvest_grams"],
        "polished_harvest_grams_by_supplier_name": q.group(
            "lentil_harvest_lot",
            "supplier_name",
            "harvest_grams",
            ("polished",),
        ),
        "lentil_trade_declaration_by_declaration_kind": q.count(
            "lentil_trade_declaration", "declaration_kind"
        ),
    }


def chickpea_trade_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Chickpea trade logistics consignments by chickpea kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("chickpea_consignment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("chickpea_moisture_assay")
    done = q.totals("chickpea_harvest_lot", ("harvest_grams",), ("polished",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("chickpea_consignment"),
        "consignments_by_chickpea_kind": q.count("chickpea_consignment", "chickpea_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "chickpea_moisture_assay_by_state": checks,
        "chickpea_moisture_assay_pass_bp": ratio_bp(passed, passed + failed),
        "polished_harvest_grams": done["harvest_grams"],
        "polished_harvest_grams_by_supplier_name": q.group(
            "chickpea_harvest_lot",
            "supplier_name",
            "harvest_grams",
            ("polished",),
        ),
        "chickpea_trade_declaration_by_declaration_kind": q.count(
            "chickpea_trade_declaration", "declaration_kind"
        ),
    }


def soybean_trade_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Soybean trade logistics consignments by soybean kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("soybean_consignment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("soybean_protein_assay")
    done = q.totals("soybean_harvest_lot", ("harvest_grams",), ("graded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("soybean_consignment"),
        "consignments_by_soybean_kind": q.count("soybean_consignment", "soybean_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "soybean_protein_assay_by_state": checks,
        "soybean_protein_assay_pass_bp": ratio_bp(passed, passed + failed),
        "graded_harvest_grams": done["harvest_grams"],
        "graded_harvest_grams_by_supplier_name": q.group(
            "soybean_harvest_lot",
            "supplier_name",
            "harvest_grams",
            ("graded",),
        ),
        "soybean_trade_declaration_by_declaration_kind": q.count(
            "soybean_trade_declaration", "declaration_kind"
        ),
    }


def maize_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Maize export logistics shipments by maize kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("maize_export_shipment", ("wagon_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("maize_quality_assay")
    done = q.totals("maize_elevator_lot", ("elevator_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "shipments_by_state": q.count("maize_export_shipment"),
        "shipments_by_maize_kind": q.count("maize_export_shipment", "maize_kind"),
        "wagon_count": loads["wagon_count"],
        "freight_cents": loads["freight_cents"],
        "maize_quality_assay_by_state": checks,
        "maize_quality_assay_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_elevator_grams": done["elevator_grams"],
        "loaded_elevator_grams_by_elevator_name": q.group(
            "maize_elevator_lot",
            "elevator_name",
            "elevator_grams",
            ("loaded",),
        ),
        "maize_export_declaration_by_declaration_kind": q.count(
            "maize_export_declaration", "declaration_kind"
        ),
    }


def sorghum_trade_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Sorghum trade logistics consignments by sorghum kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("sorghum_consignment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("sorghum_tannin_assay")
    done = q.totals("sorghum_harvest_lot", ("harvest_grams",), ("polished",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("sorghum_consignment"),
        "consignments_by_sorghum_kind": q.count("sorghum_consignment", "sorghum_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "sorghum_tannin_assay_by_state": checks,
        "sorghum_tannin_assay_pass_bp": ratio_bp(passed, passed + failed),
        "polished_harvest_grams": done["harvest_grams"],
        "polished_harvest_grams_by_supplier_name": q.group(
            "sorghum_harvest_lot",
            "supplier_name",
            "harvest_grams",
            ("polished",),
        ),
        "sorghum_trade_declaration_by_declaration_kind": q.count(
            "sorghum_trade_declaration", "declaration_kind"
        ),
    }


def millet_trade_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Millet trade logistics consignments by millet kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("millet_consignment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("millet_moisture_assay")
    done = q.totals("millet_harvest_lot", ("harvest_grams",), ("polished",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("millet_consignment"),
        "consignments_by_millet_kind": q.count("millet_consignment", "millet_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "millet_moisture_assay_by_state": checks,
        "millet_moisture_assay_pass_bp": ratio_bp(passed, passed + failed),
        "polished_harvest_grams": done["harvest_grams"],
        "polished_harvest_grams_by_supplier_name": q.group(
            "millet_harvest_lot",
            "supplier_name",
            "harvest_grams",
            ("polished",),
        ),
        "millet_trade_declaration_by_declaration_kind": q.count(
            "millet_trade_declaration", "declaration_kind"
        ),
    }
