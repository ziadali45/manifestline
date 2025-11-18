"""Analytics Minerals: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import assayed_health
from manifestline.engine import Engine


def slate_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Slate logistics consignments by slate kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "slate_consignment", ("crate_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("slate_flexural_assay")
    done = q.totals("slate_block_lot", ("block_grams",), ("trimmed",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("slate_consignment"),
        "consignments_by_slate_kind": q.count("slate_consignment", "slate_kind"),
        "crate_count": loads["crate_count"],
        "freight_cents": loads["freight_cents"],
        "slate_flexural_assay_by_state": checks,
        "slate_flexural_assay_pass_bp": ratio_bp(passed, passed + failed),
        "trimmed_block_grams": done["block_grams"],
        "trimmed_block_grams_by_quarry_name": q.group(
            "slate_block_lot",
            "quarry_name",
            "block_grams",
            ("trimmed",),
        ),
        "slate_origin_declaration_by_declaration_kind": q.count(
            "slate_origin_declaration", "declaration_kind"
        ),
    }
