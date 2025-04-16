"""Round-8c services: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import position_head
from manifestline.validation import ratio_bp


def iron_ore_shipment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one iron ore shipment."""
    q = _bound(engine, actor, "iron_ore_shipment", parent_id)
    test = q.states("iron_ore_assay_certificate")
    lot = q.totals("iron_ore_stockpile_lot", ("wagon_count", "handling_cents"), ("loaded",))
    stored = q.totals("iron_ore_port_stockyard_receipt", ("wagon_count",), ("stored", "reclaimed"))
    extra = q.totals("iron_ore_ship_loader_run", ("loaded_grams",), ("completed",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "ore_kind", "grade_class", "wagon_count") | {
        "loaded_lot_wagon_count": lot["wagon_count"],
        "loaded_lot_cents": lot["handling_cents"],
        "loaded_lot_bp": ratio_bp(lot["wagon_count"], int(q.row["wagon_count"] or 0)),
        "stored_wagon_count": stored["wagon_count"],
        "loaded_grams": extra["loaded_grams"],
        "assay_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }


def coking_coal_shipment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one coking coal shipment."""
    q = _bound(engine, actor, "coking_coal_shipment", parent_id)
    test = q.states("coking_coal_quality_certificate")
    lot = q.totals("coking_coal_wash_lot", ("wagon_count", "washing_cents"), ("stockpiled",))
    stored = q.totals("coking_coal_stockpile_receipt", ("wagon_count",), ("stored", "reclaimed"))
    extra = q.totals("coking_coal_port_loading_order", ("loaded_grams",), ("completed",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "coal_kind", "rank_class", "wagon_count") | {
        "stockpiled_lot_wagon_count": lot["wagon_count"],
        "stockpiled_lot_cents": lot["washing_cents"],
        "stockpiled_lot_bp": ratio_bp(lot["wagon_count"], int(q.row["wagon_count"] or 0)),
        "stored_wagon_count": stored["wagon_count"],
        "loaded_grams": extra["loaded_grams"],
        "assay_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }
