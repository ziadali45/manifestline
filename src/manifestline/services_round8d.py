"""Round-8d services: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import position_head
from manifestline.validation import ratio_bp


def cashew_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one cashew consignment."""
    q = _bound(engine, actor, "cashew_consignment", parent_id)
    test = q.states("cashew_kernel_grading")
    lot = q.totals("cashew_raw_nut_lot", ("bag_count", "lot_cents"), ("peeled",))
    warehouse = q.totals("cashew_warehouse_receipt", ("carton_count",), ("stored", "released"))
    packed = q.totals("cashew_vacuum_packing_run", ("carton_count", "packed_grams"), ("cartoned",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "kernel_grade", "process_kind", "carton_count") | {
        "peeled_bags": lot["bag_count"],
        "peeled_lot_cents": lot["lot_cents"],
        "cartoned_cartons": packed["carton_count"],
        "cartoned_packed_grams": packed["packed_grams"],
        "cartoned_cartons_bp": ratio_bp(packed["carton_count"], int(q.row["carton_count"] or 0)),
        "stored_cartons": warehouse["carton_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def pistachio_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one pistachio consignment."""
    q = _bound(engine, actor, "pistachio_consignment", parent_id)
    test = q.states("pistachio_aflatoxin_assay")
    lot = q.totals("pistachio_harvest_lot", ("bin_count", "lot_cents"), ("sorted",))
    warehouse = q.totals("pistachio_cold_store_receipt", ("pallet_count",), ("chilled", "released"))
    packed = q.totals(
        "pistachio_retail_packing_order", ("pack_count", "packed_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "variety_kind", "format_kind", "pack_count") | {
        "sorted_bins": lot["bin_count"],
        "sorted_lot_cents": lot["lot_cents"],
        "despatched_packs": packed["pack_count"],
        "despatched_packed_grams": packed["packed_grams"],
        "despatched_packs_bp": ratio_bp(packed["pack_count"], int(q.row["pack_count"] or 0)),
        "stored_pallets": warehouse["pallet_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def olive_oil_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one olive oil consignment."""
    q = _bound(engine, actor, "olive_oil_consignment", parent_id)
    test = q.states("olive_oil_acidity_assay")
    lot = q.totals("olive_pressing_batch", ("oil_grams", "pressing_cents"), ("settled",))
    warehouse = q.totals("olive_oil_tank_storage", ("tank_count",), ("stored", "drawn"))
    packed = q.totals("olive_oil_bottling_run", ("bottle_count", "filled_grams"), ("labelled",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "oil_grade", "harvest_kind", "bottle_count") | {
        "settled_oil_grams": lot["oil_grams"],
        "settled_lot_cents": lot["pressing_cents"],
        "labelled_bottles": packed["bottle_count"],
        "labelled_filled_grams": packed["filled_grams"],
        "labelled_bottles_bp": ratio_bp(packed["bottle_count"], int(q.row["bottle_count"] or 0)),
        "stored_tanks": warehouse["tank_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def honey_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one honey consignment."""
    q = _bound(engine, actor, "honey_consignment", parent_id)
    test = q.states("honey_moisture_assay")
    lot = q.totals("honey_harvest_lot", ("frame_count", "lot_cents"), ("settled",))
    warehouse = q.totals("honey_warehouse_receipt", ("pallet_count",), ("stored", "released"))
    packed = q.totals("honey_drum_filling_run", ("drum_count", "filled_grams"), ("labelled",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "honey_kind", "format_kind", "drum_count") | {
        "settled_frames": lot["frame_count"],
        "settled_lot_cents": lot["lot_cents"],
        "labelled_drums": packed["drum_count"],
        "labelled_filled_grams": packed["filled_grams"],
        "labelled_drums_bp": ratio_bp(packed["drum_count"], int(q.row["drum_count"] or 0)),
        "stored_pallets": warehouse["pallet_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def cork_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one cork consignment."""
    q = _bound(engine, actor, "cork_consignment", parent_id)
    test = q.states("cork_tca_screening_certificate")
    lot = q.totals("cork_bark_harvest_lot", ("plank_count", "lot_cents"), ("graded",))
    warehouse = q.totals("cork_warehouse_receipt", ("bale_count",), ("stored", "released"))
    packed = q.totals("cork_bale_pressing_order", ("bale_count", "pressed_grams"), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "cork_kind", "grade_kind", "bale_count") | {
        "graded_planks": lot["plank_count"],
        "graded_lot_cents": lot["lot_cents"],
        "despatched_bales": packed["bale_count"],
        "despatched_pressed_grams": packed["pressed_grams"],
        "despatched_bales_bp": ratio_bp(packed["bale_count"], int(q.row["bale_count"] or 0)),
        "stored_bales": warehouse["bale_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def jute_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one jute consignment."""
    q = _bound(engine, actor, "jute_consignment", parent_id)
    test = q.states("jute_moisture_assay")
    lot = q.totals("jute_fibre_lot", ("bale_count", "lot_cents"), ("spun",))
    warehouse = q.totals("jute_warehouse_receipt", ("bale_count",), ("stored", "released"))
    packed = q.totals("jute_baling_order", ("bale_count", "baled_grams"), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "fibre_kind", "product_kind", "bale_count") | {
        "spun_bales": lot["bale_count"],
        "spun_lot_cents": lot["lot_cents"],
        "despatched_bales": packed["bale_count"],
        "despatched_baled_grams": packed["baled_grams"],
        "despatched_bales_bp": ratio_bp(packed["bale_count"], int(q.row["bale_count"] or 0)),
        "stored_bales": warehouse["bale_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }
