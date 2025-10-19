"""Services Metals: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import position_head
from manifestline.validation import ratio_bp


def zinc_concentrate_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one zinc concentrate consignment."""
    q = _bound(engine, actor, "zinc_concentrate_consignment", parent_id)
    test = q.states("zinc_concentrate_assay_certificate")
    lot = q.totals("zinc_concentrate_stockpile_lot", ("bag_count", "lot_cents"), ("loaded",))
    warehouse = q.totals(
        "zinc_concentrate_warehouse_receipt", ("bag_count",), ("stored", "released")
    )
    packed = q.totals(
        "zinc_concentrate_bagging_order", ("bag_count", "bagged_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "concentrate_kind", "destination_kind", "bag_count") | {
        "loaded_bags": lot["bag_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "despatched_bags": packed["bag_count"],
        "despatched_bagged_grams": packed["bagged_grams"],
        "despatched_bags_bp": ratio_bp(packed["bag_count"], q.row["bag_count"]),
        "stored_bags": warehouse["bag_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }
