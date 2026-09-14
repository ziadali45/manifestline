"""Analytics SpecialistA: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import health_spec
from manifestline.engine import Engine


def lithium_brine_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Lithium brine logistics consignments by brine kind, assays and lots."""
    return health_spec(
        _Scope(engine, actor),
        ("lithium_brine_consignment", "brine_kind", "tanker_count", "consignments"),
        ("lithium_brine_assay_certificate", "assays_by_state", "assays_pass_bp"),
        ("lithium_carbonate_lot", "lot_weight_grams", ("shipped",), "shipped_lot_weight_grams"),
        (
            "lithium_hydroxide_conversion_run",
            "converter_name",
            "output_grams",
            ("bagged",),
            "bagged_output_grams_by_converter_name",
        ),
        ("lithium_export_permit_declaration", "permit_kind", "declarations_by_permit_kind"),
    )


def rare_earth_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Rare earth logistics consignments by oxide kind, assays and lots."""
    return health_spec(
        _Scope(engine, actor),
        ("rare_earth_consignment", "oxide_kind", "drum_count", "consignments"),
        ("rare_earth_purity_assay", "assays_by_state", "assays_pass_bp"),
        ("rare_earth_oxide_lot", "lot_weight_grams", ("shipped",), "shipped_lot_weight_grams"),
        (
            "rare_earth_separation_run",
            "plant_name",
            "oxide_grams",
            ("drummed",),
            "drummed_oxide_grams_by_plant_name",
        ),
        ("rare_earth_export_quota_declaration", "quota_kind", "declarations_by_quota_kind"),
    )


def graphite_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Graphite logistics consignments by graphite kind, assays and lots."""
    return health_spec(
        _Scope(engine, actor),
        ("graphite_consignment", "graphite_kind", "bag_count", "consignments"),
        ("graphite_carbon_assay", "assays_by_state", "assays_pass_bp"),
        ("graphite_flake_lot", "lot_weight_grams", ("shipped",), "shipped_lot_weight_grams"),
        (
            "graphite_spheronisation_run",
            "plant_name",
            "spherical_grams",
            ("classified",),
            "classified_spherical_grams_by_plant_name",
        ),
        ("graphite_export_control_declaration", "control_kind", "declarations_by_control_kind"),
    )


def phosphate_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Phosphate logistics consignments by phosphate kind, assays and lots."""
    return health_spec(
        _Scope(engine, actor),
        ("phosphate_consignment", "phosphate_kind", "parcel_count", "consignments"),
        ("phosphate_p2o5_assay", "assays_by_state", "assays_pass_bp"),
        ("phosphate_rock_lot", "lot_weight_grams", ("shipped",), "shipped_lot_weight_grams"),
        (
            "phosphate_beneficiation_run",
            "plant_name",
            "concentrate_grams",
            ("dried",),
            "dried_concentrate_grams_by_plant_name",
        ),
        ("phosphate_cadmium_declaration", "cadmium_class", "declarations_by_cadmium_class"),
    )


def potash_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Potash logistics consignments by potash kind, assays and lots."""
    return health_spec(
        _Scope(engine, actor),
        ("potash_consignment", "potash_kind", "bag_count", "consignments"),
        ("potash_k2o_assay", "assays_by_state", "assays_pass_bp"),
        ("potash_granular_lot", "lot_weight_grams", ("shipped",), "shipped_lot_weight_grams"),
        (
            "potash_flotation_run",
            "plant_name",
            "concentrate_grams",
            ("dried",),
            "dried_concentrate_grams_by_plant_name",
        ),
        ("potash_origin_declaration", "origin_kind", "declarations_by_origin_kind"),
    )


def ammonia_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Ammonia logistics consignments by ammonia kind, assays and lots."""
    return health_spec(
        _Scope(engine, actor),
        ("ammonia_consignment", "ammonia_kind", "tank_count", "consignments"),
        ("ammonia_purity_assay", "assays_by_state", "assays_pass_bp"),
        ("ammonia_refrigerated_lot", "lot_weight_grams", ("shipped",), "shipped_lot_weight_grams"),
        (
            "ammonia_synthesis_run",
            "plant_name",
            "ammonia_grams",
            ("stored",),
            "stored_ammonia_grams_by_plant_name",
        ),
        ("ammonia_hazard_declaration", "hazard_class", "declarations_by_hazard_class"),
    )
