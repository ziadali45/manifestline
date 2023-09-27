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


def ballast_discharge_log(engine, seed, states, ballast_water_plan=None, volume_cbm=None):
    """Seed a ballast discharge log row and apply ``states``."""
    fields = {"ballast_water_plan": ballast_water_plan, "volume_cbm": volume_cbm}
    row = seed("ballast_discharge_log", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "ballast_discharge_log", row["id"], state)
    return row


def ballast_sampling_record(engine, seed, states, ballast_water_plan=None, organisms_per_cbm=None):
    """Seed a ballast sampling record row and apply ``states``."""
    fields = {"ballast_water_plan": ballast_water_plan, "organisms_per_cbm": organisms_per_cbm}
    row = seed("ballast_sampling_record", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "ballast_sampling_record", row["id"], state)
    return row


def ballast_tank_inspection(
    engine, seed, states, ballast_water_plan=None, coating_condition=None, defect_count=None
):
    """Seed a ballast tank inspection row and apply ``states``."""
    fields = {
        "ballast_water_plan": ballast_water_plan,
        "coating_condition": coating_condition,
        "defect_count": defect_count,
    }
    row = seed("ballast_tank_inspection", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "ballast_tank_inspection", row["id"], state)
    return row


def ballast_treatment_run(
    engine,
    seed,
    states,
    ballast_water_plan=None,
    system_type=None,
    volume_cbm=None,
    treatment_cents=None,
):
    """Seed a ballast treatment run row and apply ``states``."""
    fields = {
        "ballast_water_plan": ballast_water_plan,
        "system_type": system_type,
        "volume_cbm": volume_cbm,
        "treatment_cents": treatment_cents,
    }
    row = seed("ballast_treatment_run", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "ballast_treatment_run", row["id"], state)
    return row


def ballast_water_plan(engine, seed, states, reference=None, method=None, capacity_cbm=None):
    """Seed a ballast water plan row and apply ``states``."""
    fields = {"reference": reference, "method": method, "capacity_cbm": capacity_cbm}
    row = seed("ballast_water_plan", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "ballast_water_plan", row["id"], state)
    return row


def container(engine, seed, states, number=None, equipment_type=None):
    """Seed a container row and apply ``states``."""
    fields = {"number": number, "equipment_type": equipment_type}
    row = seed("container", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "container", row["id"], state)
    return row


def container_deficit_forecast(
    engine, seed, states, empty_repositioning_plan=None, deficit_count=None
):
    """Seed a container deficit forecast row and apply ``states``."""
    fields = {"empty_repositioning_plan": empty_repositioning_plan, "deficit_count": deficit_count}
    row = seed("container_deficit_forecast", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "container_deficit_forecast", row["id"], state)
    return row


def crew_change_request(
    engine, seed, states, reference=None, port_name=None, joining_count=None, leaving_count=None
):
    """Seed a crew change request row and apply ``states``."""
    fields = {
        "reference": reference,
        "port_name": port_name,
        "joining_count": joining_count,
        "leaving_count": leaving_count,
    }
    row = seed("crew_change_request", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "crew_change_request", row["id"], state)
    return row


def crew_medical_certificate(engine, seed, states, crew_change_request=None):
    """Seed a crew medical certificate row and apply ``states``."""
    fields = {"crew_change_request": crew_change_request}
    row = seed("crew_medical_certificate", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "crew_medical_certificate", row["id"], state)
    return row


def crew_sign_off_record(engine, seed, states, crew_change_request=None, balance_cents=None):
    """Seed a crew sign off record row and apply ``states``."""
    fields = {"crew_change_request": crew_change_request, "balance_cents": balance_cents}
    row = seed("crew_sign_off_record", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "crew_sign_off_record", row["id"], state)
    return row


def crew_travel_order(
    engine, seed, states, crew_change_request=None, mode=None, passenger_count=None, fare_cents=None
):
    """Seed a crew travel order row and apply ``states``."""
    fields = {
        "crew_change_request": crew_change_request,
        "mode": mode,
        "passenger_count": passenger_count,
        "fare_cents": fare_cents,
    }
    row = seed("crew_travel_order", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "crew_travel_order", row["id"], state)
    return row


