"""Services SpecialistA: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import processed_position


def lithium_brine_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one lithium brine consignment."""
    return processed_position(
        _bound(engine, actor, "lithium_brine_consignment", parent_id),
        ("brine_kind", "product_form", "tanker_count"),
        "lithium_brine_assay_certificate",
        ("lithium_carbonate_lot", ("bag_count", "lot_cents"), ("shipped",)),
        ("lithium_brine_tank_receipt", "tank_count", ("stored", "released")),
        ("lithium_hydroxide_conversion_run", "output_grams", ("bagged",)),
        (
            "shipped_bag_count",
            "shipped_lot_cents",
            "shipped_bag_count_bp",
            "stored_tank_count",
            "bagged_output_grams",
        ),
    )


def rare_earth_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one rare earth consignment."""
    return processed_position(
        _bound(engine, actor, "rare_earth_consignment", parent_id),
        ("oxide_kind", "separation_stage", "drum_count"),
        "rare_earth_purity_assay",
        ("rare_earth_oxide_lot", ("drum_count", "lot_cents"), ("shipped",)),
        ("rare_earth_bonded_warehouse_receipt", "drum_count", ("stored", "released")),
        ("rare_earth_separation_run", "oxide_grams", ("drummed",)),
        (
            "shipped_drum_count",
            "shipped_lot_cents",
            "shipped_drum_count_bp",
            "stored_drum_count",
            "drummed_oxide_grams",
        ),
    )


def graphite_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one graphite consignment."""
    return processed_position(
        _bound(engine, actor, "graphite_consignment", parent_id),
        ("graphite_kind", "mesh_class", "bag_count"),
        "graphite_carbon_assay",
        ("graphite_flake_lot", ("bag_count", "lot_cents"), ("shipped",)),
        ("graphite_warehouse_receipt", "pallet_count", ("stored", "released")),
        ("graphite_spheronisation_run", "spherical_grams", ("classified",)),
        (
            "shipped_bag_count",
            "shipped_lot_cents",
            "shipped_bag_count_bp",
            "stored_pallet_count",
            "classified_spherical_grams",
        ),
    )


def phosphate_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one phosphate consignment."""
    return processed_position(
        _bound(engine, actor, "phosphate_consignment", parent_id),
        ("phosphate_kind", "grade_class", "parcel_count"),
        "phosphate_p2o5_assay",
        ("phosphate_rock_lot", ("parcel_count", "lot_cents"), ("shipped",)),
        ("phosphate_silo_storage_receipt", "cell_count", ("stored", "released")),
        ("phosphate_beneficiation_run", "concentrate_grams", ("dried",)),
        (
            "shipped_parcel_count",
            "shipped_lot_cents",
            "shipped_parcel_count_bp",
            "stored_cell_count",
            "dried_concentrate_grams",
        ),
    )


def potash_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one potash consignment."""
    return processed_position(
        _bound(engine, actor, "potash_consignment", parent_id),
        ("potash_kind", "grade_class", "bag_count"),
        "potash_k2o_assay",
        ("potash_granular_lot", ("wagon_count", "lot_cents"), ("shipped",)),
        ("potash_warehouse_receipt", "bay_count", ("stored", "released")),
        ("potash_flotation_run", "concentrate_grams", ("dried",)),
        (
            "shipped_wagon_count",
            "shipped_lot_cents",
            "shipped_wagon_count_bp",
            "stored_bay_count",
            "dried_concentrate_grams",
        ),
    )


def ammonia_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one ammonia consignment."""
    return processed_position(
        _bound(engine, actor, "ammonia_consignment", parent_id),
        ("ammonia_kind", "cargo_form", "tank_count"),
        "ammonia_purity_assay",
        ("ammonia_refrigerated_lot", ("tank_count", "lot_cents"), ("shipped",)),
        ("ammonia_sphere_storage_receipt", "sphere_count", ("stored", "released")),
        ("ammonia_synthesis_run", "ammonia_grams", ("stored",)),
        (
            "shipped_tank_count",
            "shipped_lot_cents",
            "shipped_tank_count_bp",
            "stored_sphere_count",
            "stored_ammonia_grams",
        ),
    )
