"""Analytics SpecialistA analytics over specialist freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def offshore_wind_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Offshore wind campaigns by turbine model, foundations and lifts."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "offshore_wind_campaign", ("turbine_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("offshore_wind_foundation_install")
    done = q.totals("offshore_wind_blade_lift", ("lift_weight_grams",), ("inspected",))
    good, bad = checks.get("accepted", 0), checks.get("rejected", 0)
    return {
        "campaigns_by_state": q.count("offshore_wind_campaign"),
        "campaigns_by_turbine_model": q.count("offshore_wind_campaign", "turbine_model"),
        "turbine_count": loads["turbine_count"],
        "freight_cents": loads["freight_cents"],
        "foundations_by_state": checks,
        "foundation_accept_bp": ratio_bp(good, good + bad),
        "inspected_lift_weight_grams": done["lift_weight_grams"],
        "nacelle_weight_grams_by_deck": q.group(
            "offshore_wind_nacelle_delivery",
            "deck_name",
            "nacelle_weight_grams",
            ("offloaded", "stored"),
        ),
        "weather_windows_by_limit_kind": q.count("offshore_wind_weather_window", "limit_kind"),
    }


def subsea_cable_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Subsea cable projects by cable kind, armour checks and drum loads."""
    q = _Scope(engine, actor)
    loads = q.totals("subsea_cable_project", ("segment_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("subsea_cable_armour_inspection")
    done = q.totals("subsea_cable_drum_load", ("cable_length_mm",), ("shipped",))
    good, bad = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "projects_by_state": q.count("subsea_cable_project"),
        "projects_by_cable_kind": q.count("subsea_cable_project", "cable_kind"),
        "segment_count": loads["segment_count"],
        "freight_cents": loads["freight_cents"],
        "armour_inspections_by_state": checks,
        "armour_inspection_pass_bp": ratio_bp(good, good + bad),
        "shipped_cable_length_mm": done["cable_length_mm"],
        "track_length_mm_by_survey_vessel": q.group(
            "subsea_cable_route_survey",
            "survey_vessel",
            "track_length_mm",
            ("surveyed", "processed", "approved"),
        ),
        "jointing_by_joint_kind": q.count("subsea_cable_jointing", "joint_kind"),
    }


def canal_transit_operations_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Canal transit bookings by vessel kind, draft surveys and pilotage."""
    q = _Scope(engine, actor)
    loads = q.totals("canal_transit_booking", ("hold_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("canal_transit_draft_survey")
    done = q.totals("canal_transit_pilot_assignment", ("pilot_count",), ("completed",))
    good, bad = checks.get("cleared", 0), checks.get("restricted", 0)
    return {
        "bookings_by_state": q.count("canal_transit_booking"),
        "bookings_by_vessel_kind": q.count("canal_transit_booking", "vessel_kind"),
        "hold_count": loads["hold_count"],
        "freight_cents": loads["freight_cents"],
        "draft_surveys_by_state": checks,
        "draft_clearance_bp": ratio_bp(good, good + bad),
        "completed_pilot_count": done["pilot_count"],
        "lockage_cents_by_lock": q.group(
            "canal_transit_lockage",
            "lock_name",
            "lockage_cents",
            ("locking", "exiting"),
        ),
        "delay_notices_by_cause_kind": q.count("canal_transit_delay_notice", "cause_kind"),
    }


def polar_shipping_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Polar voyages by vessel class, hull inspections and cold-weather kits."""
    q = _Scope(engine, actor)
    loads = q.totals("polar_voyage", ("container_count", "freight_cents"), (), ("cancelled",))
    checks = q.count("polar_hull_ice_inspection")
    done = q.totals("polar_cold_weather_kit", ("kit_weight_grams",), ("deployed",))
    good, bad = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "voyages_by_state": q.count("polar_voyage"),
        "voyages_by_vessel_class": q.count("polar_voyage", "vessel_class"),
        "container_count": loads["container_count"],
        "freight_cents": loads["freight_cents"],
        "hull_inspections_by_state": checks,
        "hull_inspection_pass_bp": ratio_bp(good, good + bad),
        "deployed_kit_weight_grams": done["kit_weight_grams"],
        "escort_cents_by_escort_vessel": q.group(
            "polar_ice_escort",
            "escort_vessel",
            "escort_cents",
            ("escorting", "released"),
        ),
        "cold_weather_kits_by_kit_kind": q.count("polar_cold_weather_kit", "kit_kind"),
    }


