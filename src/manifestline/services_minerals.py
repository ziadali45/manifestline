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
