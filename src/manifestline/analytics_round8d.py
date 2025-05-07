"""Health analytics for round-8d freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def cashew_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Cashew logistics consignments by kernel grade, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("cashew_consignment", ("carton_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("cashew_kernel_grading")
    done = q.totals("cashew_raw_nut_lot", ("raw_weight_grams",), ("peeled",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("cashew_consignment"),
        "consignments_by_kernel_grade": q.count("cashew_consignment", "kernel_grade"),
        "carton_count": loads["carton_count"],
        "freight_cents": loads["freight_cents"],
        "cashew_kernel_grading_by_state": checks,
        "cashew_kernel_grading_pass_bp": ratio_bp(passed, passed + failed),
        "peeled_raw_weight_grams": done["raw_weight_grams"],
        "peeled_raw_weight_grams_by_supplier_name": q.group(
            "cashew_raw_nut_lot",
            "supplier_name",
            "raw_weight_grams",
            ("peeled",),
        ),
        "cashew_phytosanitary_certificate_by_certificate_kind": q.count(
            "cashew_phytosanitary_certificate", "certificate_kind"
        ),
    }
