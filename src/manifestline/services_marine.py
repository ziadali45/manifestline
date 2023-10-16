"""Marine services: cross-record positions for the marine areas.

Every total is aggregated in SQL through the engine primitives with
bound parent filters; no child rows are summed in Python.
"""

from __future__ import annotations

from functools import partial
from typing import Any

from manifestline.engine import Engine
from manifestline.validation import apply_bp, ratio_bp


def _states(entity: str, *, pf: str, pid: str, e: Engine, a: str) -> dict[str, int]:
    return e.group_count(a, entity, "state", filters={pf: pid})


def _totals(
    entity: str,
    fields: tuple[str, ...],
    states: tuple[str, ...] = (),
    *,
    pf: str,
    pid: str,
    e: Engine,
    a: str,
) -> dict[str, int]:
    return e.field_totals(a, entity, fields, include_states=states, filters={pf: pid})


def barge_voyage_position(engine: Engine, actor: str, barge_voyage_id: str) -> dict[str, Any]:
    """Lock, toll and survey exposure for one inland barge voyage."""
    pid, pf = barge_voyage_id, "barge_voyage"
    states = partial(_states, pf=pf, pid=pid, e=engine, a=actor)
    totals = partial(_totals, pf=pf, pid=pid, e=engine, a=actor)
    voyage = engine.get(actor, pf, pid)
    locks = states("lock_transit")
    lock_totals = totals("lock_transit", ("waiting_minutes", "lock_fee_cents"))
    tolls = states("canal_toll_assessment")
    paid = totals("canal_toll_assessment", ("toll_cents",), ("paid",))
    surveys = states("barge_hold_survey")
    gauges = states("river_gauge_reading")
    surcharge = totals("river_gauge_reading", ("low_water_surcharge_cents",), ("restricted",))
    lock_count = sum(locks.values())
    return {
        "barge_voyage": pid,
        "reference": voyage["reference"],
        "waterway": voyage["waterway"],
        "cargo_tonnes": voyage["cargo_tonnes"],
        "freight_cents": voyage["freight_cents"],
        "lock_transits": lock_count,
        "cleared_locks": locks.get("cleared", 0),
        "missed_locks": locks.get("missed", 0),
        "lock_clearance_bp": ratio_bp(locks.get("cleared", 0), lock_count),
        "lock_waiting_minutes": lock_totals["waiting_minutes"],
        "lock_fees_cents": lock_totals["lock_fee_cents"],
        "paid_tolls_cents": paid["toll_cents"],
        "disputed_tolls": tolls.get("disputed", 0),
        "failed_hold_surveys": surveys.get("failed", 0),
        "restricted_gauges": gauges.get("restricted", 0),
        "low_water_surcharge_cents": surcharge["low_water_surcharge_cents"],
    }


def short_sea_sailing_position(
    engine: Engine, actor: str, short_sea_sailing_id: str
) -> dict[str, Any]:
    """Slot fill, manifest and connection risk for one short-sea sailing."""
    pid, pf = short_sea_sailing_id, "short_sea_sailing"
    states = partial(_states, pf=pf, pid=pid, e=engine, a=actor)
    totals = partial(_totals, pf=pf, pid=pid, e=engine, a=actor)
    sailing = engine.get(actor, pf, pid)
    slots = states("short_sea_slot")
    loaded = totals("short_sea_slot", ("teu_count",), ("loaded",))
    manifests = states("short_sea_manifest")
    accepted = totals("short_sea_manifest", ("gross_grams", "line_count"), ("accepted",))
    permits = states("cabotage_permit")
    connections = states("short_sea_connection")
    missed = totals("short_sea_connection", ("penalty_cents",), ("missed",))
    calls = states("port_rotation_call")
    capacity = int(sailing["teu_capacity"] or 0)
    return {
        "short_sea_sailing": pid,
        "reference": sailing["reference"],
        "route_name": sailing["route_name"],
        "teu_capacity": capacity,
        "freight_cents": sailing["freight_cents"],
        "slots": sum(slots.values()),
        "loaded_teu": loaded["teu_count"],
        "rolled_slots": slots.get("rolled", 0),
        "slot_utilisation_bp": ratio_bp(loaded["teu_count"], capacity),
        "accepted_manifest_lines": accepted["line_count"],
        "accepted_gross_grams": accepted["gross_grams"],
        "rejected_manifests": manifests.get("rejected", 0),
        "granted_cabotage_permits": permits.get("granted", 0),
        "refused_cabotage_permits": permits.get("refused", 0),
        "missed_connections": connections.get("missed", 0),
        "missed_connection_penalty_cents": missed["penalty_cents"],
        "skipped_port_calls": calls.get("skipped", 0),
    }


def ferry_sailing_position(engine: Engine, actor: str, ferry_sailing_id: str) -> dict[str, Any]:
    """Deck fill, delay and dues position for one ro-ro ferry sailing."""
    pid, pf = ferry_sailing_id, "ferry_sailing"
    states = partial(_states, pf=pf, pid=pid, e=engine, a=actor)
    totals = partial(_totals, pf=pf, pid=pid, e=engine, a=actor)
    sailing = engine.get(actor, pf, pid)
    bookings = states("vehicle_deck_booking")
    by_type = engine.group_count(actor, "vehicle_deck_booking", "vehicle_type", filters={pf: pid})
    aboard = totals("vehicle_deck_booking", ("lane_metres", "fare_cents"), ("boarded", "landed"))
    delays = totals("ferry_delay_notice", ("delay_minutes",))
    settled = totals("ferry_delay_notice", ("compensation_cents",), ("settled", "closed"))
    dues = totals("ferry_port_dues", ("dues_cents", "rebate_cents"), ("paid",))
    trailers = states("unaccompanied_trailer")
    capacity = int(sailing["lane_metres"] or 0)
    return {
        "ferry_sailing": pid,
        "reference": sailing["reference"],
        "route_name": sailing["route_name"],
        "lane_metres": capacity,
        "freight_cents": sailing["freight_cents"],
        "deck_bookings": sum(bookings.values()),
        "bookings_by_vehicle_type": by_type,
        "no_shows": bookings.get("no_show", 0),
        "aboard_lane_metres": aboard["lane_metres"],
        "aboard_fare_cents": aboard["fare_cents"],
        "deck_utilisation_bp": ratio_bp(aboard["lane_metres"], capacity),
        "delay_minutes": delays["delay_minutes"],
        "settled_compensation_cents": settled["compensation_cents"],
        "net_paid_dues_cents": dues["dues_cents"] - dues["rebate_cents"],
        "stored_trailers": trailers.get("stored", 0),
    }


def intermodal_journey_position(
    engine: Engine, actor: str, intermodal_journey_id: str
) -> dict[str, Any]:
    """Transfer, dwell and capacity position for one intermodal journey."""
    pid, pf = intermodal_journey_id, "intermodal_journey"
    states = partial(_states, pf=pf, pid=pid, e=engine, a=actor)
    totals = partial(_totals, pf=pf, pid=pid, e=engine, a=actor)
    journey = engine.get(actor, pf, pid)
    transfers = states("mode_transfer_event")
    moved = totals("mode_transfer_event", ("handling_minutes", "lift_cents"), ("transferred",))
    checks = states("intermodal_unit_check")
    defects = totals("intermodal_unit_check", ("defect_count",), ("failed",))
    dwell = totals("terminal_dwell_record", ("dwell_hours", "free_hours", "storage_cents"))
    capacity = totals(
        "intermodal_capacity_reservation", ("slots_reserved", "slots_used"), ("confirmed", "used")
    )
    claims = states("modal_delay_claim")
    open_claims = totals(
        "modal_delay_claim", ("claimed_cents", "delay_hours"), ("filed", "investigating")
    )
    return {
        "intermodal_journey": pid,
        "reference": journey["reference"],
        "mode_sequence": journey["mode_sequence"],
        "freight_cents": journey["freight_cents"],
        "transfers": sum(transfers.values()),
        "delayed_transfers": transfers.get("delayed", 0),
        "transfer_handling_minutes": moved["handling_minutes"],
        "transfer_lift_cents": moved["lift_cents"],
        "failed_unit_checks": checks.get("failed", 0),
        "failed_check_defects": defects["defect_count"],
        "excess_dwell_hours": dwell["dwell_hours"] - dwell["free_hours"],
        "storage_cents": dwell["storage_cents"],
        "slot_use_bp": ratio_bp(capacity["slots_used"], capacity["slots_reserved"]),
        "open_delay_claims": claims.get("filed", 0) + claims.get("investigating", 0),
        "open_claimed_cents": open_claims["claimed_cents"],
        "open_claim_delay_hours": open_claims["delay_hours"],
    }


def agency_port_call_position(
    engine: Engine, actor: str, agency_port_call_id: str
) -> dict[str, Any]:
    """Disbursement, funding and crew position for one agency port call."""
    pid, pf = agency_port_call_id, "agency_port_call"
    states = partial(_states, pf=pf, pid=pid, e=engine, a=actor)
    totals = partial(_totals, pf=pf, pid=pid, e=engine, a=actor)
    call = engine.get(actor, pf, pid)
    accounts = states("disbursement_account")
    approved = totals(
        "disbursement_account", ("estimated_cents", "final_cents"), ("approved", "settled")
    )
    funding = totals(
        "advance_funding_request", ("requested_cents", "received_cents"), ("funded", "reconciled")
    )
    crew = totals("crew_change_order", ("joining_count", "leaving_count"), ("completed",))
    husbandry = totals("husbandry_service", ("cost_cents",), ("invoiced", "closed"))
    filings = states("port_clearance_filing")
    return {
        "agency_port_call": pid,
        "reference": call["reference"],
        "vessel_name": call["vessel_name"],
        "port_name": call["port_name"],
        "agency_fee_cents": call["agency_fee_cents"],
        "queried_disbursements": accounts.get("queried", 0),
        "disbursement_variance_cents": approved["final_cents"] - approved["estimated_cents"],
        "final_disbursement_cents": approved["final_cents"],
        "funding_gap_cents": funding["requested_cents"] - funding["received_cents"],
        "funding_received_bp": ratio_bp(funding["received_cents"], funding["requested_cents"]),
        "net_crew_change": crew["joining_count"] - crew["leaving_count"],
        "husbandry_cost_cents": husbandry["cost_cents"],
        "rejected_clearances": filings.get("rejected", 0),
    }


def bunker_delivery_position(engine: Engine, actor: str, bunker_delivery_id: str) -> dict[str, Any]:
    """Quantity, sample and claim position for one bunker delivery."""
    pid, pf = bunker_delivery_id, "bunker_delivery"
    states = partial(_states, pf=pf, pid=pid, e=engine, a=actor)
    totals = partial(_totals, pf=pf, pid=pid, e=engine, a=actor)
    delivery = engine.get(actor, pf, pid)
    surveys = states("bunker_quantity_survey")
    measured = totals(
        "bunker_quantity_survey", ("measured_tonnes", "variance_tonnes"), ("reported", "closed")
    )
    _low, sulphur_max, sample_count = engine.field_extremes(
        actor, "fuel_sample_record", "sulphur_bp", filters={pf: pid}
    )
    claims = states("fuel_quality_claim")
    open_claims = totals("fuel_quality_claim", ("claimed_cents",), ("filed", "investigating"))
    sludge = totals(
        "sludge_removal_order", ("sludge_tonnes", "cost_cents"), ("removed", "certified")
    )
    quantity = int(delivery["quantity_tonnes"] or 0)
    return {
        "bunker_delivery": pid,
        "reference": delivery["reference"],
        "fuel_grade": delivery["fuel_grade"],
        "quantity_tonnes": quantity,
        "total_cents": delivery["total_cents"],
        "measured_tonnes": measured["measured_tonnes"],
        "variance_tonnes": measured["variance_tonnes"],
        "variance_bp": ratio_bp(measured["variance_tonnes"], quantity),
        "disputed_surveys": surveys.get("disputed", 0),
        "fuel_samples": sample_count,
        "max_sulphur_bp": sulphur_max,
        "open_quality_claims": claims.get("filed", 0) + claims.get("investigating", 0),
        "open_claimed_cents": open_claims["claimed_cents"],
        "sludge_tonnes_removed": sludge["sludge_tonnes"],
        "sludge_cost_cents": sludge["cost_cents"],
    }


def salvage_case_position(engine: Engine, actor: str, salvage_case_id: str) -> dict[str, Any]:
    """Tug, security, award and containment position for one salvage case."""
    pid, pf = salvage_case_id, "salvage_case"
    states = partial(_states, pf=pf, pid=pid, e=engine, a=actor)
    totals = partial(_totals, pf=pf, pid=pid, e=engine, a=actor)
    case = engine.get(actor, pf, pid)
    tugs = states("salvage_tug_deployment")
    on_station = totals(
        "salvage_tug_deployment", ("day_rate_cents", "bollard_pull_tonnes"), ("on_station",)
    )
    security = states("salvage_security")
    posted = totals("salvage_security", ("amount_cents",), ("posted", "verified"))
    awards = totals(
        "salvage_award_assessment",
        ("claimed_cents", "awarded_cents"),
        ("awarded", "appealed", "final"),
    )
    containment = totals(
        "pollution_containment",
        ("recovered_grams", "cost_cents"),
        ("deployed", "booming", "skimming"),
    )
    discharge = totals("casualty_cargo_discharge", ("packages_count",), ("ashore", "cleared"))
    salved, award_bp = int(case["salved_value_cents"] or 0), int(case["award_bp"] or 0)
    return {
        "salvage_case": pid,
        "reference": case["reference"],
        "casualty_kind": case["casualty_kind"],
        "salved_value_cents": salved,
        "implied_award_cents": apply_bp(salved, award_bp),
        "tugs_on_station": tugs.get("on_station", 0),
        "on_station_day_rate_cents": on_station["day_rate_cents"],
        "on_station_bollard_pull_tonnes": on_station["bollard_pull_tonnes"],
        "security_posted_cents": posted["amount_cents"],
        "security_cover_bp": ratio_bp(posted["amount_cents"], salved),
        "forfeited_securities": security.get("forfeited", 0),
        "award_recovery_bp": ratio_bp(awards["awarded_cents"], awards["claimed_cents"]),
        "recovered_grams": containment["recovered_grams"],
        "containment_cost_cents": containment["cost_cents"],
        "discharged_packages": discharge["packages_count"],
    }
