"""Shared marine scenario builders: seed one row and walk its states."""

from __future__ import annotations

from conftest import ACTOR


def advance_funding_request(
    engine,
    seed,
    states,
    agency_port_call=None,
    code=None,
    requested_cents=None,
    received_cents=None,
):
    """Seed a advance funding request row and apply ``states``."""
    fields = {
        "agency_port_call": agency_port_call,
        "code": code,
        "requested_cents": requested_cents,
        "received_cents": received_cents,
    }
    row = seed("advance_funding_request", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "advance_funding_request", row["id"], state)
    return row


def agency_port_call(
    engine,
    seed,
    states,
    reference=None,
    vessel_name=None,
    port_name=None,
    agency_fee_cents=None,
    crew_count=None,
):
    """Seed a agency port call row and apply ``states``."""
    fields = {
        "reference": reference,
        "vessel_name": vessel_name,
        "port_name": port_name,
        "agency_fee_cents": agency_fee_cents,
        "crew_count": crew_count,
    }
    row = seed("agency_port_call", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "agency_port_call", row["id"], state)
    return row


def barge_hold_survey(engine, seed, states, barge_voyage=None, code=None):
    """Seed a barge hold survey row and apply ``states``."""
    fields = {"barge_voyage": barge_voyage, "code": code}
    row = seed("barge_hold_survey", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "barge_hold_survey", row["id"], state)
    return row


def barge_voyage(
    engine, seed, states, reference=None, waterway=None, cargo_tonnes=None, freight_cents=None
):
    """Seed a barge voyage row and apply ``states``."""
    fields = {
        "reference": reference,
        "waterway": waterway,
        "cargo_tonnes": cargo_tonnes,
        "freight_cents": freight_cents,
    }
    row = seed("barge_voyage", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "barge_voyage", row["id"], state)
    return row


def bunker_delivery(
    engine, seed, states, reference=None, fuel_grade=None, quantity_tonnes=None, total_cents=None
):
    """Seed a bunker delivery row and apply ``states``."""
    fields = {
        "reference": reference,
        "fuel_grade": fuel_grade,
        "quantity_tonnes": quantity_tonnes,
        "total_cents": total_cents,
    }
    row = seed("bunker_delivery", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "bunker_delivery", row["id"], state)
    return row


def bunker_quantity_survey(
    engine,
    seed,
    states,
    bunker_delivery=None,
    code=None,
    measured_tonnes=None,
    variance_tonnes=None,
):
    """Seed a bunker quantity survey row and apply ``states``."""
    fields = {
        "bunker_delivery": bunker_delivery,
        "code": code,
        "measured_tonnes": measured_tonnes,
        "variance_tonnes": variance_tonnes,
    }
    row = seed("bunker_quantity_survey", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "bunker_quantity_survey", row["id"], state)
    return row


def cabotage_permit(engine, seed, states, short_sea_sailing=None, code=None):
    """Seed a cabotage permit row and apply ``states``."""
    fields = {"short_sea_sailing": short_sea_sailing, "code": code}
    row = seed("cabotage_permit", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "cabotage_permit", row["id"], state)
    return row


def canal_toll_assessment(engine, seed, states, barge_voyage=None, code=None, toll_cents=None):
    """Seed a canal toll assessment row and apply ``states``."""
    fields = {"barge_voyage": barge_voyage, "code": code, "toll_cents": toll_cents}
    row = seed("canal_toll_assessment", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "canal_toll_assessment", row["id"], state)
    return row


def casualty_cargo_discharge(
    engine, seed, states, salvage_case=None, code=None, packages_count=None
):
    """Seed a casualty cargo discharge row and apply ``states``."""
    fields = {"salvage_case": salvage_case, "code": code, "packages_count": packages_count}
    row = seed("casualty_cargo_discharge", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "casualty_cargo_discharge", row["id"], state)
    return row


def crew_change_order(
    engine, seed, states, agency_port_call=None, code=None, joining_count=None, leaving_count=None
):
    """Seed a crew change order row and apply ``states``."""
    fields = {
        "agency_port_call": agency_port_call,
        "code": code,
        "joining_count": joining_count,
        "leaving_count": leaving_count,
    }
    row = seed("crew_change_order", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "crew_change_order", row["id"], state)
    return row


def disbursement_account(
    engine, seed, states, agency_port_call=None, code=None, estimated_cents=None, final_cents=None
):
    """Seed a disbursement account row and apply ``states``."""
    fields = {
        "agency_port_call": agency_port_call,
        "code": code,
        "estimated_cents": estimated_cents,
        "final_cents": final_cents,
    }
    row = seed("disbursement_account", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "disbursement_account", row["id"], state)
    return row


def ferry_delay_notice(
    engine,
    seed,
    states,
    ferry_sailing=None,
    code=None,
    cause=None,
    delay_minutes=None,
    compensation_cents=None,
):
    """Seed a ferry delay notice row and apply ``states``."""
    fields = {
        "ferry_sailing": ferry_sailing,
        "code": code,
        "cause": cause,
        "delay_minutes": delay_minutes,
        "compensation_cents": compensation_cents,
    }
    row = seed("ferry_delay_notice", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "ferry_delay_notice", row["id"], state)
    return row


def ferry_port_dues(
    engine, seed, states, ferry_sailing=None, code=None, dues_cents=None, rebate_cents=None
):
    """Seed a ferry port dues row and apply ``states``."""
    fields = {
        "ferry_sailing": ferry_sailing,
        "code": code,
        "dues_cents": dues_cents,
        "rebate_cents": rebate_cents,
    }
    row = seed("ferry_port_dues", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "ferry_port_dues", row["id"], state)
    return row


def ferry_sailing(
    engine, seed, states, reference=None, route_name=None, lane_metres=None, freight_cents=None
):
    """Seed a ferry sailing row and apply ``states``."""
    fields = {
        "reference": reference,
        "route_name": route_name,
        "lane_metres": lane_metres,
        "freight_cents": freight_cents,
    }
    row = seed("ferry_sailing", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "ferry_sailing", row["id"], state)
    return row


def fuel_quality_claim(
    engine, seed, states, bunker_delivery=None, code=None, claim_type=None, claimed_cents=None
):
    """Seed a fuel quality claim row and apply ``states``."""
    fields = {
        "bunker_delivery": bunker_delivery,
        "code": code,
        "claim_type": claim_type,
        "claimed_cents": claimed_cents,
    }
    row = seed("fuel_quality_claim", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "fuel_quality_claim", row["id"], state)
    return row


def fuel_sample_record(engine, seed, states, bunker_delivery=None, code=None, sulphur_bp=None):
    """Seed a fuel sample record row and apply ``states``."""
    fields = {"bunker_delivery": bunker_delivery, "code": code, "sulphur_bp": sulphur_bp}
    row = seed("fuel_sample_record", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "fuel_sample_record", row["id"], state)
    return row


def husbandry_service(
    engine, seed, states, agency_port_call=None, code=None, service_type=None, cost_cents=None
):
    """Seed a husbandry service row and apply ``states``."""
    fields = {
        "agency_port_call": agency_port_call,
        "code": code,
        "service_type": service_type,
        "cost_cents": cost_cents,
    }
    row = seed("husbandry_service", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "husbandry_service", row["id"], state)
    return row


def intermodal_capacity_reservation(
    engine, seed, states, intermodal_journey=None, code=None, slots_reserved=None, slots_used=None
):
    """Seed a intermodal capacity reservation row and apply ``states``."""
    fields = {
        "intermodal_journey": intermodal_journey,
        "code": code,
        "slots_reserved": slots_reserved,
        "slots_used": slots_used,
    }
    row = seed(
        "intermodal_capacity_reservation", **{k: v for k, v in fields.items() if v is not None}
    )
    for state in states:
        engine.transition(ACTOR, "intermodal_capacity_reservation", row["id"], state)
    return row


def intermodal_journey(
    engine, seed, states, reference=None, mode_sequence=None, freight_cents=None
):
    """Seed a intermodal journey row and apply ``states``."""
    fields = {
        "reference": reference,
        "mode_sequence": mode_sequence,
        "freight_cents": freight_cents,
    }
    row = seed("intermodal_journey", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "intermodal_journey", row["id"], state)
    return row


def intermodal_unit_check(
    engine, seed, states, intermodal_journey=None, code=None, check_type=None, defect_count=None
):
    """Seed a intermodal unit check row and apply ``states``."""
    fields = {
        "intermodal_journey": intermodal_journey,
        "code": code,
        "check_type": check_type,
        "defect_count": defect_count,
    }
    row = seed("intermodal_unit_check", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "intermodal_unit_check", row["id"], state)
    return row


