"""Analytics Round7D: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import health_spec
from manifestline.engine import Engine


def solar_panel_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Solar panel consignments by module kind, flash tests and pallet lots."""
    return health_spec(
        _Scope(engine, actor),
        ("solar_panel_consignment", "module_kind", "module_count", "consignments"),
        ("solar_panel_flash_test", "flash_tests_by_state", "flash_tests_pass_bp"),
        ("solar_panel_pallet_lot", "lot_weight_grams", ("shipped",), "shipped_lot_weight_grams"),
        (
            "solar_mounting_structure_bundle",
            "structure_kind",
            "bundle_weight_grams",
            ("despatched", "delivered"),
            "despatched_bundle_grams_by_structure",
        ),
        ("solar_panel_consignment", "module_kind", "consignments_by_module_kind"),
    )


def spice_trade_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Spice consignments by spice kind, residue tests and sterilisation runs."""
    return health_spec(
        _Scope(engine, actor),
        ("spice_consignment", "spice_kind", "bag_count", "consignments"),
        ("spice_residue_test", "residue_tests_by_state", "residue_tests_pass_bp"),
        ("spice_bag_lot", "lot_weight_grams", ("shipped",), "shipped_lot_weight_grams"),
        (
            "spice_steam_sterilisation_run",
            "plant_name",
            "batch_grams",
            ("passed",),
            "passed_batch_grams_by_plant",
        ),
        ("spice_consignment", "spice_kind", "consignments_by_spice_kind"),
    )


def tobacco_leaf_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Tobacco leaf consignments by leaf kind, moisture tests and auction lots."""
    return health_spec(
        _Scope(engine, actor),
        ("tobacco_leaf_consignment", "leaf_kind", "case_count", "consignments"),
        ("tobacco_leaf_moisture_test", "moisture_tests_by_state", "moisture_tests_pass_bp"),
        ("tobacco_leaf_case_pack", "pack_weight_grams", ("shipped",), "shipped_pack_weight_grams"),
        (
            "tobacco_leaf_auction_lot",
            "auction_floor",
            "lot_weight_grams",
            ("sold", "settled"),
            "sold_lot_grams_by_floor",
        ),
        ("tobacco_leaf_fumigation_treatment", "fumigant", "fumigation_treatments_by_fumigant"),
    )


def wool_trade_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Wool consignments by wool kind, core tests and auction lots."""
    return health_spec(
        _Scope(engine, actor),
        ("wool_consignment", "wool_kind", "bale_count", "consignments"),
        (
            "wool_core_test_certificate",
            "core_test_certificates_by_state",
            "core_test_certificates_pass_bp",
        ),
        ("wool_bale_lot", "lot_weight_grams", ("shipped",), "shipped_lot_weight_grams"),
        (
            "wool_auction_lot",
            "sale_centre",
            "lot_weight_grams",
            ("sold", "settled"),
            "sold_lot_grams_by_sale_centre",
        ),
        ("wool_mulesing_declaration", "status_kind", "mulesing_declarations_by_status"),
    )
