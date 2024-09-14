"""Health analytics for round-7 freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def frozen_meat_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Frozen meat consignments by meat kind, excursions and cold stores."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "frozen_meat_consignment", ("carton_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("frozen_meat_temperature_excursion")
    done = q.totals("frozen_meat_carton_lot", ("lot_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("frozen_meat_consignment"),
        "consignments_by_meat_kind": q.count("frozen_meat_consignment", "meat_kind"),
        "carton_count": loads["carton_count"],
        "freight_cents": loads["freight_cents"],
        "temperature_excursions_by_state": checks,
        "temperature_excursions_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_lot_weight_grams": done["lot_weight_grams"],
        "stored_grams_by_cold_store": q.group(
            "frozen_meat_cold_store_receipt",
            "cold_store_name",
            "stored_weight_grams",
            ("stored", "released"),
        ),
        "quota_licences_by_kind": q.count("frozen_meat_quota_licence", "quota_kind"),
    }


def general_average_adjustment_health(engine: Engine, actor: str) -> dict[str, Any]:
    """General average cases by casualty kind, expenditure and salvage awards."""
    q = _Scope(engine, actor)
    loads = q.totals("general_average_case", ("bill_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("general_average_expenditure")
    done = q.totals("general_average_contribution", ("contribution_cents",), ("paid",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "cases_by_state": q.count("general_average_case"),
        "cases_by_casualty_kind": q.count("general_average_case", "casualty_kind"),
        "bill_count": loads["bill_count"],
        "freight_cents": loads["freight_cents"],
        "expenditure_claims_by_state": checks,
        "expenditure_claims_pass_bp": ratio_bp(passed, passed + failed),
        "paid_contribution_cents": done["contribution_cents"],
        "award_cents_by_salvor": q.group(
            "general_average_salvage_award",
            "salvor_name",
            "award_cents",
            ("awarded", "paid"),
        ),
        "bonds_by_bond_kind": q.count("general_average_bond", "bond_kind"),
    }


def granite_marble_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Stone consignments by stone kind, slab inspections and quarry lots."""
    q = _Scope(engine, actor)
    loads = q.totals("stone_consignment", ("crate_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("stone_slab_inspection")
    done = q.totals("stone_slab_crate", ("crate_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("stone_consignment"),
        "consignments_by_stone_kind": q.count("stone_consignment", "stone_kind"),
        "crate_count": loads["crate_count"],
        "freight_cents": loads["freight_cents"],
        "slab_inspections_by_state": checks,
        "slab_inspections_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_crate_weight_grams": done["crate_weight_grams"],
        "shipped_lot_grams_by_quarry": q.group(
            "stone_block_quarry_lot",
            "quarry_name",
            "lot_weight_grams",
            ("shipped",),
        ),
        "resin_batches_by_resin_kind": q.count("stone_resin_treatment_batch", "resin_kind"),
    }


def leather_hide_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Leather hide consignments by hide kind, grading and tannery batches."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "leather_hide_consignment", ("pallet_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("leather_hide_grading_inspection")
    done = q.totals("leather_hide_pallet_lot", ("lot_weight_grams",), ("shipped",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("leather_hide_consignment"),
        "consignments_by_hide_kind": q.count("leather_hide_consignment", "hide_kind"),
        "pallet_count": loads["pallet_count"],
        "freight_cents": loads["freight_cents"],
        "grading_inspections_by_state": checks,
        "grading_inspections_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_lot_weight_grams": done["lot_weight_grams"],
        "graded_tanning_cents_by_tannery": q.group(
            "leather_wet_blue_drum_batch",
            "tannery_name",
            "tanning_cents",
            ("graded",),
        ),
        "consignments_by_process_stage": q.count("leather_hide_consignment", "process_stage"),
    }
