"""Analytics Metals: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import assayed_health
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def zinc_concentrate_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Zinc concentrate logistics consignments by concentrate kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "zinc_concentrate_consignment", ("bag_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("zinc_concentrate_assay_certificate")
    done = q.totals("zinc_concentrate_stockpile_lot", ("concentrate_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("zinc_concentrate_consignment"),
        "consignments_by_concentrate_kind": q.count(
            "zinc_concentrate_consignment", "concentrate_kind"
        ),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "zinc_concentrate_assay_certificate_by_state": checks,
        "zinc_concentrate_assay_certificate_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_concentrate_grams": done["concentrate_grams"],
        "loaded_concentrate_grams_by_terminal_name": q.group(
            "zinc_concentrate_stockpile_lot",
            "terminal_name",
            "concentrate_grams",
            ("loaded",),
        ),
        "zinc_concentrate_imsbc_declaration_by_cargo_group": q.count(
            "zinc_concentrate_imsbc_declaration", "cargo_group"
        ),
    }


def lead_concentrate_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Lead concentrate logistics consignments by concentrate kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "lead_concentrate_consignment", ("bag_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("lead_concentrate_assay_certificate")
    done = q.totals("lead_concentrate_stockpile_lot", ("concentrate_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("lead_concentrate_consignment"),
        "consignments_by_concentrate_kind": q.count(
            "lead_concentrate_consignment", "concentrate_kind"
        ),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "lead_concentrate_assay_certificate_by_state": checks,
        "lead_concentrate_assay_certificate_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_concentrate_grams": done["concentrate_grams"],
        "loaded_concentrate_grams_by_terminal_name": q.group(
            "lead_concentrate_stockpile_lot",
            "terminal_name",
            "concentrate_grams",
            ("loaded",),
        ),
        "lead_concentrate_hazard_declaration_by_hazard_class": q.count(
            "lead_concentrate_hazard_declaration", "hazard_class"
        ),
    }


def tin_concentrate_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Tin concentrate logistics consignments by concentrate kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "tin_concentrate_consignment", ("drum_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("tin_concentrate_assay_certificate")
    done = q.totals("tin_concentrate_drum_lot", ("concentrate_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("tin_concentrate_consignment"),
        "consignments_by_concentrate_kind": q.count(
            "tin_concentrate_consignment", "concentrate_kind"
        ),
        "drum_count": loads["drum_count"],
        "freight_cents": loads["freight_cents"],
        "tin_concentrate_assay_certificate_by_state": checks,
        "tin_concentrate_assay_certificate_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_concentrate_grams": done["concentrate_grams"],
        "loaded_concentrate_grams_by_mine_name": q.group(
            "tin_concentrate_drum_lot",
            "mine_name",
            "concentrate_grams",
            ("loaded",),
        ),
        "tin_concentrate_origin_declaration_by_declaration_kind": q.count(
            "tin_concentrate_origin_declaration", "declaration_kind"
        ),
    }


def cobalt_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Cobalt logistics consignments by product kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("cobalt_consignment", ("drum_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("cobalt_assay_certificate")
    done = q.totals("cobalt_feed_lot", ("feed_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("cobalt_consignment"),
        "consignments_by_product_kind": q.count("cobalt_consignment", "product_kind"),
        "drum_count": loads["drum_count"],
        "freight_cents": loads["freight_cents"],
        "cobalt_assay_certificate_by_state": checks,
        "cobalt_assay_certificate_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_feed_grams": done["feed_grams"],
        "loaded_feed_grams_by_plant_name": q.group(
            "cobalt_feed_lot",
            "plant_name",
            "feed_grams",
            ("loaded",),
        ),
        "cobalt_due_diligence_declaration_by_audit_scheme": q.count(
            "cobalt_due_diligence_declaration", "audit_scheme"
        ),
    }


def tungsten_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Tungsten logistics consignments by concentrate kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("tungsten_consignment", ("drum_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("tungsten_assay_certificate")
    done = q.totals("tungsten_concentrate_lot", ("concentrate_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("tungsten_consignment"),
        "consignments_by_concentrate_kind": q.count("tungsten_consignment", "concentrate_kind"),
        "drum_count": loads["drum_count"],
        "freight_cents": loads["freight_cents"],
        "tungsten_assay_certificate_by_state": checks,
        "tungsten_assay_certificate_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_concentrate_grams": done["concentrate_grams"],
        "loaded_concentrate_grams_by_mine_name": q.group(
            "tungsten_concentrate_lot",
            "mine_name",
            "concentrate_grams",
            ("loaded",),
        ),
        "tungsten_conflict_minerals_declaration_by_declaration_kind": q.count(
            "tungsten_conflict_minerals_declaration", "declaration_kind"
        ),
    }


def molybdenum_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Molybdenum logistics consignments by product kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("molybdenum_consignment", ("drum_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("molybdenum_assay_certificate")
    done = q.totals("molybdenite_concentrate_lot", ("concentrate_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("molybdenum_consignment"),
        "consignments_by_product_kind": q.count("molybdenum_consignment", "product_kind"),
        "drum_count": loads["drum_count"],
        "freight_cents": loads["freight_cents"],
        "molybdenum_assay_certificate_by_state": checks,
        "molybdenum_assay_certificate_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_concentrate_grams": done["concentrate_grams"],
        "loaded_concentrate_grams_by_mine_name": q.group(
            "molybdenite_concentrate_lot",
            "mine_name",
            "concentrate_grams",
            ("loaded",),
        ),
        "molybdenum_export_declaration_by_declaration_kind": q.count(
            "molybdenum_export_declaration", "declaration_kind"
        ),
    }


def vanadium_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Vanadium logistics consignments by product kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("vanadium_consignment", ("drum_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("vanadium_assay_certificate")
    done = q.totals("vanadium_slag_lot", ("slag_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("vanadium_consignment"),
        "consignments_by_product_kind": q.count("vanadium_consignment", "product_kind"),
        "drum_count": loads["drum_count"],
        "freight_cents": loads["freight_cents"],
        "vanadium_assay_certificate_by_state": checks,
        "vanadium_assay_certificate_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_slag_grams": done["slag_grams"],
        "loaded_slag_grams_by_steelworks_name": q.group(
            "vanadium_slag_lot",
            "steelworks_name",
            "slag_grams",
            ("loaded",),
        ),
        "vanadium_hazard_declaration_by_hazard_class": q.count(
            "vanadium_hazard_declaration", "hazard_class"
        ),
    }
