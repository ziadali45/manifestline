"""Analytics Round6A analytics over round-6 freight areas."""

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
