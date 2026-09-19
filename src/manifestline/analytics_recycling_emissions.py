"""Analytics SpecialistC: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import health_spec
from manifestline.engine import Engine


def natural_rubber_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Natural rubber consignments by grade, dirt tests and smokehouse runs."""
    return health_spec(
        _Scope(engine, actor),
        ("natural_rubber_consignment", "rubber_grade", "bale_count", "consignments"),
        (
            "natural_rubber_dirt_content_test",
            "dirt_content_tests_by_state",
            "dirt_content_tests_pass_bp",
        ),
        ("natural_rubber_bale_lot", "lot_weight_grams", ("shipped",), "shipped_lot_weight_grams"),
        (
            "natural_rubber_smokehouse_run",
            "smokehouse_name",
            "smoking_cents",
            ("graded",),
            "graded_smoking_cents_by_smokehouse",
        ),
        ("natural_rubber_price_fixation", "exchange", "price_fixations_by_exchange"),
    )


def nickel_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Nickel consignments by product form, assays and drum packs."""
    return health_spec(
        _Scope(engine, actor),
        ("nickel_consignment", "product_form", "drum_count", "consignments"),
        ("nickel_assay_certificate", "assay_certificates_by_state", "assay_certificates_pass_bp"),
        (
            "nickel_cathode_bundle",
            "bundle_weight_grams",
            ("shipped",),
            "shipped_bundle_weight_grams",
        ),
        (
            "nickel_ferronickel_lot",
            "furnace_name",
            "lot_weight_grams",
            ("shipped",),
            "shipped_lot_grams_by_furnace",
        ),
        ("nickel_drum_pack", "drum_kind", "drum_packs_by_drum_kind"),
    )


def ship_recycling_operations_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Ship recycling projects by vessel kind, inventories and steel lots."""
    return health_spec(
        _Scope(engine, actor),
        ("ship_recycling_project", "vessel_kind", "lightweight_grams", "projects"),
        ("ship_recycling_inventory", "hazard_inventories_by_state", "hazard_inventories_pass_bp"),
        ("ship_recycling_steel_lot", "lot_weight_grams", ("shipped",), "shipped_lot_weight_grams"),
        (
            "ship_recycling_waste_disposal",
            "waste_kind",
            "waste_grams",
            ("treated", "certified"),
            "treated_waste_grams_by_kind",
        ),
        ("ship_recycling_equipment_resale", "equipment_kind", "equipment_resales_by_kind"),
    )


def shipping_emissions_trading_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Emissions accounts by scheme, monitoring reports and allowance purchases."""
    return health_spec(
        _Scope(engine, actor),
        ("emissions_voyage_account", "scheme", "voyage_count", "accounts"),
        (
            "emissions_monitoring_report",
            "monitoring_reports_by_state",
            "monitoring_reports_pass_bp",
        ),
        ("emissions_monitoring_report", "co2_grams", ("passed",), "passed_co2_grams"),
        (
            "emissions_surcharge_invoice",
            "customer_name",
            "invoice_cents",
            ("issued", "paid"),
            "surcharge_invoice_cents_by_customer",
        ),
        ("emissions_biofuel_claim", "fuel_kind", "biofuel_claims_by_fuel_kind"),
    )
