"""Round-7b services: cross-record positions for the new specialist areas."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import position_head
from manifestline.validation import ratio_bp


def leather_hide_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one leather hide consignment."""
    q = _bound(engine, actor, "leather_hide_consignment", parent_id)
    grading = q.states("leather_hide_grading_inspection")
    lot = q.totals("leather_hide_pallet_lot", ("hide_count", "lot_cents"), ("shipped",))
    warehouse = q.totals("leather_warehouse_receipt", ("pallet_count",), ("stored", "released"))
    drum = q.totals("leather_wet_blue_drum_batch", ("hide_count",), ("graded",))
    decided = grading.get("passed", 0) + grading.get("failed", 0)
    return position_head(q, "hide_kind", "process_stage", "pallet_count") | {
        "shipped_hides": lot["hide_count"],
        "shipped_lot_cents": lot["lot_cents"],
        "stored_pallets": warehouse["pallet_count"],
        "stored_pallet_bp": ratio_bp(warehouse["pallet_count"], int(q.row["pallet_count"] or 0)),
        "graded_wet_blue_hides": drum["hide_count"],
        "grading_pass_bp": ratio_bp(grading.get("passed", 0), decided),
        "failed_grading_inspections": grading.get("failed", 0),
    }


def natural_rubber_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one natural rubber consignment."""
    q = _bound(engine, actor, "natural_rubber_consignment", parent_id)
    test = q.states("natural_rubber_dirt_content_test")
    lot = q.totals("natural_rubber_bale_lot", ("bale_count", "lot_cents"), ("shipped",))
    warehouse = q.totals(
        "natural_rubber_warehouse_receipt", ("pallet_count",), ("stored", "released")
    )
    latex = q.totals("natural_rubber_latex_tank_loading", ("loaded_grams",), ("sealed",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "rubber_grade", "pack_form", "bale_count") | {
        "shipped_bales": lot["bale_count"],
        "shipped_lot_cents": lot["lot_cents"],
        "shipped_bale_bp": ratio_bp(lot["bale_count"], int(q.row["bale_count"] or 0)),
        "stored_pallets": warehouse["pallet_count"],
        "sealed_latex_grams": latex["loaded_grams"],
        "dirt_test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_dirt_tests": test.get("failed", 0),
    }


def ship_recycling_project_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one ship recycling project."""
    q = _bound(engine, actor, "ship_recycling_project", parent_id)
    inventory = q.states("ship_recycling_inventory")
    steel = q.totals("ship_recycling_steel_lot", ("lot_weight_grams", "lot_cents"), ("shipped",))
    waste = q.totals(
        "ship_recycling_waste_disposal", ("waste_grams", "disposal_cents"), ("certified",)
    )
    resale = q.totals("ship_recycling_equipment_resale", ("resale_cents",), ("sold",))
    decided = inventory.get("passed", 0) + inventory.get("failed", 0)
    return position_head(q, "vessel_kind", "yard_name", "lightweight_grams") | {
        "shipped_steel_grams": steel["lot_weight_grams"],
        "shipped_steel_cents": steel["lot_cents"],
        "recovered_steel_bp": ratio_bp(
            steel["lot_weight_grams"], int(q.row["lightweight_grams"] or 0)
        ),
        "certified_waste_grams": waste["waste_grams"],
        "waste_disposal_cents": waste["disposal_cents"],
        "equipment_resale_cents": resale["resale_cents"],
        "inventory_pass_bp": ratio_bp(inventory.get("passed", 0), decided),
        "failed_inventories": inventory.get("failed", 0),
    }


def emissions_voyage_account_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one shipping emissions voyage account."""
    q = _bound(engine, actor, "emissions_voyage_account", parent_id)
    surcharge = q.states("emissions_surcharge_invoice")
    purchase = q.totals(
        "emissions_allowance_purchase", ("allowance_count", "purchase_cents"), ("settled",)
    )
    report = q.totals("emissions_monitoring_report", ("co2_grams",), ("passed",))
    surrender = q.totals(
        "emissions_allowance_surrender", ("allowance_count", "shortfall_count"), ("accepted",)
    )
    return position_head(q, "scheme", "vessel_name", "voyage_count") | {
        "settled_allowances": purchase["allowance_count"],
        "allowance_purchase_cents": purchase["purchase_cents"],
        "verified_co2_grams": report["co2_grams"],
        "surrendered_allowances": surrender["allowance_count"],
        "surrender_shortfall": surrender["shortfall_count"],
        "surrendered_bp": ratio_bp(surrender["allowance_count"], purchase["allowance_count"]),
        "overdue_surcharge_invoices": surcharge.get("overdue", 0),
    }


def solar_panel_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one solar panel consignment."""
    q = _bound(engine, actor, "solar_panel_consignment", parent_id)
    inspection = q.states("solar_panel_microcrack_inspection")
    lot = q.totals("solar_panel_pallet_lot", ("module_count", "lot_cents"), ("shipped",))
    warehouse = q.totals("solar_panel_warehouse_receipt", ("pallet_count",), ("stored", "released"))
    warranty = q.totals("solar_panel_warranty_registration", ("serial_count",), ("confirmed",))
    decided = inspection.get("passed", 0) + inspection.get("failed", 0)
    return position_head(q, "module_kind", "pallet_count", "module_count") | {
        "shipped_modules": lot["module_count"],
        "shipped_lot_cents": lot["lot_cents"],
        "shipped_module_bp": ratio_bp(lot["module_count"], int(q.row["module_count"] or 0)),
        "stored_pallets": warehouse["pallet_count"],
        "confirmed_warranty_serials": warranty["serial_count"],
        "microcrack_pass_bp": ratio_bp(inspection.get("passed", 0), decided),
        "failed_microcrack_inspections": inspection.get("failed", 0),
    }


def spice_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one spice consignment."""
    q = _bound(engine, actor, "spice_consignment", parent_id)
    test = q.states("spice_residue_test")
    lot = q.totals("spice_bag_lot", ("bag_count", "lot_cents"), ("shipped",))
    warehouse = q.totals("spice_warehouse_receipt", ("pallet_count",), ("stored", "released"))
    auction = q.totals("spice_auction_lot", ("hammer_cents",), ("settled",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "spice_kind", "pack_form", "bag_count") | {
        "shipped_bags": lot["bag_count"],
        "shipped_lot_cents": lot["lot_cents"],
        "shipped_bag_bp": ratio_bp(lot["bag_count"], int(q.row["bag_count"] or 0)),
        "stored_pallets": warehouse["pallet_count"],
        "auction_hammer_cents": auction["hammer_cents"],
        "residue_test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_residue_tests": test.get("failed", 0),
    }


def tobacco_leaf_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one tobacco leaf consignment."""
    q = _bound(engine, actor, "tobacco_leaf_consignment", parent_id)
    test = q.states("tobacco_leaf_moisture_test")
    pack = q.totals("tobacco_leaf_case_pack", ("case_count", "packing_cents"), ("shipped",))
    warehouse = q.totals(
        "tobacco_leaf_bonded_warehouse_receipt", ("case_count",), ("stored", "released")
    )
    excise = q.totals("tobacco_leaf_excise_movement", ("movement_cents",), ("discharged",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "leaf_kind", "pack_form", "case_count") | {
        "shipped_cases": pack["case_count"],
        "case_packing_cents": pack["packing_cents"],
        "shipped_case_bp": ratio_bp(pack["case_count"], int(q.row["case_count"] or 0)),
        "bonded_stored_cases": warehouse["case_count"],
        "discharged_excise_cents": excise["movement_cents"],
        "moisture_test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_moisture_tests": test.get("failed", 0),
    }


def wool_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one wool consignment."""
    q = _bound(engine, actor, "wool_consignment", parent_id)
    test = q.states("wool_core_test_certificate")
    lot = q.totals("wool_bale_lot", ("bale_count", "lot_cents"), ("shipped",))
    warehouse = q.totals("wool_warehouse_receipt", ("bale_count",), ("stored", "released"))
    scouring = q.totals("wool_scouring_run", ("clean_grams",), ("baled",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "wool_kind", "micron_class", "bale_count") | {
        "shipped_bales": lot["bale_count"],
        "shipped_lot_cents": lot["lot_cents"],
        "shipped_bale_bp": ratio_bp(lot["bale_count"], int(q.row["bale_count"] or 0)),
        "stored_bales": warehouse["bale_count"],
        "scoured_clean_grams": scouring["clean_grams"],
        "core_test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_core_tests": test.get("failed", 0),
    }
