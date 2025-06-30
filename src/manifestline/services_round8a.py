"""Round-8a services: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import position_head
from manifestline.validation import ratio_bp


def lithium_brine_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one lithium brine consignment."""
    q = _bound(engine, actor, "lithium_brine_consignment", parent_id)
    test = q.states("lithium_brine_assay_certificate")
    lot = q.totals("lithium_carbonate_lot", ("bag_count", "lot_cents"), ("shipped",))
    warehouse = q.totals("lithium_brine_tank_receipt", ("tank_count",), ("stored", "released"))
    process = q.totals("lithium_hydroxide_conversion_run", ("output_grams",), ("bagged",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "brine_kind", "product_form", "tanker_count") | {
        "shipped_bag_count": lot["bag_count"],
        "shipped_lot_cents": lot["lot_cents"],
        "shipped_bag_count_bp": ratio_bp(lot["bag_count"], int(q.row["tanker_count"] or 0)),
        "stored_tank_count": warehouse["tank_count"],
        "bagged_output_grams": process["output_grams"],
        "assay_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }


def rare_earth_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one rare earth consignment."""
    q = _bound(engine, actor, "rare_earth_consignment", parent_id)
    test = q.states("rare_earth_purity_assay")
    lot = q.totals("rare_earth_oxide_lot", ("drum_count", "lot_cents"), ("shipped",))
    warehouse = q.totals(
        "rare_earth_bonded_warehouse_receipt", ("drum_count",), ("stored", "released")
    )
    process = q.totals("rare_earth_separation_run", ("oxide_grams",), ("drummed",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "oxide_kind", "separation_stage", "drum_count") | {
        "shipped_drum_count": lot["drum_count"],
        "shipped_lot_cents": lot["lot_cents"],
        "shipped_drum_count_bp": ratio_bp(lot["drum_count"], int(q.row["drum_count"] or 0)),
        "stored_drum_count": warehouse["drum_count"],
        "drummed_oxide_grams": process["oxide_grams"],
        "assay_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }


def graphite_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one graphite consignment."""
    q = _bound(engine, actor, "graphite_consignment", parent_id)
    test = q.states("graphite_carbon_assay")
    lot = q.totals("graphite_flake_lot", ("bag_count", "lot_cents"), ("shipped",))
    warehouse = q.totals("graphite_warehouse_receipt", ("pallet_count",), ("stored", "released"))
    process = q.totals("graphite_spheronisation_run", ("spherical_grams",), ("classified",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "graphite_kind", "mesh_class", "bag_count") | {
        "shipped_bag_count": lot["bag_count"],
        "shipped_lot_cents": lot["lot_cents"],
        "shipped_bag_count_bp": ratio_bp(lot["bag_count"], int(q.row["bag_count"] or 0)),
        "stored_pallet_count": warehouse["pallet_count"],
        "classified_spherical_grams": process["spherical_grams"],
        "assay_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }


def phosphate_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one phosphate consignment."""
    q = _bound(engine, actor, "phosphate_consignment", parent_id)
    test = q.states("phosphate_p2o5_assay")
    lot = q.totals("phosphate_rock_lot", ("parcel_count", "lot_cents"), ("shipped",))
    warehouse = q.totals("phosphate_silo_storage_receipt", ("cell_count",), ("stored", "released"))
    process = q.totals("phosphate_beneficiation_run", ("concentrate_grams",), ("dried",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "phosphate_kind", "grade_class", "parcel_count") | {
        "shipped_parcel_count": lot["parcel_count"],
        "shipped_lot_cents": lot["lot_cents"],
        "shipped_parcel_count_bp": ratio_bp(lot["parcel_count"], int(q.row["parcel_count"] or 0)),
        "stored_cell_count": warehouse["cell_count"],
        "dried_concentrate_grams": process["concentrate_grams"],
        "assay_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }


def potash_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one potash consignment."""
    q = _bound(engine, actor, "potash_consignment", parent_id)
    test = q.states("potash_k2o_assay")
    lot = q.totals("potash_granular_lot", ("wagon_count", "lot_cents"), ("shipped",))
    warehouse = q.totals("potash_warehouse_receipt", ("bay_count",), ("stored", "released"))
    process = q.totals("potash_flotation_run", ("concentrate_grams",), ("dried",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "potash_kind", "grade_class", "bag_count") | {
        "shipped_wagon_count": lot["wagon_count"],
        "shipped_lot_cents": lot["lot_cents"],
        "shipped_wagon_count_bp": ratio_bp(lot["wagon_count"], int(q.row["bag_count"] or 0)),
        "stored_bay_count": warehouse["bay_count"],
        "dried_concentrate_grams": process["concentrate_grams"],
        "assay_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }


def ammonia_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one ammonia consignment."""
    q = _bound(engine, actor, "ammonia_consignment", parent_id)
    test = q.states("ammonia_purity_assay")
    lot = q.totals("ammonia_refrigerated_lot", ("tank_count", "lot_cents"), ("shipped",))
    warehouse = q.totals(
        "ammonia_sphere_storage_receipt", ("sphere_count",), ("stored", "released")
    )
    process = q.totals("ammonia_synthesis_run", ("ammonia_grams",), ("stored",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "ammonia_kind", "cargo_form", "tank_count") | {
        "shipped_tank_count": lot["tank_count"],
        "shipped_lot_cents": lot["lot_cents"],
        "shipped_tank_count_bp": ratio_bp(lot["tank_count"], int(q.row["tank_count"] or 0)),
        "stored_sphere_count": warehouse["sphere_count"],
        "stored_ammonia_grams": process["ammonia_grams"],
        "assay_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }
