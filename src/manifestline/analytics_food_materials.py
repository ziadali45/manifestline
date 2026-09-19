"""Analytics SpecialistB: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import health_spec
from manifestline.engine import Engine


def frozen_meat_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Frozen meat consignments by meat kind, excursions and cold stores."""
    return health_spec(
        _Scope(engine, actor),
        ("frozen_meat_consignment", "meat_kind", "carton_count", "consignments"),
        (
            "frozen_meat_temperature_excursion",
            "temperature_excursions_by_state",
            "temperature_excursions_pass_bp",
        ),
        ("frozen_meat_carton_lot", "lot_weight_grams", ("shipped",), "shipped_lot_weight_grams"),
        (
            "frozen_meat_cold_store_receipt",
            "cold_store_name",
            "stored_weight_grams",
            ("stored", "released"),
            "stored_grams_by_cold_store",
        ),
        ("frozen_meat_quota_licence", "quota_kind", "quota_licences_by_kind"),
    )


def general_average_adjustment_health(engine: Engine, actor: str) -> dict[str, Any]:
    """General average cases by casualty kind, expenditure and salvage awards."""
    return health_spec(
        _Scope(engine, actor),
        ("general_average_case", "casualty_kind", "bill_count", "cases"),
        (
            "general_average_expenditure",
            "expenditure_claims_by_state",
            "expenditure_claims_pass_bp",
        ),
        (
            "general_average_contribution",
            "contribution_cents",
            ("paid",),
            "paid_contribution_cents",
        ),
        (
            "general_average_salvage_award",
            "salvor_name",
            "award_cents",
            ("awarded", "paid"),
            "award_cents_by_salvor",
        ),
        ("general_average_case", "casualty_kind", "cases_by_casualty_kind"),
    )


def granite_marble_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Stone consignments by stone kind, slab inspections and quarry lots."""
    return health_spec(
        _Scope(engine, actor),
        ("stone_consignment", "stone_kind", "crate_count", "consignments"),
        ("stone_slab_inspection", "slab_inspections_by_state", "slab_inspections_pass_bp"),
        ("stone_slab_crate", "crate_weight_grams", ("shipped",), "shipped_crate_weight_grams"),
        (
            "stone_block_quarry_lot",
            "quarry_name",
            "lot_weight_grams",
            ("shipped",),
            "shipped_lot_grams_by_quarry",
        ),
        ("stone_resin_treatment_batch", "resin_kind", "resin_batches_by_resin_kind"),
    )


def leather_hide_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Leather hide consignments by hide kind, grading and tannery batches."""
    return health_spec(
        _Scope(engine, actor),
        ("leather_hide_consignment", "hide_kind", "pallet_count", "consignments"),
        (
            "leather_hide_grading_inspection",
            "grading_inspections_by_state",
            "grading_inspections_pass_bp",
        ),
        ("leather_hide_pallet_lot", "lot_weight_grams", ("shipped",), "shipped_lot_weight_grams"),
        (
            "leather_wet_blue_drum_batch",
            "tannery_name",
            "tanning_cents",
            ("graded",),
            "graded_tanning_cents_by_tannery",
        ),
        ("leather_hide_consignment", "process_stage", "consignments_by_process_stage"),
    )