def crew_visa_application(engine, seed, states, crew_change_request=None, visa_type=None):
    """Seed a crew visa application row and apply ``states``."""
    fields = {"crew_change_request": crew_change_request, "visa_type": visa_type}
    row = seed("crew_visa_application", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "crew_visa_application", row["id"], state)
    return row


def defence_consignment(
    engine,
    seed,
    states,
    reference=None,
    cargo_category=None,
    classification=None,
    unit_count=None,
    freight_cents=None,
):
    """Seed a defence consignment row and apply ``states``."""
    fields = {
        "reference": reference,
        "cargo_category": cargo_category,
        "classification": classification,
        "unit_count": unit_count,
        "freight_cents": freight_cents,
    }
    row = seed("defence_consignment", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "defence_consignment", row["id"], state)
    return row


def defence_delivery_receipt(
    engine, seed, states, defence_consignment=None, received_units=None, shortage_units=None
):
    """Seed a defence delivery receipt row and apply ``states``."""
    fields = {
        "defence_consignment": defence_consignment,
        "received_units": received_units,
        "shortage_units": shortage_units,
    }
    row = seed("defence_delivery_receipt", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "defence_delivery_receipt", row["id"], state)
    return row


def defence_escort_plan(
    engine, seed, states, defence_consignment=None, escort_level=None, personnel_count=None
):
    """Seed a defence escort plan row and apply ``states``."""
    fields = {
        "defence_consignment": defence_consignment,
        "escort_level": escort_level,
        "personnel_count": personnel_count,
    }
    row = seed("defence_escort_plan", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "defence_escort_plan", row["id"], state)
    return row


def defence_movement_order(engine, seed, states, defence_consignment=None, convoy_vehicles=None):
    """Seed a defence movement order row and apply ``states``."""
    fields = {"defence_consignment": defence_consignment, "convoy_vehicles": convoy_vehicles}
    row = seed("defence_movement_order", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "defence_movement_order", row["id"], state)
    return row


def defence_packing_inspection(
    engine, seed, states, defence_consignment=None, standard=None, defect_count=None
):
    """Seed a defence packing inspection row and apply ``states``."""
    fields = {
        "defence_consignment": defence_consignment,
        "standard": standard,
        "defect_count": defect_count,
    }
    row = seed("defence_packing_inspection", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "defence_packing_inspection", row["id"], state)
    return row


def defence_route_clearance(engine, seed, states, defence_consignment=None, route_kilometres=None):
    """Seed a defence route clearance row and apply ``states``."""
    fields = {"defence_consignment": defence_consignment, "route_kilometres": route_kilometres}
    row = seed("defence_route_clearance", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "defence_route_clearance", row["id"], state)
    return row


def dg_acceptance_check(engine, seed, states, hazmat_consignment=None, discrepancy_count=None):
    """Seed a dg acceptance check row and apply ``states``."""
    fields = {"hazmat_consignment": hazmat_consignment, "discrepancy_count": discrepancy_count}
    row = seed("dg_acceptance_check", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "dg_acceptance_check", row["id"], state)
    return row


def dg_emergency_response(
    engine, seed, states, hazmat_consignment=None, incident_type=None, cleanup_cents=None
):
    """Seed a dg emergency response row and apply ``states``."""
    fields = {
        "hazmat_consignment": hazmat_consignment,
        "incident_type": incident_type,
        "cleanup_cents": cleanup_cents,
    }
    row = seed("dg_emergency_response", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "dg_emergency_response", row["id"], state)
    return row


def empty_container_move(
    engine,
    seed,
    states,
    empty_repositioning_plan=None,
    container=None,
    equipment_kind=None,
    haulage_cents=None,
):
    """Seed a empty container move row and apply ``states``."""
    fields = {
        "empty_repositioning_plan": empty_repositioning_plan,
        "container": container,
        "equipment_kind": equipment_kind,
        "haulage_cents": haulage_cents,
    }
    row = seed("empty_container_move", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "empty_container_move", row["id"], state)
    return row


