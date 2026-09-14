"""Services SpecialistB: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import processed_position


def methanol_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one methanol consignment."""
    return processed_position(
        _bound(engine, actor, "methanol_consignment", parent_id),
        ("grade_kind", "carriage_kind", "tank_count"),
        "methanol_purity_assay",
        ("methanol_shore_tank_lot", ("tank_count", "lot_cents"), ("loaded",)),
        ("methanol_tank_farm_receipt", "tank_count", ("stored", "released")),
        ("methanol_vapour_recovery_record", "recovered_grams", ("completed",)),
        (
            "loaded_tank_count",
            "loaded_lot_cents",
            "loaded_tank_count_bp",
            "stored_tank_count",
            "recovered_vapour_grams",
            "purity_assays_pass_bp",
            "failed_purity_assays",
        ),
    )


def soda_ash_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one soda ash consignment."""
    return processed_position(
        _bound(engine, actor, "soda_ash_consignment", parent_id),
        ("soda_kind", "pack_kind", "bag_count"),
        "soda_ash_assay_certificate",
        ("soda_ash_silo_lot", ("bag_count", "lot_cents"), ("loaded",)),
        ("soda_ash_warehouse_receipt", "bag_count", ("stored", "released")),
        ("soda_ash_bagging_run", "filled_grams", ("palletised",)),
        (
            "loaded_bag_count",
            "loaded_lot_cents",
            "loaded_bag_count_bp",
            "stored_bag_count",
            "palletised_filled_grams",
            "assays_pass_bp",
            "failed_assays",
        ),
    )


def salt_bulk_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one salt bulk consignment."""
    return processed_position(
        _bound(engine, actor, "salt_bulk_consignment", parent_id),
        ("salt_kind", "grade_kind", "hold_count"),
        "salt_purity_assay",
        ("salt_stockpile_lot", ("pile_count", "lot_cents"), ("loaded",)),
        ("salt_silo_receipt", "cell_count", ("stored", "released")),
        ("salt_washing_run", "washed_grams", ("dried",)),
        (
            "loaded_pile_count",
            "loaded_lot_cents",
            "loaded_pile_count_bp",
            "stored_cell_count",
            "dried_washed_grams",
            "purity_assays_pass_bp",
            "failed_purity_assays",
        ),
    )


def gypsum_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one gypsum consignment."""
    return processed_position(
        _bound(engine, actor, "gypsum_consignment", parent_id),
        ("gypsum_kind", "end_use_kind", "wagon_count"),
        "gypsum_purity_assay",
        ("gypsum_quarry_lot", ("wagon_count", "lot_cents"), ("loaded",)),
        ("gypsum_stockpile_receipt", "pile_count", ("stored", "released")),
        ("gypsum_calcining_run", "stucco_grams", ("milled",)),
        (
            "loaded_wagon_count",
            "loaded_lot_cents",
            "loaded_wagon_count_bp",
            "stored_pile_count",
            "milled_stucco_grams",
            "purity_assays_pass_bp",
            "failed_purity_assays",
        ),
    )


def copper_concentrate_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one copper concentrate consignment."""
    return processed_position(
        _bound(engine, actor, "copper_concentrate_consignment", parent_id),
        ("concentrate_kind", "destination_kind", "hold_count"),
        "copper_concentrate_assay_certificate",
        ("copper_concentrate_stockpile_lot", ("pile_count", "lot_cents"), ("loaded",)),
        ("copper_concentrate_warehouse_receipt", "bay_count", ("stored", "released")),
        ("copper_concentrate_blending_run", "blended_grams", ("loaded",)),
        (
            "loaded_pile_count",
            "loaded_lot_cents",
            "loaded_pile_count_bp",
            "stored_bay_count",
            "loaded_blended_grams",
            "assays_pass_bp",
            "failed_assays",
        ),
    )


def manganese_ore_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one manganese ore consignment."""
    return processed_position(
        _bound(engine, actor, "manganese_ore_consignment", parent_id),
        ("ore_kind", "grade_class", "hold_count"),
        "manganese_ore_assay_certificate",
        ("manganese_ore_stockpile_lot", ("pile_count", "lot_cents"), ("loaded",)),
        ("manganese_ore_port_stockyard_receipt", "pile_count", ("stored", "released")),
        ("manganese_ore_sintering_run", "sinter_grams", ("crushed",)),
        (
            "loaded_pile_count",
            "loaded_lot_cents",
            "loaded_pile_count_bp",
            "stored_pile_count",
            "crushed_sinter_grams",
            "assays_pass_bp",
            "failed_assays",
        ),
    )
