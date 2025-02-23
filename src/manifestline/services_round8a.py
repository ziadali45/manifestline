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
