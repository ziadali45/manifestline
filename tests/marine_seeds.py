"""Shared marine scenario builders: seed one row and walk its states.

One factory builds every per-entity builder from the spec table below
(``entity:field,field`` in call order), so the seed-and-walk behaviour
lives in exactly one place. Builders accept field values positionally
in spec order or by keyword; omitted fields fall back to the shared
payload builder.
"""

from __future__ import annotations

from typing import Any

from conftest import ACTOR

_SPECS = (
    "advance_funding_request:agency_port_call,code,requested_cents,received_cents",
    "agency_port_call:reference,vessel_name,port_name,agency_fee_cents,crew_count",
    "barge_hold_survey:barge_voyage,code",
    "barge_voyage:reference,waterway,cargo_tonnes,freight_cents",
    "bunker_delivery:reference,fuel_grade,quantity_tonnes,total_cents",
    "bunker_quantity_survey:bunker_delivery,code,measured_tonnes,variance_tonnes",
    "cabotage_permit:short_sea_sailing,code",
    "canal_toll_assessment:barge_voyage,code,toll_cents",
    "casualty_cargo_discharge:salvage_case,code,packages_count",
    "crew_change_order:agency_port_call,code,joining_count,leaving_count",
    "disbursement_account:agency_port_call,code,estimated_cents,final_cents",
    "ferry_delay_notice:ferry_sailing,code,cause,delay_minutes,compensation_cents",
    "ferry_port_dues:ferry_sailing,code,dues_cents,rebate_cents",
    "ferry_sailing:reference,route_name,lane_metres,freight_cents",
    "fuel_quality_claim:bunker_delivery,code,claim_type,claimed_cents",
    "fuel_sample_record:bunker_delivery,code,sulphur_bp",
    "husbandry_service:agency_port_call,code,service_type,cost_cents",
    "intermodal_capacity_reservation:intermodal_journey,code,slots_reserved,slots_used",
    "intermodal_journey:reference,mode_sequence,freight_cents",
    "intermodal_unit_check:intermodal_journey,code,check_type,defect_count",
    "lock_transit:barge_voyage,code,waiting_minutes,lock_fee_cents",
    "modal_delay_claim:intermodal_journey,code,responsible_mode,claimed_cents,delay_hours",
    "mode_transfer_event:intermodal_journey,code,from_mode,to_mode,handling_minutes,lift_cents",
    "pollution_containment:salvage_case,code,recovered_grams,cost_cents",
    "port_clearance_filing:agency_port_call,code,filing_type",
    "port_rotation_call:short_sea_sailing,code",
    "river_gauge_reading:barge_voyage,code,low_water_surcharge_cents",
    "salvage_award_assessment:salvage_case,reference,claimed_cents,awarded_cents",
    "salvage_case:reference,casualty_kind,salved_value_cents,award_bp",
    "salvage_security:salvage_case,reference,security_kind,amount_cents",
    "salvage_tug_deployment:salvage_case,code,bollard_pull_tonnes,day_rate_cents",
    "short_sea_connection:short_sea_sailing,code,penalty_cents",
    "short_sea_manifest:short_sea_sailing,code,manifest_type,line_count,gross_grams",
    "short_sea_sailing:reference,route_name,teu_capacity,freight_cents",
    "short_sea_slot:short_sea_sailing,code,teu_count",
    "sludge_removal_order:bunker_delivery,code,sludge_tonnes,cost_cents",
    "terminal_dwell_record:intermodal_journey,code,dwell_hours,free_hours,storage_cents",
    "unaccompanied_trailer:ferry_sailing,code",
    "vehicle_deck_booking:ferry_sailing,code,vehicle_type,lane_metres,fare_cents",
    "ballast_discharge_log:ballast_water_plan,volume_cbm",
    "ballast_sampling_record:ballast_water_plan,organisms_per_cbm",
    "ballast_tank_inspection:ballast_water_plan,coating_condition,defect_count",
    "ballast_treatment_run:ballast_water_plan,system_type,volume_cbm,treatment_cents",
    "ballast_water_plan:reference,method,capacity_cbm",
    "container:number,equipment_type",
    "container_deficit_forecast:empty_repositioning_plan,deficit_count",
    "crew_change_request:reference,port_name,joining_count,leaving_count",
    "crew_medical_certificate:crew_change_request",
    "crew_sign_off_record:crew_change_request,balance_cents",
    "crew_travel_order:crew_change_request,mode,passenger_count,fare_cents",
    "crew_visa_application:crew_change_request,visa_type",
    "defence_consignment:reference,cargo_category,classification,unit_count,freight_cents",
    "defence_delivery_receipt:defence_consignment,received_units,shortage_units",
    "defence_escort_plan:defence_consignment,escort_level,personnel_count",
    "defence_movement_order:defence_consignment,convoy_vehicles",
    "defence_packing_inspection:defence_consignment,standard,defect_count",
    "defence_route_clearance:defence_consignment,route_kilometres",
    "dg_acceptance_check:hazmat_consignment,discrepancy_count",
    "dg_emergency_response:hazmat_consignment,incident_type,cleanup_cents",
    "empty_container_move:empty_repositioning_plan,container,equipment_kind,haulage_cents",
    "empty_repositioning_plan:reference,container_count,reposition_cents",
    "ftz_admission:reference,zone_name,package_count,customs_value_cents",
    "ftz_inventory_count:ftz_admission,variance_packages",
    "ftz_operator_licence:ftz_admission,expires_on",
    "ftz_withdrawal_order:ftz_admission,destination,package_count,duty_cents",
    "hazmat_consignment:reference,hazard_class,un_number,net_mass_grams,freight_cents",
    "hazmat_package_check:hazmat_consignment,package_type,package_count,defect_count",
    "offshore_crew_transfer:offshore_supply_run,passenger_count,transfer_kind",
    "offshore_supply_run:reference,platform_name,charter_cents",
    "pallet_hire_invoice_line:pallet_pool_account,pallet_count,hire_days,amount_cents",
    "pallet_issue:pallet_pool_account,issued_count",
    "pallet_loss_claim:pallet_pool_account,lost_count,claim_cents",
    "pallet_pool_account:reference,pallet_kind,balance_count",
    "pallet_return:pallet_pool_account,returned_count",
    "pilot_boarding:pilotage_assignment",
    "pilot_incident_report:pilotage_assignment,incident_kind,damage_cents",
    "pilotage_assignment:reference,port_name,pilotage_cents",
    "pilotage_delay:pilotage_assignment,delay_minutes,cause",
    "platform_cargo_item:offshore_supply_run,weight_grams,value_cents",
    "platform_standby_charge:offshore_supply_run,standby_hours,amount_cents",
    "repositioning_vessel_slot:empty_repositioning_plan,slot_count",
    "towage_delay:towage_job,delay_minutes,cause",
    "towage_invoice_line:towage_job,amount_cents,due_on",
    "towage_job:reference,tow_kind,bollard_pull_tonnes",
    "transit_debt_notice:transit_declaration,duty_cents,interest_cents",
    "transit_declaration:reference,procedure,duty_at_risk_cents",
    "transit_discharge_record:transit_declaration,package_count,shortage_count",
    "transit_guarantee:transit_declaration,ceiling_cents",
    "transit_route_deviation:transit_declaration,deviation_type,fine_cents",
    "tug_dispatch:towage_job",
)


def _builder(entity: str, field_names: tuple[str, ...]) -> Any:
    """Build the seed-and-walk helper for one catalogue entity."""

    def build(engine: Any, seed: Any, states: tuple[str, ...], *values: Any, **fields: Any) -> dict:
        merged = dict(zip(field_names, values, strict=False))
        merged.update(fields)
        row = seed(entity, **{k: v for k, v in merged.items() if v is not None})
        for state in states:
            engine.transition(ACTOR, entity, row["id"], state)
        return row

    build.__name__ = entity
    return build


for _spec in " ".join(_SPECS).split():
    _entity, _, _fields = _spec.partition(":")
    globals()[_entity] = _builder(_entity, tuple(_fields.split(",")) if _fields else ())
del _spec, _entity, _fields
