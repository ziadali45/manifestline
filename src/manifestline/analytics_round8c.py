"""Health analytics for round-8c freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def iron_ore_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Iron ore logistics shipments by ore kind, assays and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("iron_ore_shipment", ("wagon_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("iron_ore_assay_certificate")
    done = q.totals("iron_ore_stockpile_lot", ("lot_weight_grams",), ("loaded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "shipments_by_state": q.count("iron_ore_shipment"),
        "shipments_by_ore_kind": q.count("iron_ore_shipment", "ore_kind"),
        "wagon_count": loads["wagon_count"],
        "freight_cents": loads["freight_cents"],
        "assays_by_state": checks,
        "assay_pass_bp": ratio_bp(passed, passed + failed),
        "loaded_lot_weight_grams": done["lot_weight_grams"],
        "grouped_grams_by_rail_operator": q.group(
            "iron_ore_train_rake",
            "rail_operator",
            "rake_weight_grams",
            ("loaded", "departed"),
        ),
        "declarations_by_moisture_basis": q.count(
            "iron_ore_moisture_declaration", "moisture_basis"
        ),
    }