def lock_transit(
    engine, seed, states, barge_voyage=None, code=None, waiting_minutes=None, lock_fee_cents=None
):
    """Seed a lock transit row and apply ``states``."""
    fields = {
        "barge_voyage": barge_voyage,
        "code": code,
        "waiting_minutes": waiting_minutes,
        "lock_fee_cents": lock_fee_cents,
    }
    row = seed("lock_transit", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "lock_transit", row["id"], state)
    return row


def modal_delay_claim(
    engine,
    seed,
    states,
    intermodal_journey=None,
    code=None,
    responsible_mode=None,
    claimed_cents=None,
    delay_hours=None,
):
    """Seed a modal delay claim row and apply ``states``."""
    fields = {
        "intermodal_journey": intermodal_journey,
        "code": code,
        "responsible_mode": responsible_mode,
        "claimed_cents": claimed_cents,
        "delay_hours": delay_hours,
    }
    row = seed("modal_delay_claim", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "modal_delay_claim", row["id"], state)
    return row


def mode_transfer_event(
    engine,
    seed,
    states,
    intermodal_journey=None,
    code=None,
    from_mode=None,
    to_mode=None,
    handling_minutes=None,
    lift_cents=None,
):
    """Seed a mode transfer event row and apply ``states``."""
    fields = {
        "intermodal_journey": intermodal_journey,
        "code": code,
        "from_mode": from_mode,
        "to_mode": to_mode,
        "handling_minutes": handling_minutes,
        "lift_cents": lift_cents,
    }
    row = seed("mode_transfer_event", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "mode_transfer_event", row["id"], state)
    return row


def pollution_containment(
    engine, seed, states, salvage_case=None, code=None, recovered_grams=None, cost_cents=None
):
    """Seed a pollution containment row and apply ``states``."""
    fields = {
        "salvage_case": salvage_case,
        "code": code,
        "recovered_grams": recovered_grams,
        "cost_cents": cost_cents,
    }
    row = seed("pollution_containment", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "pollution_containment", row["id"], state)
    return row


def port_clearance_filing(engine, seed, states, agency_port_call=None, code=None, filing_type=None):
    """Seed a port clearance filing row and apply ``states``."""
    fields = {"agency_port_call": agency_port_call, "code": code, "filing_type": filing_type}
    row = seed("port_clearance_filing", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "port_clearance_filing", row["id"], state)
    return row


def port_rotation_call(engine, seed, states, short_sea_sailing=None, code=None):
    """Seed a port rotation call row and apply ``states``."""
    fields = {"short_sea_sailing": short_sea_sailing, "code": code}
    row = seed("port_rotation_call", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "port_rotation_call", row["id"], state)
    return row


def river_gauge_reading(
    engine, seed, states, barge_voyage=None, code=None, low_water_surcharge_cents=None
):
    """Seed a river gauge reading row and apply ``states``."""
    fields = {
        "barge_voyage": barge_voyage,
        "code": code,
        "low_water_surcharge_cents": low_water_surcharge_cents,
    }
    row = seed("river_gauge_reading", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "river_gauge_reading", row["id"], state)
    return row


def salvage_award_assessment(
    engine, seed, states, salvage_case=None, reference=None, claimed_cents=None, awarded_cents=None
):
    """Seed a salvage award assessment row and apply ``states``."""
    fields = {
        "salvage_case": salvage_case,
        "reference": reference,
        "claimed_cents": claimed_cents,
        "awarded_cents": awarded_cents,
    }
    row = seed("salvage_award_assessment", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "salvage_award_assessment", row["id"], state)
    return row


def salvage_case(
    engine, seed, states, reference=None, casualty_kind=None, salved_value_cents=None, award_bp=None
):
    """Seed a salvage case row and apply ``states``."""
    fields = {
        "reference": reference,
        "casualty_kind": casualty_kind,
        "salved_value_cents": salved_value_cents,
        "award_bp": award_bp,
    }
    row = seed("salvage_case", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "salvage_case", row["id"], state)
    return row


def salvage_security(
    engine, seed, states, salvage_case=None, reference=None, security_kind=None, amount_cents=None
):
    """Seed a salvage security row and apply ``states``."""
    fields = {
        "salvage_case": salvage_case,
        "reference": reference,
        "security_kind": security_kind,
        "amount_cents": amount_cents,
    }
    row = seed("salvage_security", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "salvage_security", row["id"], state)
    return row


def salvage_tug_deployment(
    engine,
    seed,
    states,
    salvage_case=None,
    code=None,
    bollard_pull_tonnes=None,
    day_rate_cents=None,
):
    """Seed a salvage tug deployment row and apply ``states``."""
    fields = {
        "salvage_case": salvage_case,
        "code": code,
        "bollard_pull_tonnes": bollard_pull_tonnes,
        "day_rate_cents": day_rate_cents,
    }
    row = seed("salvage_tug_deployment", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "salvage_tug_deployment", row["id"], state)
    return row


def short_sea_connection(
    engine, seed, states, short_sea_sailing=None, code=None, penalty_cents=None
):
    """Seed a short sea connection row and apply ``states``."""
    fields = {"short_sea_sailing": short_sea_sailing, "code": code, "penalty_cents": penalty_cents}
    row = seed("short_sea_connection", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "short_sea_connection", row["id"], state)
    return row


def short_sea_manifest(
    engine,
    seed,
    states,
    short_sea_sailing=None,
    code=None,
    manifest_type=None,
    line_count=None,
    gross_grams=None,
):
    """Seed a short sea manifest row and apply ``states``."""
    fields = {
        "short_sea_sailing": short_sea_sailing,
        "code": code,
        "manifest_type": manifest_type,
        "line_count": line_count,
        "gross_grams": gross_grams,
    }
    row = seed("short_sea_manifest", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "short_sea_manifest", row["id"], state)
    return row


def short_sea_sailing(
    engine, seed, states, reference=None, route_name=None, teu_capacity=None, freight_cents=None
):
    """Seed a short sea sailing row and apply ``states``."""
    fields = {
        "reference": reference,
        "route_name": route_name,
        "teu_capacity": teu_capacity,
        "freight_cents": freight_cents,
    }
    row = seed("short_sea_sailing", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "short_sea_sailing", row["id"], state)
    return row


def short_sea_slot(engine, seed, states, short_sea_sailing=None, code=None, teu_count=None):
    """Seed a short sea slot row and apply ``states``."""
    fields = {"short_sea_sailing": short_sea_sailing, "code": code, "teu_count": teu_count}
    row = seed("short_sea_slot", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "short_sea_slot", row["id"], state)
    return row


def sludge_removal_order(
    engine, seed, states, bunker_delivery=None, code=None, sludge_tonnes=None, cost_cents=None
):
    """Seed a sludge removal order row and apply ``states``."""
    fields = {
        "bunker_delivery": bunker_delivery,
        "code": code,
        "sludge_tonnes": sludge_tonnes,
        "cost_cents": cost_cents,
    }
    row = seed("sludge_removal_order", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "sludge_removal_order", row["id"], state)
    return row


def terminal_dwell_record(
    engine,
    seed,
    states,
    intermodal_journey=None,
    code=None,
    dwell_hours=None,
    free_hours=None,
    storage_cents=None,
):
    """Seed a terminal dwell record row and apply ``states``."""
    fields = {
        "intermodal_journey": intermodal_journey,
        "code": code,
        "dwell_hours": dwell_hours,
        "free_hours": free_hours,
        "storage_cents": storage_cents,
    }
    row = seed("terminal_dwell_record", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "terminal_dwell_record", row["id"], state)
    return row


def unaccompanied_trailer(engine, seed, states, ferry_sailing=None, code=None):
    """Seed a unaccompanied trailer row and apply ``states``."""
    fields = {"ferry_sailing": ferry_sailing, "code": code}
    row = seed("unaccompanied_trailer", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "unaccompanied_trailer", row["id"], state)
    return row


def vehicle_deck_booking(
    engine,
    seed,
    states,
    ferry_sailing=None,
    code=None,
    vehicle_type=None,
    lane_metres=None,
    fare_cents=None,
):
    """Seed a vehicle deck booking row and apply ``states``."""
    fields = {
        "ferry_sailing": ferry_sailing,
        "code": code,
        "vehicle_type": vehicle_type,
        "lane_metres": lane_metres,
        "fare_cents": fare_cents,
    }
    row = seed("vehicle_deck_booking", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "vehicle_deck_booking", row["id"], state)
    return row
