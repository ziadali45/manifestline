"""Round-7 services: cross-record positions for unserved freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import position_head
from manifestline.validation import ratio_bp


def aluminium_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one aluminium consignment."""
    q = _bound(engine, actor, "aluminium_consignment", parent_id)
    insp = q.states("aluminium_coil_inspection")
    bundle = q.totals("aluminium_ingot_bundle", ("ingot_count", "bundle_cents"), ("shipped",))
    warehouse = q.totals("aluminium_warehouse_receipt", ("pallet_count",), ("stored", "released"))
    scrap = q.totals("aluminium_scrap_bale", ("bale_count",), ("shipped",))
    decided = insp.get("passed", 0) + insp.get("failed", 0)
    return position_head(q, "product_form", "alloy_series", "bundle_count") | {
        "shipped_ingots": bundle["ingot_count"],
        "shipped_bundle_cents": bundle["bundle_cents"],
        "stored_pallets": warehouse["pallet_count"],
        "shipped_scrap_bales": scrap["bale_count"],
        "coil_inspection_pass_bp": ratio_bp(insp.get("passed", 0), decided),
        "failed_coil_inspections": insp.get("failed", 0),
    }


def cotton_contract_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one cotton contract."""
    q = _bound(engine, actor, "cotton_contract", parent_id)
    test = q.states("cotton_fibre_test")
    lot = q.totals("cotton_bale_lot", ("bale_count", "lot_cents"), ("shipped",))
    warehouse = q.totals("cotton_warehouse_receipt", ("bale_count",), ("stored", "released"))
    gin = q.totals("cotton_gin_run", ("seed_cotton_grams",), ("completed",))
    return position_head(q, "staple_class", "origin_region", "bale_count") | {
        "shipped_bales": lot["bale_count"],
        "shipped_lot_cents": lot["lot_cents"],
        "stored_bales": warehouse["bale_count"],
        "ginned_seed_cotton_grams": gin["seed_cotton_grams"],
        "shipped_bale_bp": ratio_bp(lot["bale_count"], int(q.row["bale_count"] or 0)),
        "failed_fibre_tests": test.get("failed", 0),
    }


def glass_ceramic_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one glass and ceramic consignment."""
    q = _bound(engine, actor, "glass_ceramic_consignment", parent_id)
    insp = q.states("glass_ceramic_breakage_inspection")
    pack = q.totals("glass_ceramic_crate_pack", ("crate_count", "packing_cents"), ("shipped",))
    kiln = q.totals("glass_ceramic_kiln_batch", ("tile_count",), ("graded",))
    showroom = q.totals(
        "glass_ceramic_showroom_delivery", ("piece_count",), ("delivered", "signed")
    )
    decided = insp.get("passed", 0) + insp.get("failed", 0)
    return position_head(q, "product_family", "fragility", "crate_count") | {
        "shipped_crates": pack["crate_count"],
        "crate_packing_cents": pack["packing_cents"],
        "graded_tiles": kiln["tile_count"],
        "delivered_showroom_pieces": showroom["piece_count"],
        "breakage_inspection_pass_bp": ratio_bp(insp.get("passed", 0), decided),
        "failed_breakage_inspections": insp.get("failed", 0),
    }


def cruise_supply_order_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one cruise ship supply order."""
    q = _bound(engine, actor, "cruise_supply_order", parent_id)
    cold = q.states("cruise_supply_cold_chain_check")
    provision = q.totals(
        "cruise_supply_provision_lot", ("case_count", "lot_cents"), ("loaded", "accepted")
    )
    bonded = q.totals(
        "cruise_supply_bonded_store_issue", ("bottle_count",), ("issued", "reconciled")
    )
    waste = q.totals("cruise_supply_waste_offload", ("waste_grams",), ("offloaded", "certified"))
    decided = cold.get("passed", 0) + cold.get("failed", 0)
    return position_head(q, "supply_category", "service_window", "pallet_count") | {
        "loaded_provision_cases": provision["case_count"],
        "loaded_provision_cents": provision["lot_cents"],
        "issued_bonded_bottles": bonded["bottle_count"],
        "offloaded_waste_grams": waste["waste_grams"],
        "cold_chain_pass_bp": ratio_bp(cold.get("passed", 0), decided),
        "failed_cold_chain_checks": cold.get("failed", 0),
    }


def steel_shipment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one steel shipment."""
    q = _bound(engine, actor, "steel_shipment", parent_id)
    cert = q.states("mill_certificate")
    coil = q.totals("steel_coil", ("weight_grams", "value_cents"), ("loaded", "delivered"))
    bundle = q.totals("steel_bundle", ("piece_count",), ("loaded", "delivered"))
    storage = q.totals("steel_storage_lot", ("bay_count",), ("stored", "overdue"))
    return position_head(q, "product_form", "grade_name", "weight_grams") | {
        "loaded_coil_weight_grams": coil["weight_grams"],
        "loaded_coil_value_cents": coil["value_cents"],
        "loaded_bundle_pieces": bundle["piece_count"],
        "stored_bays": storage["bay_count"],
        "loaded_weight_bp": ratio_bp(coil["weight_grams"], int(q.row["weight_grams"] or 0)),
        "rejected_mill_certificates": cert.get("rejected", 0),
    }


def timber_shipment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one timber shipment."""
    q = _bound(engine, actor, "timber_shipment", parent_id)
    grading = q.states("timber_grading_report")
    yard = q.totals(
        "log_yard_receipt",
        ("received_log_count", "storage_cents"),
        ("received", "stored", "released"),
    )
    kiln = q.totals("kiln_drying_batch", ("duration_hours", "drying_cents"), ("reached_target",))
    scaling = q.totals("log_scaling_record", ("log_count",), ("closed",))
    decided = grading.get("final", 0) + grading.get("disputed", 0)
    return position_head(q, "species", "origin_forest", "log_count") | {
        "received_logs": yard["received_log_count"],
        "yard_storage_cents": yard["storage_cents"],
        "kiln_drying_hours": kiln["duration_hours"],
        "kiln_drying_cents": kiln["drying_cents"],
        "scaled_logs": scaling["log_count"],
        "received_log_bp": ratio_bp(yard["received_log_count"], int(q.row["log_count"] or 0)),
        "grading_final_bp": ratio_bp(grading.get("final", 0), decided),
        "disputed_grading_reports": grading.get("disputed", 0),
    }


def produce_shipment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one fresh produce shipment."""
    q = _bound(engine, actor, "produce_shipment", parent_id)
    grading = q.states("packhouse_grading_record")
    harvest = q.totals("produce_harvest_lot", ("crate_count", "net_grams"), ("shipped",))
    precool = q.totals(
        "produce_precooling_record", ("duration_minutes", "cost_cents"), ("reached_target",)
    )
    dispatch = q.totals(
        "produce_dispatch_note", ("crate_count",), ("dispatched", "arrived", "closed")
    )
    return position_head(q, "commodity", "variety", "freight_cents") | {
        "shipped_harvest_crates": harvest["crate_count"],
        "shipped_harvest_grams": harvest["net_grams"],
        "precooling_minutes": precool["duration_minutes"],
        "precooling_cents": precool["cost_cents"],
        "dispatched_crates": dispatch["crate_count"],
        "dispatched_crate_bp": ratio_bp(dispatch["crate_count"], harvest["crate_count"]),
        "disputed_grading_records": grading.get("disputed", 0),
    }


def wine_shipment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one wine and spirits shipment."""
    q = _bound(engine, actor, "wine_shipment", parent_id)
    temp = q.states("wine_cellar_temperature_check")
    lot = q.totals("wine_case_lot", ("case_count", "bottle_count"), ("dispatched",))
    excise = q.totals("spirits_excise_record", ("duty_cents",), ("approved", "closed"))
    distribution = q.totals("wine_distribution_order", ("case_count",), ("delivered",))
    decided = temp.get("passed", 0) + temp.get("failed", 0)
    return position_head(q, "beverage_type", "case_count", "bottle_count") | {
        "dispatched_cases": lot["case_count"],
        "dispatched_bottles": lot["bottle_count"],
        "approved_excise_duty_cents": excise["duty_cents"],
        "delivered_distribution_cases": distribution["case_count"],
        "dispatched_bottle_bp": ratio_bp(lot["bottle_count"], int(q.row["bottle_count"] or 0)),
        "cellar_temperature_pass_bp": ratio_bp(temp.get("passed", 0), decided),
        "failed_temperature_checks": temp.get("failed", 0),
    }
