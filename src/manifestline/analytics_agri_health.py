"""Analytics SpecialistA: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import health_spec
from manifestline.engine import Engine


def agricultural_machinery_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Farm machinery consignments by machine kind, inspections and deliveries."""
    return health_spec(
        _Scope(engine, actor),
        ("farm_machinery_consignment", "machine_kind", "unit_count", "consignments"),
        (
            "farm_machinery_plant_health_inspection",
            "plant_health_inspections_by_state",
            "plant_health_inspections_pass_bp",
        ),
        (
            "farm_machinery_wheel_set",
            "set_weight_grams",
            ("delivered",),
            "delivered_set_weight_grams",
        ),
        (
            "farm_machinery_dealer_delivery",
            "dealer_name",
            "delivery_cents",
            ("delivered", "accepted"),
            "delivery_cents_by_dealer",
        ),
        ("farm_machinery_spare_parts_kit", "kit_kind", "spare_parts_kits_by_kind"),
    )


def clinical_trial_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Clinical trial shipments by material kind, excursions and site deliveries."""
    return health_spec(
        _Scope(engine, actor),
        ("clinical_trial_shipment", "material_kind", "shipper_count", "shipments"),
        (
            "clinical_trial_temperature_excursion",
            "temperature_excursions_by_state",
            "temperature_excursions_pass_bp",
        ),
        (
            "clinical_trial_kit_pack",
            "pack_weight_grams",
            ("despatched",),
            "despatched_pack_weight_grams",
        ),
        (
            "clinical_trial_site_delivery",
            "site_name",
            "delivery_cents",
            ("delivered", "acknowledged"),
            "delivery_cents_by_site",
        ),
        ("clinical_trial_shipment", "temperature_band", "shipments_by_temperature_band"),
    )


def edible_oil_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Edible oil shipments by oil kind, quality certificates and shore tanks."""
    return health_spec(
        _Scope(engine, actor),
        ("edible_oil_shipment", "oil_kind", "parcel_grams", "shipments"),
        (
            "edible_oil_quality_certificate",
            "quality_certificates_by_state",
            "quality_certificates_pass_bp",
        ),
        ("edible_oil_flexitank_loading", "loaded_grams", ("sealed",), "sealed_loaded_grams"),
        (
            "edible_oil_shore_tank_allocation",
            "terminal_name",
            "allocated_grams",
            ("stored", "released"),
            "stored_grams_by_terminal",
        ),
        ("edible_oil_heating_order", "heating_medium", "heating_orders_by_medium"),
    )


def flexitank_liquid_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Flexitank shipments by liquid kind, suitability checks and discharge."""
    return health_spec(
        _Scope(engine, actor),
        ("flexitank_shipment", "liquid_kind", "tank_count", "shipments"),
        (
            "flexitank_container_suitability_check",
            "suitability_checks_by_state",
            "suitability_checks_pass_bp",
        ),
        ("flexitank_loading_record", "loaded_grams", ("sealed",), "sealed_loaded_grams"),
        (
            "flexitank_disposal_certificate",
            "disposal_kind",
            "disposal_cents",
            ("certified",),
            "certified_disposal_cents_by_kind",
        ),
        ("flexitank_disposal_certificate", "disposal_kind", "disposal_certificates_by_kind"),
    )
