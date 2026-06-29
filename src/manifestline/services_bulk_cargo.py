"""Bulk Cargo services: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound


def iron_ore_export_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one consignment in this area."""
    q = _bound(engine, actor, "iron_ore_export_consignment", parent_id)
    test = q.states("iron_ore_export_grade_assay")
    lot = q.totals("iron_ore_export_mine_lot", ("wagon_count", "ore_cents"), ("accepted",))
    warehouse = q.totals(
        "iron_ore_export_stockyard_receipt", ("wagon_count",), ("stored", "released")
    )
    packed = q.totals(
        "iron_ore_export_wagon_loading_order", ("wagon_count", "loaded_ore_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "ore_kind", "load_kind", "wagon_count") | {
        "accepted_wagons": lot["wagon_count"],
        "accepted_ore_cents": lot["ore_cents"],
        "despatched_wagons": packed["wagon_count"],
        "despatched_loaded_ore_grams": packed["loaded_ore_grams"],
        "despatched_wagons_bp": ratio_bp(packed["wagon_count"], int(q.row["wagon_count"] or 0)),
        "stored_wagons": warehouse["wagon_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def bauxite_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one consignment in this area."""
    q = _bound(engine, actor, "bauxite_consignment", parent_id)
    test = q.states("bauxite_alumina_assay")
    lot = q.totals("bauxite_mine_lot", ("barge_count", "ore_cents"), ("accepted",))
    warehouse = q.totals("bauxite_port_receipt", ("barge_count",), ("stored", "released"))
    packed = q.totals(
        "bauxite_barge_loading_order", ("barge_count", "loaded_ore_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "ore_kind", "load_kind", "barge_count") | {
        "accepted_barges": lot["barge_count"],
        "accepted_ore_cents": lot["ore_cents"],
        "despatched_barges": packed["barge_count"],
        "despatched_loaded_ore_grams": packed["loaded_ore_grams"],
        "despatched_barges_bp": ratio_bp(packed["barge_count"], int(q.row["barge_count"] or 0)),
        "stored_barges": warehouse["barge_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def alumina_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one alumina logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "alumina_consignment", parent_id),
        ("grade_kind", "pack_kind", "bag_count"),
        "alumina_purity_assay",
        ("alumina_refinery_lot", ("bag_count", "lot_cents"), ("accepted",)),
        ("alumina_silo_receipt", "bag_count", ("stored", "released")),
        ("alumina_bagging_order", ("bag_count", "packed_alumina_grams"), ("despatched",)),
    )


def urea_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one urea logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "urea_consignment", parent_id),
        ("grade_kind", "pack_kind", "pallet_count"),
        "urea_nitrogen_assay",
        ("urea_plant_lot", ("pallet_count", "lot_cents"), ("accepted",)),
        ("urea_warehouse_receipt", "pallet_count", ("stored", "released")),
        ("urea_palletising_order", ("pallet_count", "packed_urea_grams"), ("despatched",)),
    )


def sulphur_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one sulphur logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "sulphur_consignment", parent_id),
        ("form_kind", "pack_kind", "hopper_count"),
        "sulphur_purity_assay",
        ("sulphur_recovery_lot", ("hopper_count", "lot_cents"), ("accepted",)),
        ("sulphur_yard_receipt", "hopper_count", ("stored", "released")),
        ("sulphur_hopper_loading_order", ("hopper_count", "loaded_sulphur_grams"), ("despatched",)),
    )


def bitumen_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one bitumen logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "bitumen_consignment", parent_id),
        ("grade_kind", "pack_kind", "drum_count"),
        "bitumen_penetration_assay",
        ("bitumen_refinery_lot", ("drum_count", "lot_cents"), ("accepted",)),
        ("bitumen_tank_receipt", "drum_count", ("stored", "released")),
        ("bitumen_drum_filling_order", ("drum_count", "packed_bitumen_grams"), ("despatched",)),
    )


def ethanol_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one ethanol logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "ethanol_consignment", parent_id),
        ("grade_kind", "pack_kind", "tank_count"),
        "ethanol_purity_assay",
        ("ethanol_distillery_lot", ("tank_count", "lot_cents"), ("accepted",)),
        ("ethanol_tank_farm_receipt", "tank_count", ("stored", "released")),
        ("ethanol_tank_loading_order", ("tank_count", "loaded_ethanol_grams"), ("despatched",)),
    )