def livestock_shipping_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Livestock consignments by species, welfare outcomes and landed head."""
    q = _Scope(engine, actor)
    loads = q.totals("livestock_consignment", ("head_count", "freight_cents"), (), ("cancelled",))
    inspections = q.count("livestock_welfare_inspection")
    landed = q.totals("livestock_disembarkation_record", ("landed_count",), ("completed",))
    passed, failed = inspections.get("passed", 0), inspections.get("failed", 0)
    return {
        "consignments_by_state": q.count("livestock_consignment"),
        "consignments_by_species": q.count("livestock_consignment", "species"),
        "head_count": loads["head_count"],
        "freight_cents": loads["freight_cents"],
        "welfare_inspections_by_state": inspections,
        "welfare_pass_bp": ratio_bp(passed, passed + failed),
        "landed_count": landed["landed_count"],
        "feed_reserve_grams_by_kind": q.group(
            "livestock_feed_reserve", "feed_kind", "reserve_grams", ("stored", "issued")
        ),
        "health_certificates_by_state": q.count("livestock_health_certificate"),
    }


def fertilizer_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Fertilizer consignments by product, assay outcomes and bagging output."""
    q = _Scope(engine, actor)
    loads = q.totals("fertilizer_consignment", ("load_grams", "freight_cents"), (), ("cancelled",))
    assays = q.count("fertilizer_nutrient_assay")
    bagged = q.totals("fertilizer_bagging_line", ("bag_count",), ("completed",))
    certified, rejected = assays.get("certified", 0), assays.get("rejected", 0)
    return {
        "consignments_by_state": q.count("fertilizer_consignment"),
        "consignments_by_product_kind": q.count("fertilizer_consignment", "product_kind"),
        "load_grams": loads["load_grams"],
        "freight_cents": loads["freight_cents"],
        "nutrient_assays_by_state": assays,
        "assay_certified_bp": ratio_bp(certified, certified + rejected),
        "completed_bag_count": bagged["bag_count"],
        "allocated_grams_by_silo": q.group(
            "fertilizer_silo_allocation",
            "silo_name",
            "allocated_grams",
            ("stored", "discharging"),
        ),
        "caking_treatments_by_coating_kind": q.count("fertilizer_caking_treatment", "coating_kind"),
    }


def sugar_bulk_trade_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Sugar consignments by grade, hold inspections and warehouse stock."""
    q = _Scope(engine, actor)
    loads = q.totals("sugar_consignment", ("load_grams", "freight_cents"), (), ("cancelled",))
    inspections = q.count("sugar_hold_inspection")
    stored = q.totals("sugar_warehouse_receipt", ("stored_grams",), ("stored", "pledged"))
    passed, failed = inspections.get("passed", 0), inspections.get("failed", 0)
    return {
        "consignments_by_state": q.count("sugar_consignment"),
        "consignments_by_grade": q.count("sugar_consignment", "grade"),
        "load_grams": loads["load_grams"],
        "freight_cents": loads["freight_cents"],
        "hold_inspections_by_state": inspections,
        "hold_inspection_pass_bp": ratio_bp(passed, passed + failed),
        "stored_grams": stored["stored_grams"],
        "intake_grams_by_refinery": q.group(
            "sugar_refinery_intake",
            "refinery_name",
            "intake_grams",
            ("received", "melted", "processed"),
        ),
        "polarisation_tests_by_method": q.count("sugar_polarisation_test", "method"),
    }


def plastic_resin_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Resin consignments by polymer, contamination checks and converter intake."""
    q = _Scope(engine, actor)
    loads = q.totals("resin_consignment", ("load_grams", "freight_cents"), (), ("cancelled",))
    checks = q.count("resin_contamination_check")
    bagged = q.totals("resin_bagging_run", ("bag_count",), ("completed",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("resin_consignment"),
        "consignments_by_polymer_kind": q.count("resin_consignment", "polymer_kind"),
        "load_grams": loads["load_grams"],
        "freight_cents": loads["freight_cents"],
        "contamination_checks_by_state": checks,
        "contamination_pass_bp": ratio_bp(passed, passed + failed),
        "completed_bag_count": bagged["bag_count"],
        "delivered_grams_by_converter": q.group(
            "resin_converter_delivery",
            "converter_name",
            "delivered_grams",
            ("delivered", "accepted", "invoiced"),
        ),
        "recycled_content_claims_by_kind": q.count("resin_recycled_content_claim", "claim_kind"),
    }