def empty_repositioning_plan(
    engine, seed, states, reference=None, container_count=None, reposition_cents=None
):
    """Seed a empty repositioning plan row and apply ``states``."""
    fields = {
        "reference": reference,
        "container_count": container_count,
        "reposition_cents": reposition_cents,
    }
    row = seed("empty_repositioning_plan", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "empty_repositioning_plan", row["id"], state)
    return row


def ftz_admission(
    engine,
    seed,
    states,
    reference=None,
    zone_name=None,
    package_count=None,
    customs_value_cents=None,
):
    """Seed a ftz admission row and apply ``states``."""
    fields = {
        "reference": reference,
        "zone_name": zone_name,
        "package_count": package_count,
        "customs_value_cents": customs_value_cents,
    }
    row = seed("ftz_admission", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "ftz_admission", row["id"], state)
    return row


def ftz_inventory_count(engine, seed, states, ftz_admission=None, variance_packages=None):
    """Seed a ftz inventory count row and apply ``states``."""
    fields = {"ftz_admission": ftz_admission, "variance_packages": variance_packages}
    row = seed("ftz_inventory_count", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "ftz_inventory_count", row["id"], state)
    return row


def ftz_operator_licence(engine, seed, states, ftz_admission=None, expires_on=None):
    """Seed a ftz operator licence row and apply ``states``."""
    fields = {"ftz_admission": ftz_admission, "expires_on": expires_on}
    row = seed("ftz_operator_licence", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "ftz_operator_licence", row["id"], state)
    return row


def ftz_withdrawal_order(
    engine, seed, states, ftz_admission=None, destination=None, package_count=None, duty_cents=None
):
    """Seed a ftz withdrawal order row and apply ``states``."""
    fields = {
        "ftz_admission": ftz_admission,
        "destination": destination,
        "package_count": package_count,
        "duty_cents": duty_cents,
    }
    row = seed("ftz_withdrawal_order", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "ftz_withdrawal_order", row["id"], state)
    return row


def hazmat_consignment(
    engine,
    seed,
    states,
    reference=None,
    hazard_class=None,
    un_number=None,
    net_mass_grams=None,
    freight_cents=None,
):
    """Seed a hazmat consignment row and apply ``states``."""
    fields = {
        "reference": reference,
        "hazard_class": hazard_class,
        "un_number": un_number,
        "net_mass_grams": net_mass_grams,
        "freight_cents": freight_cents,
    }
    row = seed("hazmat_consignment", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "hazmat_consignment", row["id"], state)
    return row


def hazmat_package_check(
    engine,
    seed,
    states,
    hazmat_consignment=None,
    package_type=None,
    package_count=None,
    defect_count=None,
):
    """Seed a hazmat package check row and apply ``states``."""
    fields = {
        "hazmat_consignment": hazmat_consignment,
        "package_type": package_type,
        "package_count": package_count,
        "defect_count": defect_count,
    }
    row = seed("hazmat_package_check", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "hazmat_package_check", row["id"], state)
    return row


def offshore_crew_transfer(
    engine, seed, states, offshore_supply_run=None, passenger_count=None, transfer_kind=None
):
    """Seed a offshore crew transfer row and apply ``states``."""
    fields = {
        "offshore_supply_run": offshore_supply_run,
        "passenger_count": passenger_count,
        "transfer_kind": transfer_kind,
    }
    row = seed("offshore_crew_transfer", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "offshore_crew_transfer", row["id"], state)
    return row


def offshore_supply_run(
    engine, seed, states, reference=None, platform_name=None, charter_cents=None
):
    """Seed a offshore supply run row and apply ``states``."""
    fields = {
        "reference": reference,
        "platform_name": platform_name,
        "charter_cents": charter_cents,
    }
    row = seed("offshore_supply_run", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "offshore_supply_run", row["id"], state)
    return row


