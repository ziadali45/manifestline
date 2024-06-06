"""Round-6b services: cross-record positions for new freight areas (b4-b6)."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.validation import ratio_bp


def beverage_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one beverage consignment."""
    q = _bound(engine, actor, "beverage_consignment", parent_id)
    bottle = q.states("beverage_bottle_inspection")
    keg = q.totals("beverage_keg_pool", ("keg_count", "deposit_cents"), ("dispatched", "returned"))
    route = q.totals(
        "beverage_route_delivery", ("crate_count",), ("delivered", "signed", "invoiced")
    )
    excise = q.totals("beverage_excise_stamp_batch", ("stamp_count",), ("applied", "verified"))
    decided = bottle.get("passed", 0) + bottle.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "beverage_kind": q.row["beverage_kind"],
        "channel": q.row["channel"],
        "case_count": q.row["case_count"],
        "dispatched_kegs": keg["keg_count"],
        "keg_deposit_cents": keg["deposit_cents"],
        "delivered_crates": route["crate_count"],
        "applied_excise_stamps": excise["stamp_count"],
        "bottle_inspection_pass_bp": ratio_bp(bottle.get("passed", 0), decided),
        "failed_bottle_inspections": bottle.get("failed", 0),
    }


def cosmetics_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one cosmetics consignment."""
    q = _bound(engine, actor, "cosmetics_consignment", parent_id)
    expiry = q.states("cosmetics_expiry_check")
    sample = q.totals(
        "cosmetics_sample_kit", ("kit_count", "sample_count"), ("shipped", "delivered")
    )
    label = q.totals("cosmetics_label_compliance", ("label_count",), ("approved",))
    returns = q.totals(
        "cosmetics_return_inspection", ("returned_count",), ("restocked", "credited")
    )
    decided = expiry.get("passed", 0) + expiry.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "product_family": q.row["product_family"],
        "temperature_class": q.row["temperature_class"],
        "carton_count": q.row["carton_count"],
        "shipped_sample_kits": sample["kit_count"],
        "shipped_samples": sample["sample_count"],
        "approved_labels": label["label_count"],
        "restocked_returns": returns["returned_count"],
        "expiry_check_pass_bp": ratio_bp(expiry.get("passed", 0), decided),
        "failed_expiry_checks": expiry.get("failed", 0),
    }


def footwear_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one footwear consignment."""
    q = _bound(engine, actor, "footwear_consignment", parent_id)
    qc = q.states("footwear_carton_qc")
    alloc = q.totals(
        "footwear_store_allocation",
        ("allocated_pair_count", "allocation_cents"),
        ("shipped", "delivered"),
    )
    pairing = q.totals("footwear_pairing_check", ("checked_pair_count",), ("matched", "corrected"))
    returns = q.totals(
        "footwear_return_grading", ("returned_pair_count",), ("resalable", "refurbished")
    )
    return {
        "reference": q.row["reference"],
        "footwear_kind": q.row["footwear_kind"],
        "season": q.row["season"],
        "pair_count": q.row["pair_count"],
        "allocated_pairs": alloc["allocated_pair_count"],
        "store_allocation_cents": alloc["allocation_cents"],
        "checked_pairs": pairing["checked_pair_count"],
        "resalable_returned_pairs": returns["returned_pair_count"],
        "allocation_bp": ratio_bp(alloc["allocated_pair_count"], int(q.row["pair_count"] or 0)),
        "failed_carton_qc": qc.get("failed", 0),
    }


def rail_wagon_lease_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one rail wagon lease."""
    q = _bound(engine, actor, "rail_wagon_lease", parent_id)
    insp = q.states("rail_wagon_inspection")
    maint = q.totals(
        "rail_wagon_maintenance_job", ("parts_count", "maintenance_cents"), ("completed",)
    )
    invoice = q.totals("rail_wagon_hire_invoice", ("hire_day_count",), ("paid",))
    damage = q.totals("rail_wagon_damage_report", ("damage_count",), ("charged", "repaired"))
    decided = insp.get("passed", 0) + insp.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "wagon_kind": q.row["wagon_kind"],
        "lease_term": q.row["lease_term"],
        "wagon_count": q.row["wagon_count"],
        "completed_maintenance_parts": maint["parts_count"],
        "maintenance_cents": maint["maintenance_cents"],
        "paid_hire_days": invoice["hire_day_count"],
        "charged_damage_items": damage["damage_count"],
        "wagon_inspection_pass_bp": ratio_bp(insp.get("passed", 0), decided),
        "failed_wagon_inspections": insp.get("failed", 0),
    }


def chassis_pool_agreement_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one chassis pool agreement."""
    q = _bound(engine, actor, "chassis_pool_agreement", parent_id)
    unit = q.states("chassis_pool_unit")
    dispatch = q.totals(
        "chassis_pool_dispatch", ("trip_count", "dispatch_cents"), ("returned", "billed")
    )
    repair = q.totals("chassis_pool_repair", ("part_count",), ("completed",))
    billing = q.totals("chassis_pool_billing", ("rental_day_count",), ("paid",))
    return {
        "reference": q.row["reference"],
        "pool_model": q.row["pool_model"],
        "region": q.row["region"],
        "chassis_count": q.row["chassis_count"],
        "billed_trips": dispatch["trip_count"],
        "dispatch_cents": dispatch["dispatch_cents"],
        "completed_repair_parts": repair["part_count"],
        "paid_rental_days": billing["rental_day_count"],
        "available_unit_bp": ratio_bp(unit.get("available", 0), sum(unit.values())),
        "retired_units": unit.get("retired", 0),
    }


def drydock_booking_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one drydock booking."""
    q = _bound(engine, actor, "drydock_booking", parent_id)
    hull = q.states("drydock_hull_survey")
    block = q.totals(
        "drydock_blocking_plan", ("block_count", "blocking_cents"), ("checked", "adjusted")
    )
    coating = q.totals("drydock_coating_run", ("panel_count",), ("coated", "cured"))
    scaffold = q.totals("drydock_scaffold_permit", ("bay_count",), ("issued",))
    decided = hull.get("passed", 0) + hull.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "vessel_kind": q.row["vessel_kind"],
        "dock_kind": q.row["dock_kind"],
        "displacement_grams": q.row["displacement_grams"],
        "checked_blocks": block["block_count"],
        "blocking_cents": block["blocking_cents"],
        "coated_panels": coating["panel_count"],
        "issued_scaffold_bays": scaffold["bay_count"],
        "hull_survey_pass_bp": ratio_bp(hull.get("passed", 0), decided),
        "failed_hull_surveys": hull.get("failed", 0),
    }


def inland_depot_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one inland depot consignment."""
    q = _bound(engine, actor, "inland_depot_consignment", parent_id)
    customs = q.states("inland_depot_customs_hold")
    gate = q.totals("inland_depot_gate_move", ("slot_count", "gate_cents"), ("checked_out",))
    yard = q.totals("inland_depot_yard_slot", ("capacity_count",), ("occupied",))
    lift = q.totals("inland_depot_lift", ("lift_count",), ("completed",))
    decided = customs.get("cleared", 0) + customs.get("seized", 0)
    return {
        "reference": q.row["reference"],
        "container_kind": q.row["container_kind"],
        "transport_mode": q.row["transport_mode"],
        "container_count": q.row["container_count"],
        "checked_out_gate_slots": gate["slot_count"],
        "gate_cents": gate["gate_cents"],
        "occupied_yard_capacity": yard["capacity_count"],
        "completed_lifts": lift["lift_count"],
        "customs_clearance_bp": ratio_bp(customs.get("cleared", 0), decided),
        "seized_customs_holds": customs.get("seized", 0),
    }


def vessel_charter_fixture_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one vessel charter fixture."""
    q = _bound(engine, actor, "vessel_charter_fixture", parent_id)
    bunker = q.states("vessel_charter_bunker_survey")
    hire = q.totals(
        "vessel_charter_hire_statement", ("hire_day_count", "hire_cents"), ("paid", "settled")
    )
    offhire = q.totals("vessel_charter_offhire_event", ("lost_day_count",), ("agreed", "credited"))
    commission = q.totals("vessel_charter_commission", ("invoice_count",), ("paid",))
    decided = bunker.get("agreed", 0) + bunker.get("disputed", 0)
    return {
        "reference": q.row["reference"],
        "charter_kind": q.row["charter_kind"],
        "vessel_kind": q.row["vessel_kind"],
        "deadweight_grams": q.row["deadweight_grams"],
        "paid_hire_days": hire["hire_day_count"],
        "hire_cents": hire["hire_cents"],
        "agreed_offhire_days": offhire["lost_day_count"],
        "paid_commission_invoices": commission["invoice_count"],
        "bunker_agreement_bp": ratio_bp(bunker.get("agreed", 0), decided),
        "disputed_bunker_surveys": bunker.get("disputed", 0),
    }


def lng_cargo_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one lng cargo."""
    q = _bound(engine, actor, "lng_cargo", parent_id)
    arm = q.states("lng_loading_arm_inspection")
    tank = q.totals("lng_storage_tank", ("capacity_grams", "storage_cents"), ("filling", "holding"))
    regas = q.totals("lng_regasification_run", ("sendout_grams",), ("sendout", "completed"))
    truck = q.totals("lng_truck_loading", ("loaded_grams",), ("loaded", "dispatched"))
    return {
        "reference": q.row["reference"],
        "trade_kind": q.row["trade_kind"],
        "operation": q.row["operation"],
        "parcel_grams": q.row["parcel_grams"],
        "holding_capacity_grams": tank["capacity_grams"],
        "tank_storage_cents": tank["storage_cents"],
        "sendout_grams": regas["sendout_grams"],
        "truck_loaded_grams": truck["loaded_grams"],
        "sendout_bp": ratio_bp(regas["sendout_grams"], int(q.row["parcel_grams"] or 0)),
        "failed_loading_arm_inspections": arm.get("failed", 0),
    }


def oil_spill_incident_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one oil spill incident."""
    q = _bound(engine, actor, "oil_spill_incident", parent_id)
    wildlife = q.states("oil_spill_wildlife_rescue")
    boom = q.totals(
        "oil_spill_boom_deployment", ("boom_length_mm", "section_count"), ("deployed", "anchored")
    )
    skimmer = q.totals("oil_spill_skimmer_run", ("recovered_grams",), ("offloaded", "completed"))
    waste = q.totals("oil_spill_waste_disposal", ("waste_grams",), ("transported", "disposed"))
    return {
        "reference": q.row["reference"],
        "oil_kind": q.row["oil_kind"],
        "source": q.row["source"],
        "spill_grams": q.row["spill_grams"],
        "deployed_boom_length_mm": boom["boom_length_mm"],
        "boom_sections": boom["section_count"],
        "recovered_grams": skimmer["recovered_grams"],
        "disposed_waste_grams": waste["waste_grams"],
        "recovery_bp": ratio_bp(skimmer["recovered_grams"], int(q.row["spill_grams"] or 0)),
        "wildlife_deaths": wildlife.get("died", 0),
    }


def port_state_inspection_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one port state inspection."""
    q = _bound(engine, actor, "port_state_inspection", parent_id)
    reinspection = q.states("port_state_reinspection")
    deficiency = q.totals(
        "port_state_deficiency", ("item_count", "rectification_cents"), ("rectified", "verified")
    )
    detention = q.totals("port_state_detention_order", ("detention_days",), ("upheld",))
    cert = q.totals("port_state_certificate_check", ("page_count",), ("accepted",))
    decided = reinspection.get("passed", 0) + reinspection.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "regime": q.row["regime"],
        "vessel_kind": q.row["vessel_kind"],
        "inspector_count": q.row["inspector_count"],
        "rectified_deficiency_items": deficiency["item_count"],
        "rectification_cents": deficiency["rectification_cents"],
        "upheld_detention_days": detention["detention_days"],
        "accepted_certificate_pages": cert["page_count"],
        "reinspection_pass_bp": ratio_bp(reinspection.get("passed", 0), decided),
        "failed_reinspections": reinspection.get("failed", 0),
    }


def shore_power_connection_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one shore power connection."""
    q = _bound(engine, actor, "shore_power_connection", parent_id)
    cable = q.states("shore_power_cable_inspection")
    meter = q.totals(
        "shore_power_meter_reading",
        ("energy_units_count", "reading_cents"),
        ("validated", "invoiced"),
    )
    tariff = q.totals("shore_power_tariff_contract", ("berth_count",), ("active",))
    emissions = q.totals(
        "shore_power_emissions_saving", ("avoided_grams",), ("verified", "reported")
    )
    decided = cable.get("passed", 0) + cable.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "supply_kind": q.row["supply_kind"],
        "vessel_kind": q.row["vessel_kind"],
        "cable_count": q.row["cable_count"],
        "validated_energy_units": meter["energy_units_count"],
        "meter_reading_cents": meter["reading_cents"],
        "active_tariff_berths": tariff["berth_count"],
        "reported_avoided_grams": emissions["avoided_grams"],
        "cable_inspection_pass_bp": ratio_bp(cable.get("passed", 0), decided),
        "failed_cable_inspections": cable.get("failed", 0),
    }
