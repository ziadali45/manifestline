"""Marine analytics over the inland, coastal, ferry and salvage areas."""

from __future__ import annotations

from functools import partial
from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def inland_waterway_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Barge voyages by waterway with lock delay and toll exposure."""
    count = partial(engine.group_count, actor)
    totals = partial(engine.field_totals, actor)
    voyages = totals(
        "barge_voyage", ("cargo_tonnes", "freight_cents"), exclude_states=("cancelled",)
    )
    locks = count("lock_transit", "state")
    lock_totals = totals("lock_transit", ("waiting_minutes", "lock_fee_cents"))
    surveys = count("barge_hold_survey", "state")
    return {
        "voyages_by_waterway": count("barge_voyage", "waterway"),
        "voyages_by_state": count("barge_voyage", "state"),
        "cargo_tonnes": voyages["cargo_tonnes"],
        "freight_cents": voyages["freight_cents"],
        "locks_by_state": locks,
        "lock_clearance_bp": ratio_bp(locks.get("cleared", 0), sum(locks.values())),
        "lock_waiting_minutes": lock_totals["waiting_minutes"],
        "lock_fees_cents": lock_totals["lock_fee_cents"],
        "toll_cents_by_state": engine.group_totals(
            actor, "canal_toll_assessment", "state", "toll_cents"
        ),
        "failed_hold_surveys": surveys.get("failed", 0),
        "restricted_gauges": count("river_gauge_reading", "state").get("restricted", 0),
    }


def short_sea_network_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Short-sea sailings, loaded TEU against capacity and rolled slots."""
    count = partial(engine.group_count, actor)
    totals = partial(engine.field_totals, actor)
    sailings = totals(
        "short_sea_sailing", ("teu_capacity", "freight_cents"), exclude_states=("cancelled",)
    )
    loaded = totals("short_sea_slot", ("teu_count",), include_states=("loaded",))
    slots = count("short_sea_slot", "state")
    manifests = count("short_sea_manifest", "state")
    missed = totals("short_sea_connection", ("penalty_cents",), include_states=("missed",))
    return {
        "sailings_by_state": count("short_sea_sailing", "state"),
        "sailings_by_route": count("short_sea_sailing", "route_name"),
        "teu_capacity": sailings["teu_capacity"],
        "freight_cents": sailings["freight_cents"],
        "loaded_teu": loaded["teu_count"],
        "slot_utilisation_bp": ratio_bp(loaded["teu_count"], sailings["teu_capacity"]),
        "rolled_slots": slots.get("rolled", 0),
        "manifests_by_type": count("short_sea_manifest", "manifest_type"),
        "rejected_manifests": manifests.get("rejected", 0),
        "missed_connection_penalty_cents": missed["penalty_cents"],
        "skipped_port_calls": count("port_rotation_call", "state").get("skipped", 0),
    }


def ferry_network_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Ferry deck fill, no-shows and delay minutes by cause."""
    count = partial(engine.group_count, actor)
    totals = partial(engine.field_totals, actor)
    sailings = totals(
        "ferry_sailing", ("lane_metres", "freight_cents"), exclude_states=("cancelled",)
    )
    bookings = count("vehicle_deck_booking", "state")
    aboard = totals(
        "vehicle_deck_booking", ("lane_metres", "fare_cents"), include_states=("boarded", "landed")
    )
    settled = totals(
        "ferry_delay_notice", ("compensation_cents",), include_states=("settled", "closed")
    )
    return {
        "sailings_by_route": count("ferry_sailing", "route_name"),
        "sailings_by_state": count("ferry_sailing", "state"),
        "lane_metres": sailings["lane_metres"],
        "aboard_lane_metres": aboard["lane_metres"],
        "deck_utilisation_bp": ratio_bp(aboard["lane_metres"], sailings["lane_metres"]),
        "aboard_fare_cents": aboard["fare_cents"],
        "bookings_by_vehicle_type": count("vehicle_deck_booking", "vehicle_type"),
        "no_shows": bookings.get("no_show", 0),
        "no_show_rate_bp": ratio_bp(bookings.get("no_show", 0), sum(bookings.values())),
        "delay_minutes_by_cause": engine.group_totals(
            actor, "ferry_delay_notice", "cause", "delay_minutes"
        ),
        "settled_compensation_cents": settled["compensation_cents"],
    }


def intermodal_network_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Intermodal transfers by mode, dwell excess and delay claims."""
    count = partial(engine.group_count, actor)
    totals = partial(engine.field_totals, actor)
    journeys = totals("intermodal_journey", ("freight_cents",), exclude_states=("cancelled",))
    transfers = count("mode_transfer_event", "state")
    dwell = totals("terminal_dwell_record", ("dwell_hours", "free_hours", "storage_cents"))
    checks = count("intermodal_unit_check", "state")
    decided = checks.get("passed", 0) + checks.get("failed", 0)
    return {
        "journeys_by_state": count("intermodal_journey", "state"),
        "freight_cents": journeys["freight_cents"],
        "transfers_by_from_mode": count("mode_transfer_event", "from_mode"),
        "transfers_by_to_mode": count("mode_transfer_event", "to_mode"),
        "delayed_transfers": transfers.get("delayed", 0),
        "excess_dwell_hours": dwell["dwell_hours"] - dwell["free_hours"],
        "storage_cents": dwell["storage_cents"],
        "failed_unit_checks": checks.get("failed", 0),
        "unit_check_pass_rate_bp": ratio_bp(checks.get("passed", 0), decided),
        "claimed_cents_by_mode": engine.group_totals(
            actor, "modal_delay_claim", "responsible_mode", "claimed_cents"
        ),
    }