def pallet_hire_invoice_line(
    engine,
    seed,
    states,
    pallet_pool_account=None,
    pallet_count=None,
    hire_days=None,
    amount_cents=None,
):
    """Seed a pallet hire invoice line row and apply ``states``."""
    fields = {
        "pallet_pool_account": pallet_pool_account,
        "pallet_count": pallet_count,
        "hire_days": hire_days,
        "amount_cents": amount_cents,
    }
    row = seed("pallet_hire_invoice_line", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "pallet_hire_invoice_line", row["id"], state)
    return row


def pallet_issue(engine, seed, states, pallet_pool_account=None, issued_count=None):
    """Seed a pallet issue row and apply ``states``."""
    fields = {"pallet_pool_account": pallet_pool_account, "issued_count": issued_count}
    row = seed("pallet_issue", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "pallet_issue", row["id"], state)
    return row


def pallet_loss_claim(
    engine, seed, states, pallet_pool_account=None, lost_count=None, claim_cents=None
):
    """Seed a pallet loss claim row and apply ``states``."""
    fields = {
        "pallet_pool_account": pallet_pool_account,
        "lost_count": lost_count,
        "claim_cents": claim_cents,
    }
    row = seed("pallet_loss_claim", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "pallet_loss_claim", row["id"], state)
    return row


def pallet_pool_account(engine, seed, states, reference=None, pallet_kind=None, balance_count=None):
    """Seed a pallet pool account row and apply ``states``."""
    fields = {"reference": reference, "pallet_kind": pallet_kind, "balance_count": balance_count}
    row = seed("pallet_pool_account", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "pallet_pool_account", row["id"], state)
    return row


def pallet_return(engine, seed, states, pallet_pool_account=None, returned_count=None):
    """Seed a pallet return row and apply ``states``."""
    fields = {"pallet_pool_account": pallet_pool_account, "returned_count": returned_count}
    row = seed("pallet_return", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "pallet_return", row["id"], state)
    return row


def pilot_boarding(engine, seed, states, pilotage_assignment=None):
    """Seed a pilot boarding row and apply ``states``."""
    fields = {"pilotage_assignment": pilotage_assignment}
    row = seed("pilot_boarding", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "pilot_boarding", row["id"], state)
    return row


def pilot_incident_report(
    engine, seed, states, pilotage_assignment=None, incident_kind=None, damage_cents=None
):
    """Seed a pilot incident report row and apply ``states``."""
    fields = {
        "pilotage_assignment": pilotage_assignment,
        "incident_kind": incident_kind,
        "damage_cents": damage_cents,
    }
    row = seed("pilot_incident_report", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "pilot_incident_report", row["id"], state)
    return row


def pilotage_assignment(engine, seed, states, reference=None, port_name=None, pilotage_cents=None):
    """Seed a pilotage assignment row and apply ``states``."""
    fields = {"reference": reference, "port_name": port_name, "pilotage_cents": pilotage_cents}
    row = seed("pilotage_assignment", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "pilotage_assignment", row["id"], state)
    return row


def pilotage_delay(engine, seed, states, pilotage_assignment=None, delay_minutes=None, cause=None):
    """Seed a pilotage delay row and apply ``states``."""
    fields = {
        "pilotage_assignment": pilotage_assignment,
        "delay_minutes": delay_minutes,
        "cause": cause,
    }
    row = seed("pilotage_delay", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "pilotage_delay", row["id"], state)
    return row


def platform_cargo_item(
    engine, seed, states, offshore_supply_run=None, weight_grams=None, value_cents=None
):
    """Seed a platform cargo item row and apply ``states``."""
    fields = {
        "offshore_supply_run": offshore_supply_run,
        "weight_grams": weight_grams,
        "value_cents": value_cents,
    }
    row = seed("platform_cargo_item", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "platform_cargo_item", row["id"], state)
    return row


