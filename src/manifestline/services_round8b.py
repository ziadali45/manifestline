"""Round-8b services: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import position_head
from manifestline.validation import ratio_bp


def methanol_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one methanol consignment."""
    q = _bound(engine, actor, "methanol_consignment", parent_id)
    test = q.states("methanol_purity_assay")
    lot = q.totals("methanol_shore_tank_lot", ("tank_count", "lot_cents"), ("loaded",))
    warehouse = q.totals("methanol_tank_farm_receipt", ("tank_count",), ("stored", "released"))
    extra = q.totals("methanol_vapour_recovery_record", ("recovered_grams",), ("completed",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "grade_kind", "carriage_kind", "tank_count") | {
        "loaded_tank_count": lot["tank_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "loaded_tank_count_bp": ratio_bp(lot["tank_count"], int(q.row["tank_count"] or 0)),
        "stored_tank_count": warehouse["tank_count"],
        "recovered_vapour_grams": extra["recovered_grams"],
        "purity_assays_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_purity_assays": test.get("failed", 0),
    }


def soda_ash_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one soda ash consignment."""
    q = _bound(engine, actor, "soda_ash_consignment", parent_id)
    test = q.states("soda_ash_assay_certificate")
    lot = q.totals("soda_ash_silo_lot", ("bag_count", "lot_cents"), ("loaded",))
    warehouse = q.totals("soda_ash_warehouse_receipt", ("bag_count",), ("stored", "released"))
    extra = q.totals("soda_ash_bagging_run", ("filled_grams",), ("palletised",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "soda_kind", "pack_kind", "bag_count") | {
        "loaded_bag_count": lot["bag_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "loaded_bag_count_bp": ratio_bp(lot["bag_count"], int(q.row["bag_count"] or 0)),
        "stored_bag_count": warehouse["bag_count"],
        "palletised_filled_grams": extra["filled_grams"],
        "assays_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }


def salt_bulk_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one salt bulk consignment."""
    q = _bound(engine, actor, "salt_bulk_consignment", parent_id)
    test = q.states("salt_purity_assay")
    lot = q.totals("salt_stockpile_lot", ("pile_count", "lot_cents"), ("loaded",))
    warehouse = q.totals("salt_silo_receipt", ("cell_count",), ("stored", "released"))
    extra = q.totals("salt_washing_run", ("washed_grams",), ("dried",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "salt_kind", "grade_kind", "hold_count") | {
        "loaded_pile_count": lot["pile_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "loaded_pile_count_bp": ratio_bp(lot["pile_count"], int(q.row["hold_count"] or 0)),
        "stored_cell_count": warehouse["cell_count"],
        "dried_washed_grams": extra["washed_grams"],
        "purity_assays_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_purity_assays": test.get("failed", 0),
    }


def gypsum_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one gypsum consignment."""
    q = _bound(engine, actor, "gypsum_consignment", parent_id)
    test = q.states("gypsum_purity_assay")
    lot = q.totals("gypsum_quarry_lot", ("wagon_count", "lot_cents"), ("loaded",))
    warehouse = q.totals("gypsum_stockpile_receipt", ("pile_count",), ("stored", "released"))
    extra = q.totals("gypsum_calcining_run", ("stucco_grams",), ("milled",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "gypsum_kind", "end_use_kind", "wagon_count") | {
        "loaded_wagon_count": lot["wagon_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "loaded_wagon_count_bp": ratio_bp(lot["wagon_count"], int(q.row["wagon_count"] or 0)),
        "stored_pile_count": warehouse["pile_count"],
        "milled_stucco_grams": extra["stucco_grams"],
        "purity_assays_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_purity_assays": test.get("failed", 0),
    }


def copper_concentrate_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one copper concentrate consignment."""
    q = _bound(engine, actor, "copper_concentrate_consignment", parent_id)
    test = q.states("copper_concentrate_assay_certificate")
    lot = q.totals("copper_concentrate_stockpile_lot", ("pile_count", "lot_cents"), ("loaded",))
    warehouse = q.totals(
        "copper_concentrate_warehouse_receipt", ("bay_count",), ("stored", "released")
    )
    extra = q.totals("copper_concentrate_blending_run", ("blended_grams",), ("loaded",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "concentrate_kind", "destination_kind", "hold_count") | {
        "loaded_pile_count": lot["pile_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "loaded_pile_count_bp": ratio_bp(lot["pile_count"], int(q.row["hold_count"] or 0)),
        "stored_bay_count": warehouse["bay_count"],
        "loaded_blended_grams": extra["blended_grams"],
        "assays_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }


def manganese_ore_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one manganese ore consignment."""
    q = _bound(engine, actor, "manganese_ore_consignment", parent_id)
    test = q.states("manganese_ore_assay_certificate")
    lot = q.totals("manganese_ore_stockpile_lot", ("pile_count", "lot_cents"), ("loaded",))
    warehouse = q.totals(
        "manganese_ore_port_stockyard_receipt", ("pile_count",), ("stored", "released")
    )
    extra = q.totals("manganese_ore_sintering_run", ("sinter_grams",), ("crushed",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "ore_kind", "grade_class", "hold_count") | {
        "loaded_pile_count": lot["pile_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "loaded_pile_count_bp": ratio_bp(lot["pile_count"], int(q.row["hold_count"] or 0)),
        "stored_pile_count": warehouse["pile_count"],
        "crushed_sinter_grams": extra["sinter_grams"],
        "assays_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_assays": test.get("failed", 0),
    }
