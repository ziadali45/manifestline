"""Catalogue registry: every declared entity, indexed by name and area."""

from __future__ import annotations

from dataclasses import replace

from manifestline import (
    catalog_agri_bulk,
    catalog_air_cargo,
    catalog_animal_health,
    catalog_automotive_logistics,
    catalog_ballast_water,
    catalog_bonded_operations,
    catalog_bookings,
    catalog_breakbulk,
    catalog_bunkering,
    catalog_carriers,
    catalog_cement_aggregates,
    catalog_charges,
    catalog_chemical_logistics,
    catalog_coffee_cocoa,
    catalog_compliance,
    catalog_construction_logistics,
    catalog_container_leasing,
    catalog_credit_control,
    catalog_crew_change,
    catalog_cross_border_parcels,
    catalog_cross_trade,
    catalog_customer_onboarding,
    catalog_customs,
    catalog_customs_transit,
    catalog_dangerous_goods,
    catalog_defence_freight,
    catalog_demurrage,
    catalog_digital,
    catalog_documents,
    catalog_dry_bulk,
    catalog_electronic_bl,
    catalog_electronics_logistics,
    catalog_empty_repositioning,
    catalog_energy_projects,
    catalog_equipment_control,
    catalog_exhibition_freight,
    catalog_export_controls,
    catalog_feeder_services,
    catalog_film_production,
    catalog_finance_ops,
    catalog_fine_art,
    catalog_free_trade_zone,
    catalog_freight_audit,
    catalog_fresh_produce,
    catalog_fumigation,
    catalog_gas_cargo,
    catalog_household_goods,
    catalog_humanitarian_relief,
    catalog_inland_waterway,
    catalog_insurance,
    catalog_intermodal,
    catalog_luxury_goods,
    catalog_machinery_equipment,
    catalog_marine_salvage,
    catalog_mining_logistics,
    catalog_motorsport_logistics,
    catalog_offshore_supply,
    catalog_operations,
    catalog_orchestra_touring,
    catalog_origin_certification,
    catalog_overseas_agents,
    catalog_packaging,
    catalog_pallet_pooling,
    catalog_paper_pulp,
    catalog_parties,
    catalog_pharma_gdp,
    catalog_pilotage,
    catalog_plant_health,
    catalog_port_operations,
    catalog_portal,
    catalog_pricing,
    catalog_projects,
    catalog_quality,
    catalog_rail_freight,
    catalog_recycling_metals,
    catalog_reefer,
    catalog_ro_ro_ferry,
    catalog_road_freight,
    catalog_satellite_freight,
    catalog_ship_agency,
    catalog_shipments,
    catalog_short_sea,
    catalog_sports_event,
    catalog_staffing,
    catalog_steel_products,
    catalog_survey_inspection,
    catalog_sustainability,
    catalog_tank_containers,
    catalog_tariff_classification,
    catalog_textile_garments,
    catalog_timber_forest,
    catalog_towage,
    catalog_tracking,
    catalog_trade_finance,
    catalog_treasury_fx,
    catalog_valuables,
    catalog_waste_shipments,
    catalog_wine_spirits,
)
from manifestline.declarations import Entity
from manifestline.errors import refuse

_MODULES = (
    catalog_parties,
    catalog_bookings,
    catalog_shipments,
    catalog_carriers,
    catalog_customs,
    catalog_documents,
    catalog_tracking,
    catalog_charges,
    catalog_compliance,
    catalog_operations,
    catalog_staffing,
    catalog_portal,
    catalog_insurance,
    catalog_trade_finance,
    catalog_sustainability,
    catalog_pricing,
    catalog_projects,
    catalog_quality,
    catalog_digital,
    catalog_finance_ops,
    catalog_reefer,
    catalog_air_cargo,
    catalog_rail_freight,
    catalog_road_freight,
    catalog_port_operations,
    catalog_container_leasing,
    catalog_freight_audit,
    catalog_overseas_agents,
    catalog_export_controls,
    catalog_packaging,
    catalog_fumigation,
    catalog_survey_inspection,
    catalog_demurrage,
    catalog_equipment_control,
    catalog_electronic_bl,
    catalog_customer_onboarding,
    catalog_credit_control,
    catalog_treasury_fx,
    catalog_breakbulk,
    catalog_feeder_services,
    catalog_cross_trade,
    catalog_bonded_operations,
    catalog_tariff_classification,
    catalog_origin_certification,
    catalog_plant_health,
    catalog_animal_health,
    catalog_pharma_gdp,
    catalog_automotive_logistics,
    catalog_tank_containers,
    catalog_steel_products,
    catalog_timber_forest,
    catalog_fresh_produce,
    catalog_exhibition_freight,
    catalog_humanitarian_relief,
    catalog_energy_projects,
    catalog_mining_logistics,
    catalog_construction_logistics,
    catalog_cross_border_parcels,
    catalog_household_goods,
    catalog_fine_art,
    catalog_valuables,
    catalog_dry_bulk,
    catalog_gas_cargo,
    catalog_chemical_logistics,
    catalog_waste_shipments,
    catalog_paper_pulp,
    catalog_textile_garments,
    catalog_electronics_logistics,
    catalog_agri_bulk,
    catalog_wine_spirits,
    catalog_luxury_goods,
    catalog_coffee_cocoa,
    catalog_machinery_equipment,
    catalog_recycling_metals,
    catalog_inland_waterway,
    catalog_short_sea,
    catalog_ro_ro_ferry,
    catalog_intermodal,
    catalog_ship_agency,
    catalog_bunkering,
    catalog_marine_salvage,
    catalog_offshore_supply,
    catalog_towage,
    catalog_pilotage,
    catalog_empty_repositioning,
    catalog_pallet_pooling,
    catalog_dangerous_goods,
    catalog_customs_transit,
    catalog_free_trade_zone,
    catalog_ballast_water,
    catalog_crew_change,
    catalog_defence_freight,
    catalog_satellite_freight,
    catalog_motorsport_logistics,
    catalog_orchestra_touring,
    catalog_sports_event,
    catalog_film_production,
    catalog_cement_aggregates,
)

ENTITIES: tuple[Entity, ...] = tuple(
    replace(entity, area=module.__name__.rsplit("catalog_", 1)[1])
    for module in _MODULES
    for entity in module.ENTITIES
)
BY_NAME: dict[str, Entity] = {entity.name: entity for entity in ENTITIES}
AREAS: tuple[str, ...] = tuple(dict.fromkeys(entity.area for entity in ENTITIES))


def entity(name: str) -> Entity:
    try:
        return BY_NAME[name]
    except KeyError:
        raise refuse("unknown_entity", f"unknown entity: {name!r}") from None


def by_area(area: str) -> tuple[Entity, ...]:
    return tuple(item for item in ENTITIES if item.area == area)


def validate_catalog() -> list[str]:
    """Cross-entity declaration checks; returns problem descriptions."""
    problems: list[str] = []
    if len(BY_NAME) != len(ENTITIES):
        problems.append("duplicate entity names")
    for item in ENTITIES:
        for item_field in item.fields:
            if item_field.kind == "ref" and item_field.ref not in BY_NAME:
                problems.append(f"{item.name}.{item_field.name} refs unknown {item_field.ref}")
        if item.money_field and not item.has_field(item.money_field):
            problems.append(f"{item.name} money_field not declared")
        if item.diary_date and not item.has_field(item.diary_date):
            problems.append(f"{item.name} diary_date not declared")
    return problems