def platform_standby_charge(
    engine, seed, states, offshore_supply_run=None, standby_hours=None, amount_cents=None
):
    """Seed a platform standby charge row and apply ``states``."""
    fields = {
        "offshore_supply_run": offshore_supply_run,
        "standby_hours": standby_hours,
        "amount_cents": amount_cents,
    }
    row = seed("platform_standby_charge", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "platform_standby_charge", row["id"], state)
    return row


def repositioning_vessel_slot(engine, seed, states, empty_repositioning_plan=None, slot_count=None):
    """Seed a repositioning vessel slot row and apply ``states``."""
    fields = {"empty_repositioning_plan": empty_repositioning_plan, "slot_count": slot_count}
    row = seed("repositioning_vessel_slot", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "repositioning_vessel_slot", row["id"], state)
    return row


def towage_delay(engine, seed, states, towage_job=None, delay_minutes=None, cause=None):
    """Seed a towage delay row and apply ``states``."""
    fields = {"towage_job": towage_job, "delay_minutes": delay_minutes, "cause": cause}
    row = seed("towage_delay", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "towage_delay", row["id"], state)
    return row


def towage_invoice_line(engine, seed, states, towage_job=None, amount_cents=None, due_on=None):
    """Seed a towage invoice line row and apply ``states``."""
    fields = {"towage_job": towage_job, "amount_cents": amount_cents, "due_on": due_on}
    row = seed("towage_invoice_line", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "towage_invoice_line", row["id"], state)
    return row


def towage_job(engine, seed, states, reference=None, tow_kind=None, bollard_pull_tonnes=None):
    """Seed a towage job row and apply ``states``."""
    fields = {
        "reference": reference,
        "tow_kind": tow_kind,
        "bollard_pull_tonnes": bollard_pull_tonnes,
    }
    row = seed("towage_job", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "towage_job", row["id"], state)
    return row


def transit_debt_notice(
    engine, seed, states, transit_declaration=None, duty_cents=None, interest_cents=None
):
    """Seed a transit debt notice row and apply ``states``."""
    fields = {
        "transit_declaration": transit_declaration,
        "duty_cents": duty_cents,
        "interest_cents": interest_cents,
    }
    row = seed("transit_debt_notice", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "transit_debt_notice", row["id"], state)
    return row


def transit_declaration(
    engine, seed, states, reference=None, procedure=None, duty_at_risk_cents=None
):
    """Seed a transit declaration row and apply ``states``."""
    fields = {
        "reference": reference,
        "procedure": procedure,
        "duty_at_risk_cents": duty_at_risk_cents,
    }
    row = seed("transit_declaration", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "transit_declaration", row["id"], state)
    return row


def transit_discharge_record(
    engine, seed, states, transit_declaration=None, package_count=None, shortage_count=None
):
    """Seed a transit discharge record row and apply ``states``."""
    fields = {
        "transit_declaration": transit_declaration,
        "package_count": package_count,
        "shortage_count": shortage_count,
    }
    row = seed("transit_discharge_record", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "transit_discharge_record", row["id"], state)
    return row


def transit_guarantee(engine, seed, states, transit_declaration=None, ceiling_cents=None):
    """Seed a transit guarantee row and apply ``states``."""
    fields = {"transit_declaration": transit_declaration, "ceiling_cents": ceiling_cents}
    row = seed("transit_guarantee", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "transit_guarantee", row["id"], state)
    return row


def transit_route_deviation(
    engine, seed, states, transit_declaration=None, deviation_type=None, fine_cents=None
):
    """Seed a transit route deviation row and apply ``states``."""
    fields = {
        "transit_declaration": transit_declaration,
        "deviation_type": deviation_type,
        "fine_cents": fine_cents,
    }
    row = seed("transit_route_deviation", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "transit_route_deviation", row["id"], state)
    return row


def tug_dispatch(engine, seed, states, towage_job=None):
    """Seed a tug dispatch row and apply ``states``."""
    fields = {"towage_job": towage_job}
    row = seed("tug_dispatch", **{k: v for k, v in fields.items() if v is not None})
    for state in states:
        engine.transition(ACTOR, "tug_dispatch", row["id"], state)
    return row
