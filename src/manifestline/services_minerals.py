"""Services Minerals: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import assayed_position
from manifestline.services_common import bound as _bound


def slate_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one slate consignment."""
    return assayed_position(
        _bound(engine, actor, "slate_consignment", parent_id),
        ("slate_kind", "finish_kind", "crate_count"),
        "slate_flexural_assay",
        ("slate_block_lot", ("crate_count", "lot_cents"), ("trimmed",)),
        ("slate_warehouse_receipt", "crate_count", ("stored", "released")),
        ("slate_crating_order", ("crate_count", "crated_grams"), ("despatched",)),
        (
            "trimmed_crates",
            "trimmed_lot_cents",
            "despatched_crates",
            "despatched_crated_grams",
            "despatched_crates_bp",
            "stored_crates",
        ),
    )


def limestone_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one limestone consignment."""
    return assayed_position(
        _bound(engine, actor, "limestone_consignment", parent_id),
        ("limestone_kind", "product_kind", "wagon_count"),
        "limestone_purity_assay",
        ("limestone_quarry_lot", ("wagon_count", "lot_cents"), ("screened",)),
        ("limestone_silo_receipt", "wagon_count", ("stored", "released")),
        ("limestone_loading_order", ("wagon_count", "loaded_grams"), ("despatched",)),
        (
            "screened_wagons",
            "screened_lot_cents",
            "despatched_wagons",
            "despatched_loaded_grams",
            "despatched_wagons_bp",
            "stored_wagons",
        ),
    )


def silica_sand_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one silica sand consignment."""
    return assayed_position(
        _bound(engine, actor, "silica_sand_consignment", parent_id),
        ("sand_kind", "grade_kind", "bulk_bag_count"),
        "silica_sand_purity_assay",
        ("silica_sand_pit_lot", ("bulk_bag_count", "lot_cents"), ("dried",)),
        ("silica_sand_silo_receipt", "bulk_bag_count", ("stored", "released")),
        ("silica_sand_bagging_order", ("bulk_bag_count", "bagged_grams"), ("despatched",)),
        (
            "dried_bulk_bags",
            "dried_lot_cents",
            "despatched_bulk_bags",
            "despatched_bagged_grams",
            "despatched_bulk_bags_bp",
            "stored_bulk_bags",
        ),
    )


def feldspar_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one feldspar consignment."""
    return assayed_position(
        _bound(engine, actor, "feldspar_consignment", parent_id),
        ("feldspar_kind", "product_kind", "bulk_bag_count"),
        "feldspar_alkali_assay",
        ("feldspar_ore_lot", ("bulk_bag_count", "lot_cents"), ("milled",)),
        ("feldspar_warehouse_receipt", "bulk_bag_count", ("stored", "released")),
        ("feldspar_bagging_order", ("bulk_bag_count", "bagged_grams"), ("despatched",)),
        (
            "milled_bulk_bags",
            "milled_lot_cents",
            "despatched_bulk_bags",
            "despatched_bagged_grams",
            "despatched_bulk_bags_bp",
            "stored_bulk_bags",
        ),
    )


def kaolin_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one kaolin consignment."""
    return assayed_position(
        _bound(engine, actor, "kaolin_consignment", parent_id),
        ("kaolin_kind", "product_kind", "pallet_count"),
        "kaolin_brightness_assay",
        ("kaolin_pit_lot", ("pallet_count", "lot_cents"), ("refined",)),
        ("kaolin_warehouse_receipt", "pallet_count", ("stored", "released")),
        ("kaolin_bagging_order", ("pallet_count", "bagged_grams"), ("despatched",)),
        (
            "refined_pallets",
            "refined_lot_cents",
            "despatched_pallets",
            "despatched_bagged_grams",
            "despatched_pallets_bp",
            "stored_pallets",
        ),
    )


def bentonite_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one bentonite consignment."""
    return assayed_position(
        _bound(engine, actor, "bentonite_consignment", parent_id),
        ("bentonite_kind", "product_kind", "bulk_bag_count"),
        "bentonite_swelling_assay",
        ("bentonite_pit_lot", ("bulk_bag_count", "lot_cents"), ("activated",)),
        ("bentonite_warehouse_receipt", "bulk_bag_count", ("stored", "released")),
        ("bentonite_bagging_order", ("bulk_bag_count", "bagged_grams"), ("despatched",)),
        (
            "activated_bulk_bags",
            "activated_lot_cents",
            "despatched_bulk_bags",
            "despatched_bagged_grams",
            "despatched_bulk_bags_bp",
            "stored_bulk_bags",
        ),
    )


def perlite_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one perlite consignment."""
    return assayed_position(
        _bound(engine, actor, "perlite_consignment", parent_id),
        ("perlite_kind", "product_kind", "bulk_bag_count"),
        "perlite_density_assay",
        ("perlite_ore_lot", ("bulk_bag_count", "lot_cents"), ("expanded",)),
        ("perlite_warehouse_receipt", "bulk_bag_count", ("stored", "released")),
        ("perlite_bagging_order", ("bulk_bag_count", "bagged_grams"), ("despatched",)),
        (
            "expanded_bulk_bags",
            "expanded_lot_cents",
            "despatched_bulk_bags",
            "despatched_bagged_grams",
            "despatched_bulk_bags_bp",
            "stored_bulk_bags",
        ),
    )
