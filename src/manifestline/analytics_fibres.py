"""Analytics Fibres: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import assayed_health
from manifestline.engine import Engine


def tea_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Tea export logistics consignments by leaf kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("tea_consignment", ("chest_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("tea_tasting_assay")
    done = q.totals("tea_garden_lot", ("leaf_grams",), ("accepted",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("tea_consignment"),
        "consignments_by_leaf_kind": q.count("tea_consignment", "leaf_kind"),
        "chest_count": loads["chest_count"],
        "freight_cents": loads["freight_cents"],
        "tea_tasting_assay_by_state": checks,
        "tea_tasting_assay_pass_bp": ratio_bp(passed, passed + failed),
        "accepted_leaf_grams": done["leaf_grams"],
        "accepted_leaf_grams_by_garden_name": q.group(
            "tea_garden_lot",
            "garden_name",
            "leaf_grams",
            ("accepted",),
        ),
        "tea_export_certificate_by_certificate_kind": q.count(
            "tea_export_certificate", "certificate_kind"
        ),
    }
