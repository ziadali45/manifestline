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