def ship_agency_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Agency calls by port, disbursement variance and crew movement."""
    count = partial(engine.group_count, actor)
    totals = partial(engine.field_totals, actor)
    calls = totals(
        "agency_port_call", ("agency_fee_cents", "crew_count"), exclude_states=("cancelled",)
    )
    approved = totals(
        "disbursement_account",
        ("estimated_cents", "final_cents"),
        include_states=("approved", "settled"),
    )
    crew = totals(
        "crew_change_order", ("joining_count", "leaving_count"), include_states=("completed",)
    )
    return {
        "calls_by_port": count("agency_port_call", "port_name"),
        "calls_by_state": count("agency_port_call", "state"),
        "agency_fee_cents": calls["agency_fee_cents"],
        "crew_count": calls["crew_count"],
        "disbursement_variance_cents": approved["final_cents"] - approved["estimated_cents"],
        "final_disbursement_cents": approved["final_cents"],
        "queried_disbursements": count("disbursement_account", "state").get("queried", 0),
        "net_crew_change": crew["joining_count"] - crew["leaving_count"],
        "husbandry_cost_by_service_type": engine.group_totals(
            actor, "husbandry_service", "service_type", "cost_cents"
        ),
        "rejected_clearances": count("port_clearance_filing", "state").get("rejected", 0),
    }


def bunkering_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Bunker stems by grade, quantity variance and open quality claims."""
    count = partial(engine.group_count, actor)
    totals = partial(engine.field_totals, actor)
    deliveries = totals(
        "bunker_delivery", ("quantity_tonnes", "total_cents"), exclude_states=("cancelled",)
    )
    measured = totals(
        "bunker_quantity_survey",
        ("measured_tonnes", "variance_tonnes"),
        include_states=("reported", "closed"),
    )
    claims = totals(
        "fuel_quality_claim", ("claimed_cents",), include_states=("filed", "investigating")
    )
    _low, sulphur_max, sample_count = engine.field_extremes(
        actor, "fuel_sample_record", "sulphur_bp"
    )
    sludge = totals(
        "sludge_removal_order", ("sludge_tonnes",), include_states=("removed", "certified")
    )
    return {
        "deliveries_by_fuel_grade": count("bunker_delivery", "fuel_grade"),
        "deliveries_by_state": count("bunker_delivery", "state"),
        "quantity_tonnes": deliveries["quantity_tonnes"],
        "total_cents": deliveries["total_cents"],
        "measured_tonnes": measured["measured_tonnes"],
        "variance_tonnes": measured["variance_tonnes"],
        "variance_bp": ratio_bp(measured["variance_tonnes"], deliveries["quantity_tonnes"]),
        "disputed_surveys": count("bunker_quantity_survey", "state").get("disputed", 0),
        "open_claimed_cents": claims["claimed_cents"],
        "fuel_samples": sample_count,
        "max_sulphur_bp": sulphur_max,
        "sludge_tonnes_removed": sludge["sludge_tonnes"],
    }


def marine_salvage_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Salvage cases by casualty, security posted and award recovery."""
    count = partial(engine.group_count, actor)
    totals = partial(engine.field_totals, actor)
    cases = totals("salvage_case", ("salved_value_cents",), exclude_states=("cancelled",))
    tugs = totals(
        "salvage_tug_deployment",
        ("day_rate_cents", "bollard_pull_tonnes"),
        include_states=("on_station",),
    )
    awards = totals(
        "salvage_award_assessment",
        ("claimed_cents", "awarded_cents"),
        include_states=("awarded", "appealed", "final"),
    )
    containment = totals(
        "pollution_containment",
        ("recovered_grams", "cost_cents"),
        include_states=("deployed", "booming", "skimming"),
    )
    return {
        "cases_by_casualty_kind": count("salvage_case", "casualty_kind"),
        "cases_by_state": count("salvage_case", "state"),
        "salved_value_cents": cases["salved_value_cents"],
        "tugs_on_station": count("salvage_tug_deployment", "state").get("on_station", 0),
        "on_station_day_rate_cents": tugs["day_rate_cents"],
        "on_station_bollard_pull_tonnes": tugs["bollard_pull_tonnes"],
        "security_cents_by_kind": engine.group_totals(
            actor,
            "salvage_security",
            "security_kind",
            "amount_cents",
            include_states=("posted", "verified"),
        ),
        "award_recovery_bp": ratio_bp(awards["awarded_cents"], awards["claimed_cents"]),
        "award_granted_cents": awards["awarded_cents"],
        "recovered_grams": containment["recovered_grams"],
        "containment_cost_cents": containment["cost_cents"],
    }
