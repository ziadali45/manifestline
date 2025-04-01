"""Round-8b services: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import position_head
from manifestline.validation import ratio_bp


def methanol_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one methanol consignment."""
    q = _bound(engine, actor, "methanol_consignment", parent_id)
    test = q.states("methanol_purity_assay")
    lot = q.totals("methanol_shore_tank_lot", ("tank_count", "lot_cents"), ("loaded",))
    warehouse = q.totals("methanol_tank_farm_receipt", ("tank_count",), ("stored", "released"))
    extra = q.totals("methanol_vapour_recovery_record", ("recovered_grams",), ("completed",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "grade_kind", "carriage_kind", "tank_count") | {
        "loaded_tank_count": lot["tank_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "loaded_tank_count_bp": ratio_bp(lot["tank_count"], int(q.row["tank_count"] or 0)),
        "stored_tank_count": warehouse["tank_count"],
        "recovered_vapour_grams": extra["recovered_grams"],
        "purity_assays_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_purity_assays": test.get("failed", 0),
    }
