"""Health analytics for round-7 freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def natural_rubber_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Natural rubber consignments by grade, dirt tests and smokehouse runs."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "natural_rubber_consignment", ("bale_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("natural_rubber_dirt_content_test")
    done = q.totals("natural_rubber_bale_lot", ("lot_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("natural_rubber_consignment"),
        "consignments_by_rubber_grade": q.count("natural_rubber_consignment", "rubber_grade"),
        "bale_count": loads["bale_count"],
        "freight_cents": loads["freight_cents"],
        "dirt_content_tests_by_state": checks,
        "dirt_content_tests_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_lot_weight_grams": done["lot_weight_grams"],
        "graded_smoking_cents_by_smokehouse": q.group(
            "natural_rubber_smokehouse_run",
            "smokehouse_name",
            "smoking_cents",
            ("graded",),
        ),
        "price_fixations_by_exchange": q.count("natural_rubber_price_fixation", "exchange"),
    }


def nickel_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Nickel consignments by product form, assays and drum packs."""
    q = _Scope(engine, actor)
    loads = q.totals("nickel_consignment", ("drum_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("nickel_assay_certificate")
    done = q.totals("nickel_cathode_bundle", ("bundle_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("nickel_consignment"),
        "consignments_by_product_form": q.count("nickel_consignment", "product_form"),
        "drum_count": loads["drum_count"],
        "freight_cents": loads["freight_cents"],
        "assay_certificates_by_state": checks,
        "assay_certificates_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_bundle_weight_grams": done["bundle_weight_grams"],
        "shipped_lot_grams_by_furnace": q.group(
            "nickel_ferronickel_lot",
            "furnace_name",
            "lot_weight_grams",
            ("shipped",),
        ),
        "drum_packs_by_drum_kind": q.count("nickel_drum_pack", "drum_kind"),
    }


def ship_recycling_operations_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Ship recycling projects by vessel kind, inventories and steel lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "ship_recycling_project", ("lightweight_grams", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("ship_recycling_inventory")
    done = q.totals("ship_recycling_steel_lot", ("lot_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "projects_by_state": q.count("ship_recycling_project"),
        "projects_by_vessel_kind": q.count("ship_recycling_project", "vessel_kind"),
        "lightweight_grams": loads["lightweight_grams"],
        "freight_cents": loads["freight_cents"],
        "hazard_inventories_by_state": checks,
        "hazard_inventories_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_lot_weight_grams": done["lot_weight_grams"],
        "treated_waste_grams_by_kind": q.group(
            "ship_recycling_waste_disposal",
            "waste_kind",
            "waste_grams",
            ("treated", "certified"),
        ),
        "equipment_resales_by_kind": q.count("ship_recycling_equipment_resale", "equipment_kind"),
    }


def shipping_emissions_trading_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Emissions accounts by scheme, monitoring reports and allowance purchases."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "emissions_voyage_account", ("voyage_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("emissions_monitoring_report")
    done = q.totals("emissions_monitoring_report", ("co2_grams",), ("passed",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "accounts_by_state": q.count("emissions_voyage_account"),
        "accounts_by_scheme": q.count("emissions_voyage_account", "scheme"),
        "voyage_count": loads["voyage_count"],
        "freight_cents": loads["freight_cents"],
        "monitoring_reports_by_state": checks,
        "monitoring_reports_pass_bp": ratio_bp(passed, passed + failed),
        "passed_co2_grams": done["co2_grams"],
        "surcharge_invoice_cents_by_customer": q.group(
            "emissions_surcharge_invoice",
            "customer_name",
            "invoice_cents",
            ("issued", "paid"),
        ),
        "biofuel_claims_by_fuel_kind": q.count("emissions_biofuel_claim", "fuel_kind"),
    }
