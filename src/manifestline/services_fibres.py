"""Services Fibres: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import position_head
from manifestline.validation import ratio_bp


def tea_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one tea export consignment."""
    q = _bound(engine, actor, "tea_consignment", parent_id)
    test = q.states("tea_tasting_assay")
    lot = q.totals("tea_garden_lot", ("chest_count", "leaf_cents"), ("accepted",))
    warehouse = q.totals("tea_warehouse_receipt", ("chest_count",), ("stored", "released"))
    packed = q.totals(
        "tea_chest_packing_order", ("chest_count", "packed_leaf_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "leaf_kind", "pack_kind", "chest_count") | {
        "accepted_chests": lot["chest_count"],
        "accepted_lot_cents": lot["leaf_cents"],
        "despatched_chests": packed["chest_count"],
        "despatched_packed_leaf_grams": packed["packed_leaf_grams"],
        "despatched_chests_bp": ratio_bp(packed["chest_count"], q.row["chest_count"]),
        "stored_chests": warehouse["chest_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def sesame_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one sesame seed consignment."""
    q = _bound(engine, actor, "sesame_consignment", parent_id)
    test = q.states("sesame_purity_assay")
    lot = q.totals("sesame_harvest_lot", ("bag_count", "seed_cents"), ("accepted",))
    warehouse = q.totals("sesame_warehouse_receipt", ("bag_count",), ("stored", "released"))
    packed = q.totals("sesame_bagging_order", ("bag_count", "bagged_grams"), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "seed_kind", "grade_kind", "bag_count") | {
        "accepted_bags": lot["bag_count"],
        "accepted_lot_cents": lot["seed_cents"],
        "despatched_bags": packed["bag_count"],
        "despatched_bagged_grams": packed["bagged_grams"],
        "despatched_bags_bp": ratio_bp(packed["bag_count"], q.row["bag_count"]),
        "stored_bags": warehouse["bag_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def flax_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one flax fibre consignment."""
    q = _bound(engine, actor, "flax_consignment", parent_id)
    test = q.states("flax_fineness_assay")
    lot = q.totals("flax_straw_lot", ("bale_count", "straw_cents"), ("scotched",))
    warehouse = q.totals("flax_warehouse_receipt", ("bale_count",), ("stored", "released"))
    packed = q.totals(
        "flax_bale_pressing_order", ("bale_count", "pressed_flax_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "retting_kind", "output_kind", "bale_count") | {
        "scotched_bales": lot["bale_count"],
        "scotched_lot_cents": lot["straw_cents"],
        "despatched_bales": packed["bale_count"],
        "despatched_pressed_flax_grams": packed["pressed_flax_grams"],
        "despatched_bales_bp": ratio_bp(packed["bale_count"], q.row["bale_count"]),
        "stored_bales": warehouse["bale_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def hemp_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one hemp fibre consignment."""
    q = _bound(engine, actor, "hemp_consignment", parent_id)
    test = q.states("hemp_thc_assay")
    lot = q.totals("hemp_stalk_lot", ("bale_count", "stalk_cents"), ("decorticated",))
    warehouse = q.totals("hemp_warehouse_receipt", ("bale_count",), ("stored", "released"))
    packed = q.totals(
        "hemp_bale_wrapping_order", ("bale_count", "wrapped_hemp_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "cultivar_kind", "output_kind", "bale_count") | {
        "decorticated_bales": lot["bale_count"],
        "decorticated_lot_cents": lot["stalk_cents"],
        "despatched_bales": packed["bale_count"],
        "despatched_wrapped_hemp_grams": packed["wrapped_hemp_grams"],
        "despatched_bales_bp": ratio_bp(packed["bale_count"], q.row["bale_count"]),
        "stored_bales": warehouse["bale_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def sisal_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one sisal fibre consignment."""
    q = _bound(engine, actor, "sisal_consignment", parent_id)
    test = q.states("sisal_tensile_assay")
    lot = q.totals("sisal_leaf_lot", ("bale_count", "leaf_cents"), ("brushed",))
    warehouse = q.totals("sisal_warehouse_receipt", ("bale_count",), ("stored", "released"))
    packed = q.totals(
        "sisal_bale_pressing_order", ("bale_count", "pressed_sisal_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "grade_kind", "output_kind", "bale_count") | {
        "brushed_bales": lot["bale_count"],
        "brushed_lot_cents": lot["leaf_cents"],
        "despatched_bales": packed["bale_count"],
        "despatched_pressed_sisal_grams": packed["pressed_sisal_grams"],
        "despatched_bales_bp": ratio_bp(packed["bale_count"], q.row["bale_count"]),
        "stored_bales": warehouse["bale_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def coir_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one coir fibre consignment."""
    q = _bound(engine, actor, "coir_consignment", parent_id)
    test = q.states("coir_salt_assay")
    lot = q.totals("coir_husk_lot", ("bale_count", "husk_cents"), ("defibred",))
    warehouse = q.totals("coir_warehouse_receipt", ("bale_count",), ("stored", "released"))
    packed = q.totals(
        "coir_bale_strapping_order", ("bale_count", "strapped_coir_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "coir_kind", "output_kind", "bale_count") | {
        "defibred_bales": lot["bale_count"],
        "defibred_lot_cents": lot["husk_cents"],
        "despatched_bales": packed["bale_count"],
        "despatched_strapped_coir_grams": packed["strapped_coir_grams"],
        "despatched_bales_bp": ratio_bp(packed["bale_count"], q.row["bale_count"]),
        "stored_bales": warehouse["bale_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def ramie_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one ramie fibre consignment."""
    q = _bound(engine, actor, "ramie_consignment", parent_id)
    test = q.states("ramie_gum_assay")
    lot = q.totals("ramie_ribbon_lot", ("bale_count", "ribbon_cents"), ("degummed",))
    warehouse = q.totals("ramie_warehouse_receipt", ("bale_count",), ("stored", "released"))
    packed = q.totals(
        "ramie_bale_packing_order", ("bale_count", "packed_ramie_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "cultivar_kind", "output_kind", "bale_count") | {
        "degummed_bales": lot["bale_count"],
        "degummed_lot_cents": lot["ribbon_cents"],
        "despatched_bales": packed["bale_count"],
        "despatched_packed_ramie_grams": packed["packed_ramie_grams"],
        "despatched_bales_bp": ratio_bp(packed["bale_count"], q.row["bale_count"]),
        "stored_bales": warehouse["bale_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }
