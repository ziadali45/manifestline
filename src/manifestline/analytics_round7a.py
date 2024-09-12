"""Health analytics for round-7 freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def agricultural_machinery_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Farm machinery consignments by machine kind, inspections and deliveries."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "farm_machinery_consignment", ("unit_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("farm_machinery_plant_health_inspection")
    done = q.totals("farm_machinery_wheel_set", ("set_weight_grams",), ("delivered",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("farm_machinery_consignment"),
        "consignments_by_machine_kind": q.count("farm_machinery_consignment", "machine_kind"),
        "unit_count": loads["unit_count"],
        "freight_cents": loads["freight_cents"],
        "plant_health_inspections_by_state": checks,
        "plant_health_inspections_pass_bp": ratio_bp(passed, passed + failed),
        "delivered_set_weight_grams": done["set_weight_grams"],
        "delivery_cents_by_dealer": q.group(
            "farm_machinery_dealer_delivery",
            "dealer_name",
            "delivery_cents",
            ("delivered", "accepted"),
        ),
        "spare_parts_kits_by_kind": q.count("farm_machinery_spare_parts_kit", "kit_kind"),
    }


def clinical_trial_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Clinical trial shipments by material kind, excursions and site deliveries."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "clinical_trial_shipment", ("shipper_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("clinical_trial_temperature_excursion")
    done = q.totals("clinical_trial_kit_pack", ("pack_weight_grams",), ("despatched",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "shipments_by_state": q.count("clinical_trial_shipment"),
        "shipments_by_material_kind": q.count("clinical_trial_shipment", "material_kind"),
        "shipper_count": loads["shipper_count"],
        "freight_cents": loads["freight_cents"],
        "temperature_excursions_by_state": checks,
        "temperature_excursions_pass_bp": ratio_bp(passed, passed + failed),
        "despatched_pack_weight_grams": done["pack_weight_grams"],
        "delivery_cents_by_site": q.group(
            "clinical_trial_site_delivery",
            "site_name",
            "delivery_cents",
            ("delivered", "acknowledged"),
        ),
        "shipments_by_temperature_band": q.count("clinical_trial_shipment", "temperature_band"),
    }


def edible_oil_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Edible oil shipments by oil kind, quality certificates and shore tanks."""
    q = _Scope(engine, actor)
    loads = q.totals("edible_oil_shipment", ("parcel_grams", "freight_cents"), (), ("cancelled",))
    checks = q.count("edible_oil_quality_certificate")
    done = q.totals("edible_oil_flexitank_loading", ("loaded_grams",), ("sealed",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "shipments_by_state": q.count("edible_oil_shipment"),
        "shipments_by_oil_kind": q.count("edible_oil_shipment", "oil_kind"),
        "parcel_grams": loads["parcel_grams"],
        "freight_cents": loads["freight_cents"],
        "quality_certificates_by_state": checks,
        "quality_certificates_pass_bp": ratio_bp(passed, passed + failed),
        "sealed_loaded_grams": done["loaded_grams"],
        "stored_grams_by_terminal": q.group(
            "edible_oil_shore_tank_allocation",
            "terminal_name",
            "allocated_grams",
            ("stored", "released"),
        ),
        "heating_orders_by_medium": q.count("edible_oil_heating_order", "heating_medium"),
    }


def flexitank_liquid_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Flexitank shipments by liquid kind, suitability checks and discharge."""
    q = _Scope(engine, actor)
    loads = q.totals("flexitank_shipment", ("tank_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("flexitank_container_suitability_check")
    done = q.totals("flexitank_loading_record", ("loaded_grams",), ("sealed",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "shipments_by_state": q.count("flexitank_shipment"),
        "shipments_by_liquid_kind": q.count("flexitank_shipment", "liquid_kind"),
        "tank_count": loads["tank_count"],
        "freight_cents": loads["freight_cents"],
        "suitability_checks_by_state": checks,
        "suitability_checks_pass_bp": ratio_bp(passed, passed + failed),
        "sealed_loaded_grams": done["loaded_grams"],
        "certified_disposal_cents_by_kind": q.group(
            "flexitank_disposal_certificate",
            "disposal_kind",
            "disposal_cents",
            ("certified",),
        ),
        "disposal_certificates_by_kind": q.count("flexitank_disposal_certificate", "disposal_kind"),
    }
