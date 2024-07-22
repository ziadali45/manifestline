"""Reports: SQL-aggregated books over the catalogue.

Generic per-area reports derive from declarations; named reports add
freight-specific derivations. Renderers format only — every number is
computed here or in SQL, never in the CLI.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from manifestline import catalog
from manifestline import reports_agri_bulk as _agri_bulk
from manifestline import reports_air_cargo as _air_cargo
from manifestline import reports_aircraft_engines as _aircraft_engines
from manifestline import reports_aluminium_logistics as _aluminium_logistics
from manifestline import reports_animal_health as _animal_health
from manifestline import reports_automotive_logistics as _automotive_logistics
from manifestline import reports_ballast_water as _ballast_water
from manifestline import reports_battery_logistics as _battery_logistics
from manifestline import reports_beverage_logistics as _beverage_logistics
from manifestline import reports_bonded_operations as _bonded_operations
from manifestline import reports_breakbulk as _breakbulk
from manifestline import reports_bunkering as _bunkering
from manifestline import reports_canal_transit_operations as _canal_transit_operations
from manifestline import reports_carbon_capture as _carbon_capture
from manifestline import reports_cement_aggregates as _cement_aggregates
from manifestline import reports_chassis_pooling as _chassis_pooling
from manifestline import reports_chemical_logistics as _chemical_logistics
from manifestline import reports_coffee_cocoa as _coffee_cocoa
from manifestline import reports_construction_logistics as _construction_logistics
from manifestline import reports_container_leasing as _container_leasing
from manifestline import reports_cosmetics_logistics as _cosmetics_logistics
from manifestline import reports_cotton_trade as _cotton_trade
from manifestline import reports_crane_hire as _crane_hire
from manifestline import reports_credit_control as _credit_control
from manifestline import reports_crew_change as _crew_change
from manifestline import reports_cross_border_parcels as _cross_border_parcels
from manifestline import reports_cross_trade as _cross_trade
from manifestline import reports_cruise_ship_supply as _cruise_ship_supply
from manifestline import reports_customer_onboarding as _customer_onboarding
from manifestline import reports_customs_transit as _customs_transit
from manifestline import reports_dangerous_goods as _dangerous_goods
from manifestline import reports_defence_freight as _defence_freight
from manifestline import reports_demurrage as _demurrage
from manifestline import reports_dry_bulk as _dry_bulk
from manifestline import reports_dry_dock_operations as _dry_dock_operations
from manifestline import reports_electronic_bl as _electronic_bl
from manifestline import reports_electronics_logistics as _electronics_logistics
from manifestline import reports_empty_repositioning as _empty_repositioning
from manifestline import reports_energy_projects as _energy_projects
from manifestline import reports_equine_transport as _equine_transport
from manifestline import reports_equipment_control as _equipment_control
from manifestline import reports_exceptions as _exceptions
from manifestline import reports_exhibition_freight as _exhibition_freight
from manifestline import reports_export_controls as _export_controls
from manifestline import reports_feeder_services as _feeder_services
from manifestline import reports_fertilizer_logistics as _fertilizer_logistics
from manifestline import reports_film_production as _film_production
from manifestline import reports_fine_art as _fine_art
from manifestline import reports_floriculture_logistics as _floriculture_logistics
from manifestline import reports_footwear_logistics as _footwear_logistics
from manifestline import reports_free_trade_zone as _free_trade_zone
from manifestline import reports_freight_audit as _freight_audit
from manifestline import reports_fresh_produce as _fresh_produce
from manifestline import reports_fumigation as _fumigation
from manifestline import reports_gas_cargo as _gas_cargo
from manifestline import reports_glass_ceramics_logistics as _glass_ceramics_logistics
from manifestline import reports_hospital_equipment as _hospital_equipment
from manifestline import reports_household_goods as _household_goods
from manifestline import reports_humanitarian_relief as _humanitarian_relief
from manifestline import reports_hydrogen_logistics as _hydrogen_logistics
from manifestline import reports_inland_container_depot as _inland_container_depot
from manifestline import reports_inland_waterway as _inland_waterway
from manifestline import reports_intermodal as _intermodal
from manifestline import reports_laboratory_samples as _laboratory_samples
from manifestline import reports_livestock_shipping as _livestock_shipping
from manifestline import reports_lng_terminal_operations as _lng_terminal_operations
from manifestline import reports_luxury_goods as _luxury_goods
from manifestline import reports_machinery_equipment as _machinery_equipment
from manifestline import reports_marine_salvage as _marine_salvage
from manifestline import reports_mining_logistics as _mining_logistics
from manifestline import reports_modular_housing as _modular_housing
from manifestline import reports_motorsport_logistics as _motorsport_logistics
from manifestline import reports_offshore_supply as _offshore_supply
from manifestline import reports_offshore_wind_logistics as _offshore_wind_logistics
from manifestline import reports_oil_spill_response as _oil_spill_response
from manifestline import reports_operations as _operations
from manifestline import reports_orchestra_touring as _orchestra_touring
from manifestline import reports_origin_certification as _origin_certification
from manifestline import reports_overseas_agents as _overseas_agents
from manifestline import reports_packaging as _packaging
from manifestline import reports_pallet_pooling as _pallet_pooling
from manifestline import reports_paper_pulp as _paper_pulp
from manifestline import reports_pharma_gdp as _pharma_gdp
from manifestline import reports_pilotage as _pilotage
from manifestline import reports_plant_health as _plant_health
from manifestline import reports_plastic_resin_logistics as _plastic_resin_logistics
from manifestline import reports_polar_shipping as _polar_shipping
from manifestline import reports_port_operations as _port_operations
from manifestline import reports_port_state_control as _port_state_control
from manifestline import reports_quality as _quality
from manifestline import reports_rail_freight as _rail_freight
from manifestline import reports_rail_wagon_leasing as _rail_wagon_leasing
from manifestline import reports_recycling_metals as _recycling_metals
from manifestline import reports_reefer as _reefer
from manifestline import reports_retail_seasonal as _retail_seasonal
from manifestline import reports_ro_ro_ferry as _ro_ro_ferry
from manifestline import reports_road_freight as _road_freight
from manifestline import reports_satellite_freight as _satellite_freight
from manifestline import reports_seafood_cold_chain as _seafood_cold_chain
from manifestline import reports_ship_agency as _ship_agency
from manifestline import reports_shore_power_operations as _shore_power_operations
from manifestline import reports_short_sea as _short_sea
from manifestline import reports_sports_event as _sports_event
from manifestline import reports_steel_products as _steel_products
from manifestline import reports_subsea_cable_logistics as _subsea_cable_logistics
from manifestline import reports_sugar_bulk_trade as _sugar_bulk_trade
from manifestline import reports_survey_inspection as _survey_inspection
from manifestline import reports_tank_containers as _tank_containers
from manifestline import reports_tariff_classification as _tariff_classification
from manifestline import reports_textile_garments as _textile_garments
from manifestline import reports_timber_forest as _timber_forest
from manifestline import reports_towage as _towage
from manifestline import reports_trade as _trade
from manifestline import reports_treasury_fx as _treasury_fx
from manifestline import reports_tyre_logistics as _tyre_logistics
from manifestline import reports_valuables as _valuables
from manifestline import reports_vessel_chartering as _vessel_chartering
from manifestline import reports_waste_shipments as _waste_shipments
from manifestline import reports_wine_spirits as _wine_spirits
from manifestline import reports_yacht_transport as _yacht_transport
from manifestline.engine import Engine
from manifestline.errors import refuse
from manifestline.validation import format_cents, ratio_bp

ReportFunc = Callable[[Engine, str], dict[str, Any]]


def _area_report(area: str) -> ReportFunc:
    def run(engine: Engine, actor: str) -> dict[str, Any]:
        entities: dict[str, Any] = {}
        for entity in catalog.by_area(area):
            entry: dict[str, Any] = {
                "records": engine.store.count(entity),
                "by_state": engine.group_count(actor, entity.name, "state"),
            }
            if entity.money_field:
                total, known = engine.money_totals(actor, entity.name, entity.money_field)
                entry["money_field"] = entity.money_field
                entry["money_total"] = format_cents(total)
                entry["money_known"] = known
            entities[entity.name] = entry
        return {"area": area, "entities": entities}

    return run


def shipments_by_mode(engine: Engine, actor: str) -> dict[str, Any]:
    return {"by_mode": engine.group_count(actor, "shipment", "mode")}


def shipments_by_state(engine: Engine, actor: str) -> dict[str, Any]:
    return {"by_state": engine.group_count(actor, "shipment", "state")}


def bookings_by_mode(engine: Engine, actor: str) -> dict[str, Any]:
    return {"by_mode": engine.group_count(actor, "booking", "mode")}


def invoice_ageing(engine: Engine, actor: str) -> dict[str, Any]:
    counts = engine.group_count(actor, "invoice", "state")
    buckets = {
        state: counts.get(state, 0) for state in ("draft", "issued", "part_paid", "overdue", "paid")
    }
    totals = engine.field_totals(
        actor,
        "invoice",
        ("total_cents", "paid_cents"),
        include_states=("issued", "part_paid", "overdue"),
    )
    outstanding = totals["total_cents"] - totals["paid_cents"]
    return {
        "buckets": buckets,
        "outstanding": format_cents(outstanding),
        "outstanding_cents": outstanding,
    }


def charge_mix(engine: Engine, actor: str) -> dict[str, Any]:
    by_kind = engine.group_totals(
        actor, "charge", "kind", "amount_cents", exclude_states=("waived",)
    )
    return {"by_kind_cents": by_kind, "total": format_cents(sum(by_kind.values()))}


def customs_pipeline(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "declarations_by_state": engine.group_count(actor, "customs_declaration", "state"),
        "declarations_by_regime": engine.group_count(actor, "customs_declaration", "regime"),
        "exams_by_state": engine.group_count(actor, "customs_exam", "state"),
    }


def duty_collected(engine: Engine, actor: str) -> dict[str, Any]:
    duty, known = engine.money_totals(actor, "duty_assessment", "duty_cents")
    vat, _ = engine.money_totals(actor, "duty_assessment", "vat_cents")
    return {"duty": format_cents(duty), "vat": format_cents(vat), "assessments_known": known}


def screening_outcomes(engine: Engine, actor: str) -> dict[str, Any]:
    by_state = engine.group_count(actor, "screening_check", "state")
    total = sum(by_state.values())
    return {"by_state": by_state, "hit_rate_bp": ratio_bp(by_state.get("hit", 0), total)}


def exception_summary(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "by_kind": engine.group_count(actor, "exception_case", "kind"),
        "by_state": engine.group_count(actor, "exception_case", "state"),
    }


def carrier_mix(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "carriers_by_mode": engine.group_count(actor, "carrier", "mode"),
        "routes_by_state": engine.group_count(actor, "service_route", "state"),
    }


def document_status(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "documents_by_type": engine.group_count(actor, "document", "doc_type"),
        "checks_by_state": engine.group_count(actor, "document_check", "state"),
    }


def audit_summary(engine: Engine, actor: str) -> dict[str, Any]:
    engine.authorize_read(actor)
    return {"counts": engine.store.audit_counts()}


def catalogue_summary(engine: Engine, actor: str) -> dict[str, Any]:
    engine.authorize_read(actor)
    return {
        "areas": list(catalog.AREAS),
        "entities": len(catalog.ENTITIES),
        "records": sum(engine.store.count(entity) for entity in catalog.ENTITIES),
    }


REGISTRY: dict[str, ReportFunc] = {
    **{f"area-{area}": _area_report(area) for area in catalog.AREAS},
    "shipments-by-mode": shipments_by_mode,
    "shipments-by-state": shipments_by_state,
    "bookings-by-mode": bookings_by_mode,
    "invoice-ageing": invoice_ageing,
    "charge-mix": charge_mix,
    "customs-pipeline": customs_pipeline,
    "duty-collected": duty_collected,
    "screening-outcomes": screening_outcomes,
    "exception-summary": exception_summary,
    "carrier-mix": carrier_mix,
    "document-status": document_status,
    "audit-summary": audit_summary,
    "catalogue-summary": catalogue_summary,
}


def run_report(engine: Engine, actor: str, name: str) -> dict[str, Any]:
    try:
        func = REGISTRY[name]
    except KeyError:
        raise refuse("bad_value", f"unknown report: {name!r}") from None
    with engine.read_seat(actor):
        return func(engine, actor)


for _module in (
    _operations,
    _trade,
    _quality,
    _exceptions,
    _reefer,
    _air_cargo,
    _rail_freight,
    _road_freight,
    _port_operations,
    _container_leasing,
    _freight_audit,
    _overseas_agents,
    _export_controls,
    _packaging,
    _fumigation,
    _survey_inspection,
    _demurrage,
    _equipment_control,
    _electronic_bl,
    _customer_onboarding,
    _credit_control,
    _treasury_fx,
    _breakbulk,
    _feeder_services,
    _cross_trade,
    _bonded_operations,
    _tariff_classification,
    _origin_certification,
    _plant_health,
    _animal_health,
    _pharma_gdp,
    _automotive_logistics,
    _tank_containers,
    _steel_products,
    _timber_forest,
    _fresh_produce,
    _exhibition_freight,
    _humanitarian_relief,
    _energy_projects,
    _mining_logistics,
    _construction_logistics,
    _cross_border_parcels,
    _household_goods,
    _fine_art,
    _valuables,
    _dry_bulk,
    _gas_cargo,
    _chemical_logistics,
    _waste_shipments,
    _paper_pulp,
    _textile_garments,
    _electronics_logistics,
    _agri_bulk,
    _wine_spirits,
    _luxury_goods,
    _coffee_cocoa,
    _machinery_equipment,
    _recycling_metals,
    _inland_waterway,
    _short_sea,
    _ro_ro_ferry,
    _intermodal,
    _ship_agency,
    _bunkering,
    _marine_salvage,
    _offshore_supply,
    _towage,
    _pilotage,
    _empty_repositioning,
    _pallet_pooling,
    _dangerous_goods,
    _customs_transit,
    _free_trade_zone,
    _ballast_water,
    _crew_change,
    _defence_freight,
    _modular_housing,
    _crane_hire,
    _aircraft_engines,
    _yacht_transport,
    _retail_seasonal,
    _laboratory_samples,
    _hospital_equipment,
    _carbon_capture,
    _hydrogen_logistics,
    _battery_logistics,
    _satellite_freight,
    _motorsport_logistics,
    _orchestra_touring,
    _sports_event,
    _film_production,
    _cement_aggregates,
    _offshore_wind_logistics,
    _subsea_cable_logistics,
    _canal_transit_operations,
    _polar_shipping,
    _livestock_shipping,
    _fertilizer_logistics,
    _sugar_bulk_trade,
    _plastic_resin_logistics,
    _tyre_logistics,
    _equine_transport,
    _floriculture_logistics,
    _seafood_cold_chain,
    _beverage_logistics,
    _cosmetics_logistics,
    _footwear_logistics,
    _rail_wagon_leasing,
    _chassis_pooling,
    _inland_container_depot,
    _dry_dock_operations,
    _vessel_chartering,
    _port_state_control,
    _oil_spill_response,
    _shore_power_operations,
    _lng_terminal_operations,
    _aluminium_logistics,
    _cotton_trade,
    _glass_ceramics_logistics,
    _cruise_ship_supply,
):
    REGISTRY.update(_module.REGISTRY)
