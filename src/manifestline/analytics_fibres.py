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


def sesame_seed_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Sesame seed logistics consignments by seed kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals("sesame_consignment", ("bag_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("sesame_purity_assay")
    done = q.totals("sesame_harvest_lot", ("seed_grams",), ("accepted",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("sesame_consignment"),
        "consignments_by_seed_kind": q.count("sesame_consignment", "seed_kind"),
        "bag_count": loads["bag_count"],
        "freight_cents": loads["freight_cents"],
        "sesame_purity_assay_by_state": checks,
        "sesame_purity_assay_pass_bp": ratio_bp(passed, passed + failed),
        "accepted_seed_grams": done["seed_grams"],
        "accepted_seed_grams_by_farm_name": q.group(
            "sesame_harvest_lot",
            "farm_name",
            "seed_grams",
            ("accepted",),
        ),
        "sesame_export_declaration_by_filing_kind": q.count(
            "sesame_export_declaration", "filing_kind"
        ),
    }
