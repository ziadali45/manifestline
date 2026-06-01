"""Bulk Cargo services: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound


def iron_ore_export_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one consignment in this area."""
    q = _bound(engine, actor, "iron_ore_export_consignment", parent_id)
    test = q.states("iron_ore_export_grade_assay")
    lot = q.totals("iron_ore_export_mine_lot", ("wagon_count", "ore_cents"), ("accepted",))
    warehouse = q.totals(
        "iron_ore_export_stockyard_receipt", ("wagon_count",), ("stored", "released")
    )
    packed = q.totals(
        "iron_ore_export_wagon_loading_order", ("wagon_count", "loaded_ore_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "ore_kind", "load_kind", "wagon_count") | {
        "accepted_wagons": lot["wagon_count"],
        "accepted_ore_cents": lot["ore_cents"],
        "despatched_wagons": packed["wagon_count"],
        "despatched_loaded_ore_grams": packed["loaded_ore_grams"],
        "despatched_wagons_bp": ratio_bp(packed["wagon_count"], int(q.row["wagon_count"] or 0)),
        "stored_wagons": warehouse["wagon_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }
