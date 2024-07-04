"""Round-6 services: cross-record positions for new freight areas (b1-b3)."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.validation import ratio_bp


def canal_transit_booking_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one canal transit booking."""
    q = _bound(engine, actor, "canal_transit_booking", parent_id)
    survey = q.states("canal_transit_draft_survey")
    lock = q.totals("canal_transit_lockage", ("gate_count", "lockage_cents"), ("exiting",))
    pilot = q.totals("canal_transit_pilot_assignment", ("pilot_count",), ("completed",))
    convoy = q.totals("canal_transit_convoy_slot", ("vessel_count",), ("arrived",))
    decided = survey.get("cleared", 0) + survey.get("restricted", 0)
    return {
        "reference": q.row["reference"],
        "vessel_kind": q.row["vessel_kind"],
        "canal_name": q.row["canal_name"],
        "hold_count": q.row["hold_count"],
        "exiting_gates": lock["gate_count"],
        "lockage_cents": lock["lockage_cents"],
        "completed_pilots": pilot["pilot_count"],
        "arrived_convoy_vessels": convoy["vessel_count"],
        "draft_clearance_bp": ratio_bp(survey.get("cleared", 0), decided),
        "restricted_draft_surveys": survey.get("restricted", 0),
    }


def offshore_wind_campaign_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one offshore wind campaign."""
    q = _bound(engine, actor, "offshore_wind_campaign", parent_id)
    found = q.states("offshore_wind_foundation_install")
    blade = q.totals(
        "offshore_wind_blade_lift", ("lift_weight_grams", "lift_cents"), ("inspected", "bolted")
    )
    crew = q.totals(
        "offshore_wind_crew_transfer_run", ("passenger_count",), ("transferred", "returned")
    )
    cable = q.totals("offshore_wind_cable_pull_in", ("cable_length_mm",), ("energised",))
    decided = found.get("accepted", 0) + found.get("rejected", 0)
    return {
        "reference": q.row["reference"],
        "turbine_model": q.row["turbine_model"],
        "site_zone": q.row["site_zone"],
        "turbine_count": q.row["turbine_count"],
        "inspected_blade_lift_grams": blade["lift_weight_grams"],
        "blade_lift_cents": blade["lift_cents"],
        "transferred_passengers": crew["passenger_count"],
        "energised_cable_length_mm": cable["cable_length_mm"],
        "foundation_acceptance_bp": ratio_bp(found.get("accepted", 0), decided),
        "rejected_foundations": found.get("rejected", 0),
    }


def polar_voyage_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one polar voyage."""
    q = _bound(engine, actor, "polar_voyage", parent_id)
    hull = q.states("polar_hull_ice_inspection")
    kit = q.totals("polar_cold_weather_kit", ("suit_count", "kit_cents"), ("deployed", "returned"))
    fuel = q.totals("polar_fuel_cache", ("fuel_grams",), ("delivered", "verified"))
    drop = q.totals("polar_resupply_drop", ("drop_weight_grams",), ("confirmed",))
    decided = hull.get("passed", 0) + hull.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "vessel_class": q.row["vessel_class"],
        "route_zone": q.row["route_zone"],
        "container_count": q.row["container_count"],
        "deployed_suits": kit["suit_count"],
        "cold_weather_kit_cents": kit["kit_cents"],
        "delivered_fuel_grams": fuel["fuel_grams"],
        "confirmed_drop_grams": drop["drop_weight_grams"],
        "hull_inspection_pass_bp": ratio_bp(hull.get("passed", 0), decided),
        "failed_hull_inspections": hull.get("failed", 0),
    }


def subsea_cable_project_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one subsea cable project."""
    q = _bound(engine, actor, "subsea_cable_project", parent_id)
    joint = q.states("subsea_cable_jointing")
    survey = q.totals(
        "subsea_cable_route_survey", ("track_length_mm", "survey_cents"), ("approved",)
    )
    lay = q.totals("subsea_cable_lay_operation", ("cable_weight_grams",), ("completed",))
    landing = q.totals("subsea_cable_shore_landing", ("duct_count",), ("accepted",))
    decided = joint.get("passed", 0) + joint.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "cable_kind": q.row["cable_kind"],
        "route_zone": q.row["route_zone"],
        "segment_count": q.row["segment_count"],
        "approved_track_length_mm": survey["track_length_mm"],
        "route_survey_cents": survey["survey_cents"],
        "completed_lay_weight_grams": lay["cable_weight_grams"],
        "accepted_landing_ducts": landing["duct_count"],
        "jointing_pass_bp": ratio_bp(joint.get("passed", 0), decided),
        "failed_joints": joint.get("failed", 0),
    }


def fertilizer_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one fertilizer consignment."""
    q = _bound(engine, actor, "fertilizer_consignment", parent_id)
    assay = q.states("fertilizer_nutrient_assay")
    blend = q.totals("fertilizer_blending_run", ("batch_grams", "blending_cents"), ("released",))
    bag = q.totals("fertilizer_bagging_line", ("bag_count",), ("completed",))
    spread = q.totals(
        "fertilizer_spreader_delivery",
        ("delivered_grams",),
        ("delivered", "calibrated", "invoiced"),
    )
    return {
        "reference": q.row["reference"],
        "product_kind": q.row["product_kind"],
        "form": q.row["form"],
        "load_grams": q.row["load_grams"],
        "released_batch_grams": blend["batch_grams"],
        "blending_cents": blend["blending_cents"],
        "completed_bags": bag["bag_count"],
        "delivered_grams": spread["delivered_grams"],
        "delivery_bp": ratio_bp(spread["delivered_grams"], int(q.row["load_grams"] or 0)),
        "rejected_nutrient_assays": assay.get("rejected", 0),
    }


def livestock_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one livestock consignment."""
    q = _bound(engine, actor, "livestock_consignment", parent_id)
    cert = q.states("livestock_health_certificate")
    deck = q.totals("livestock_deck_plan", ("pen_count", "bedding_grams"), ("loaded",))
    feed = q.totals("livestock_feed_reserve", ("reserve_grams",), ("issued", "depleted"))
    landed = q.totals("livestock_disembarkation_record", ("landed_count",), ("completed",))
    return {
        "reference": q.row["reference"],
        "species": q.row["species"],
        "route_mode": q.row["route_mode"],
        "head_count": q.row["head_count"],
        "loaded_pens": deck["pen_count"],
        "loaded_bedding_grams": deck["bedding_grams"],
        "issued_feed_reserve_grams": feed["reserve_grams"],
        "landed_count": landed["landed_count"],
        "landed_bp": ratio_bp(landed["landed_count"], int(q.row["head_count"] or 0)),
        "rejected_health_certificates": cert.get("rejected", 0),
    }


def resin_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one resin consignment."""
    q = _bound(engine, actor, "resin_consignment", parent_id)
    melt = q.states("resin_melt_flow_test")
    silo = q.totals(
        "resin_silo_storage", ("stored_grams", "storage_cents"), ("stored", "discharging")
    )
    bag = q.totals("resin_bagging_run", ("bag_count",), ("completed",))
    delivery = q.totals("resin_converter_delivery", ("delivered_grams",), ("accepted", "invoiced"))
    return {
        "reference": q.row["reference"],
        "polymer_kind": q.row["polymer_kind"],
        "form": q.row["form"],
        "load_grams": q.row["load_grams"],
        "stored_grams": silo["stored_grams"],
        "silo_storage_cents": silo["storage_cents"],
        "completed_bags": bag["bag_count"],
        "delivered_grams": delivery["delivered_grams"],
        "delivery_bp": ratio_bp(delivery["delivered_grams"], int(q.row["load_grams"] or 0)),
        "rejected_melt_flow_tests": melt.get("rejected", 0),
    }


def sugar_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one sugar consignment."""
    q = _bound(engine, actor, "sugar_consignment", parent_id)
    polar = q.states("sugar_polarisation_test")
    warehouse = q.totals(
        "sugar_warehouse_receipt", ("stored_grams", "storage_cents"), ("stored", "pledged")
    )
    intake = q.totals("sugar_refinery_intake", ("intake_grams",), ("processed",))
    bag = q.totals("sugar_bagging_contract", ("bag_count",), ("completed",))
    return {
        "reference": q.row["reference"],
        "grade": q.row["grade"],
        "packing": q.row["packing"],
        "load_grams": q.row["load_grams"],
        "stored_grams": warehouse["stored_grams"],
        "warehouse_storage_cents": warehouse["storage_cents"],
        "processed_intake_grams": intake["intake_grams"],
        "completed_bags": bag["bag_count"],
        "intake_bp": ratio_bp(intake["intake_grams"], int(q.row["load_grams"] or 0)),
        "rejected_polarisation_tests": polar.get("rejected", 0),
    }


def equine_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one equine consignment."""
    q = _bound(engine, actor, "equine_consignment", parent_id)
    vet = q.states("equine_vet_check")
    stable = q.totals(
        "equine_stable_allocation", ("stall_count", "allocation_cents"), ("occupied",)
    )
    ramp = q.totals("equine_ramp_loading", ("loaded_count",), ("secured",))
    passport = q.totals("equine_passport_check", ("page_count",), ("endorsed",))
    decided = vet.get("passed", 0) + vet.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "horse_class": q.row["horse_class"],
        "journey_kind": q.row["journey_kind"],
        "horse_count": q.row["horse_count"],
        "occupied_stalls": stable["stall_count"],
        "stable_allocation_cents": stable["allocation_cents"],
        "secured_loaded_horses": ramp["loaded_count"],
        "endorsed_passport_pages": passport["page_count"],
        "vet_check_pass_bp": ratio_bp(vet.get("passed", 0), decided),
        "failed_vet_checks": vet.get("failed", 0),
    }


def floriculture_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one floriculture consignment."""
    q = _bound(engine, actor, "floriculture_consignment", parent_id)
    grade = q.states("floriculture_quality_grade")
    cold = q.totals(
        "floriculture_cold_room", ("crate_count", "storage_cents"), ("stored", "dispatched")
    )
    auction = q.totals("floriculture_auction_lot", ("lot_count",), ("sold", "collected"))
    delivery = q.totals("floriculture_delivery_round", ("drop_count",), ("delivered", "signed"))
    decided = grade.get("passed", 0) + grade.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "flower_kind": q.row["flower_kind"],
        "channel": q.row["channel"],
        "stem_count": q.row["stem_count"],
        "cold_room_crates": cold["crate_count"],
        "cold_room_storage_cents": cold["storage_cents"],
        "sold_auction_lots": auction["lot_count"],
        "delivered_drops": delivery["drop_count"],
        "quality_grade_pass_bp": ratio_bp(grade.get("passed", 0), decided),
        "failed_quality_grades": grade.get("failed", 0),
    }


def seafood_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one seafood consignment."""
    q = _bound(engine, actor, "seafood_consignment", parent_id)
    temp = q.states("seafood_temperature_check")
    ice = q.totals("seafood_ice_supply", ("bag_count", "ice_grams"), ("loaded", "reconciled"))
    grading = q.totals("seafood_grading_run", ("fish_count",), ("packed",))
    market = q.totals(
        "seafood_market_delivery", ("delivered_crates",), ("delivered", "weighed", "invoiced")
    )
    return {
        "reference": q.row["reference"],
        "species": q.row["species"],
        "product_form": q.row["product_form"],
        "crate_count": q.row["crate_count"],
        "loaded_ice_bags": ice["bag_count"],
        "loaded_ice_grams": ice["ice_grams"],
        "packed_fish": grading["fish_count"],
        "delivered_crates": market["delivered_crates"],
        "delivered_crate_bp": ratio_bp(market["delivered_crates"], int(q.row["crate_count"] or 0)),
        "failed_temperature_checks": temp.get("failed", 0),
    }


def tyre_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one tyre consignment."""
    q = _bound(engine, actor, "tyre_consignment", parent_id)
    insp = q.states("tyre_batch_inspection")
    retread = q.totals("tyre_retread_run", ("casing_count", "retread_cents"), ("dispatched",))
    warehouse = q.totals("tyre_warehouse_allocation", ("pallet_positions",), ("shipped",))
    fitting = q.totals("tyre_fleet_fitting", ("wheel_count",), ("fitted", "torqued", "invoiced"))
    decided = insp.get("passed", 0) + insp.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "tyre_class": q.row["tyre_class"],
        "season": q.row["season"],
        "pallet_count": q.row["pallet_count"],
        "dispatched_retread_casings": retread["casing_count"],
        "retread_cents": retread["retread_cents"],
        "shipped_pallet_positions": warehouse["pallet_positions"],
        "fitted_wheels": fitting["wheel_count"],
        "batch_inspection_pass_bp": ratio_bp(insp.get("passed", 0), decided),
        "failed_batch_inspections": insp.get("failed", 0),
    }
