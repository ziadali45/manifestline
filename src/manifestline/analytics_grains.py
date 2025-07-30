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
