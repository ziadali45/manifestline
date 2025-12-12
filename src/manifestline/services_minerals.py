"""Services Minerals: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import position_head
from manifestline.validation import ratio_bp


def slate_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one slate consignment."""
    q = _bound(engine, actor, "slate_consignment", parent_id)
    test = q.states("slate_flexural_assay")
    lot = q.totals("slate_block_lot", ("crate_count", "lot_cents"), ("trimmed",))
    warehouse = q.totals("slate_warehouse_receipt", ("crate_count",), ("stored", "released"))
    packed = q.totals(
        "slate_crating_order", ("crate_count", "crated_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "slate_kind", "finish_kind", "crate_count") | {
        "trimmed_crates": lot["crate_count"],
        "trimmed_lot_cents": lot["lot_cents"],
        "despatched_crates": packed["crate_count"],
        "despatched_crated_grams": packed["crated_grams"],
        "despatched_crates_bp": ratio_bp(
            packed["crate_count"], q.row["crate_count"]
        ),
        "stored_crates": warehouse["crate_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def limestone_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one limestone consignment."""
    q = _bound(engine, actor, "limestone_consignment", parent_id)
    test = q.states("limestone_purity_assay")
    lot = q.totals("limestone_quarry_lot", ("wagon_count", "lot_cents"), ("screened",))
    warehouse = q.totals("limestone_silo_receipt", ("wagon_count",), ("stored", "released"))
    packed = q.totals(
        "limestone_loading_order", ("wagon_count", "loaded_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "limestone_kind", "product_kind", "wagon_count") | {
        "screened_wagons": lot["wagon_count"],
        "screened_lot_cents": lot["lot_cents"],
        "despatched_wagons": packed["wagon_count"],
        "despatched_loaded_grams": packed["loaded_grams"],
        "despatched_wagons_bp": ratio_bp(
            packed["wagon_count"], q.row["wagon_count"]
        ),
        "stored_wagons": warehouse["wagon_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def silica_sand_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one silica sand consignment."""
    q = _bound(engine, actor, "silica_sand_consignment", parent_id)
    test = q.states("silica_sand_purity_assay")
    lot = q.totals("silica_sand_pit_lot", ("bulk_bag_count", "lot_cents"), ("dried",))
    warehouse = q.totals("silica_sand_silo_receipt", ("bulk_bag_count",), ("stored", "released"))
    packed = q.totals(
        "silica_sand_bagging_order", ("bulk_bag_count", "bagged_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "sand_kind", "grade_kind", "bulk_bag_count") | {
        "dried_bulk_bags": lot["bulk_bag_count"],
        "dried_lot_cents": lot["lot_cents"],
        "despatched_bulk_bags": packed["bulk_bag_count"],
        "despatched_bagged_grams": packed["bagged_grams"],
        "despatched_bulk_bags_bp": ratio_bp(
            packed["bulk_bag_count"], q.row["bulk_bag_count"]
        ),
        "stored_bulk_bags": warehouse["bulk_bag_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def feldspar_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one feldspar consignment."""
    q = _bound(engine, actor, "feldspar_consignment", parent_id)
    test = q.states("feldspar_alkali_assay")
    lot = q.totals("feldspar_ore_lot", ("bulk_bag_count", "lot_cents"), ("milled",))
    warehouse = q.totals("feldspar_warehouse_receipt", ("bulk_bag_count",), ("stored", "released"))
    packed = q.totals(
        "feldspar_bagging_order", ("bulk_bag_count", "bagged_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "feldspar_kind", "product_kind", "bulk_bag_count") | {
        "milled_bulk_bags": lot["bulk_bag_count"],
        "milled_lot_cents": lot["lot_cents"],
        "despatched_bulk_bags": packed["bulk_bag_count"],
        "despatched_bagged_grams": packed["bagged_grams"],
        "despatched_bulk_bags_bp": ratio_bp(
            packed["bulk_bag_count"], q.row["bulk_bag_count"]
        ),
        "stored_bulk_bags": warehouse["bulk_bag_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def kaolin_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one kaolin consignment."""
    q = _bound(engine, actor, "kaolin_consignment", parent_id)
    test = q.states("kaolin_brightness_assay")
    lot = q.totals("kaolin_pit_lot", ("pallet_count", "lot_cents"), ("refined",))
    warehouse = q.totals("kaolin_warehouse_receipt", ("pallet_count",), ("stored", "released"))
    packed = q.totals(
        "kaolin_bagging_order", ("pallet_count", "bagged_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "kaolin_kind", "product_kind", "pallet_count") | {
        "refined_pallets": lot["pallet_count"],
        "refined_lot_cents": lot["lot_cents"],
        "despatched_pallets": packed["pallet_count"],
        "despatched_bagged_grams": packed["bagged_grams"],
        "despatched_pallets_bp": ratio_bp(
            packed["pallet_count"], q.row["pallet_count"]
        ),
        "stored_pallets": warehouse["pallet_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def bentonite_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one bentonite consignment."""
    q = _bound(engine, actor, "bentonite_consignment", parent_id)
    test = q.states("bentonite_swelling_assay")
    lot = q.totals("bentonite_pit_lot", ("bulk_bag_count", "lot_cents"), ("activated",))
    warehouse = q.totals("bentonite_warehouse_receipt", ("bulk_bag_count",), ("stored", "released"))
    packed = q.totals(
        "bentonite_bagging_order", ("bulk_bag_count", "bagged_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "bentonite_kind", "product_kind", "bulk_bag_count") | {
        "activated_bulk_bags": lot["bulk_bag_count"],
        "activated_lot_cents": lot["lot_cents"],
        "despatched_bulk_bags": packed["bulk_bag_count"],
        "despatched_bagged_grams": packed["bagged_grams"],
        "despatched_bulk_bags_bp": ratio_bp(
            packed["bulk_bag_count"], q.row["bulk_bag_count"]
        ),
        "stored_bulk_bags": warehouse["bulk_bag_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def perlite_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one perlite consignment."""
    q = _bound(engine, actor, "perlite_consignment", parent_id)
    test = q.states("perlite_density_assay")
    lot = q.totals("perlite_ore_lot", ("bulk_bag_count", "lot_cents"), ("expanded",))
    warehouse = q.totals("perlite_warehouse_receipt", ("bulk_bag_count",), ("stored", "released"))
    packed = q.totals(
        "perlite_bagging_order", ("bulk_bag_count", "bagged_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "perlite_kind", "product_kind", "bulk_bag_count") | {
        "expanded_bulk_bags": lot["bulk_bag_count"],
        "expanded_lot_cents": lot["lot_cents"],
        "despatched_bulk_bags": packed["bulk_bag_count"],
        "despatched_bagged_grams": packed["bagged_grams"],
        "despatched_bulk_bags_bp": ratio_bp(
            packed["bulk_bag_count"], q.row["bulk_bag_count"]
        ),
        "stored_bulk_bags": warehouse["bulk_bag_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }
