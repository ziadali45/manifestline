"""Catalogue registry: every declared entity, indexed by name and area.

Area modules are named once, in catalogue order; entity and area order
is user-visible, so the order here is the order everywhere.
"""

from __future__ import annotations

from dataclasses import replace
from importlib import import_module
from types import ModuleType

from manifestline.declarations import Entity
from manifestline.errors import refuse

_AREA_NAMES = (
    "parties",
    "bookings",
    "shipments",
    "carriers",
    "customs",
    "documents",
    "tracking",
    "charges",
    "compliance",
    "operations",
    "staffing",
    "portal",
    "insurance",
    "trade_finance",
    "sustainability",
    "pricing",
    "projects",
    "quality",
    "digital",
    "finance_ops",
    "reefer",
    "air_cargo",
    "rail_freight",
    "road_freight",
    "port_operations",
    "container_leasing",
    "freight_audit",
    "overseas_agents",
    "export_controls",
    "packaging",
    "fumigation",
    "survey_inspection",
    "demurrage",
    "equipment_control",
    "electronic_bl",
    "customer_onboarding",
    "credit_control",
    "treasury_fx",
    "breakbulk",
    "feeder_services",
    "cross_trade",
    "bonded_operations",
    "tariff_classification",
    "origin_certification",
    "plant_health",
    "animal_health",
    "pharma_gdp",
    "automotive_logistics",
    "tank_containers",
    "steel_products",
    "timber_forest",
    "fresh_produce",
    "exhibition_freight",
    "humanitarian_relief",
    "energy_projects",
    "mining_logistics",
    "construction_logistics",
    "cross_border_parcels",
    "household_goods",
    "fine_art",
    "valuables",
    "dry_bulk",
    "gas_cargo",
    "chemical_logistics",
    "waste_shipments",
    "paper_pulp",
    "textile_garments",
    "electronics_logistics",
    "agri_bulk",
    "wine_spirits",
    "luxury_goods",
    "coffee_cocoa",
    "machinery_equipment",
    "recycling_metals",
    "inland_waterway",
    "short_sea",
    "ro_ro_ferry",
    "intermodal",
    "ship_agency",
    "bunkering",
    "marine_salvage",
    "offshore_supply",
    "towage",
    "pilotage",
    "empty_repositioning",
    "pallet_pooling",
    "dangerous_goods",
    "customs_transit",
    "free_trade_zone",
    "ballast_water",
    "crew_change",
    "defence_freight",
    "modular_housing",
    "crane_hire",
    "aircraft_engines",
    "yacht_transport",
    "retail_seasonal",
    "laboratory_samples",
    "hospital_equipment",
    "carbon_capture",
    "hydrogen_logistics",
    "battery_logistics",
    "satellite_freight",
    "motorsport_logistics",
    "orchestra_touring",
    "sports_event",
    "film_production",
    "offshore_wind_logistics",
    "subsea_cable_logistics",
    "canal_transit_operations",
    "polar_shipping",
    "livestock_shipping",
    "fertilizer_logistics",
    "sugar_bulk_trade",
    "plastic_resin_logistics",
    "tyre_logistics",
    "equine_transport",
    "floriculture_logistics",
    "seafood_cold_chain",
    "beverage_logistics",
    "cosmetics_logistics",
    "footwear_logistics",
    "rail_wagon_leasing",
    "chassis_pooling",
    "inland_container_depot",
    "dry_dock_operations",
    "vessel_chartering",
    "port_state_control",
    "oil_spill_response",
    "shore_power_operations",
    "lng_terminal_operations",
    "aluminium_logistics",
    "cotton_trade",
    "glass_ceramics_logistics",
    "cruise_ship_supply",
    "cement_aggregates",
    "agricultural_machinery_logistics",
    "clinical_trial_logistics",
    "edible_oil_logistics",
    "flexitank_liquid_logistics",
    "frozen_meat_logistics",
    "general_average_adjustment",
    "granite_marble_logistics",
    "leather_hide_logistics",
    "natural_rubber_logistics",
    "nickel_logistics",
    "ship_recycling_operations",
    "shipping_emissions_trading",
    "solar_panel_logistics",
    "spice_trade_logistics",
    "tobacco_leaf_logistics",
    "wool_trade_logistics",
    "lithium_brine_logistics",
    "rare_earth_logistics",
    "graphite_logistics",
    "phosphate_logistics",
    "potash_logistics",
    "ammonia_logistics",
    "methanol_logistics",
    "soda_ash_logistics",
    "salt_bulk_logistics",
    "gypsum_logistics",
    "copper_concentrate_logistics",
    "manganese_ore_logistics",
    "iron_ore_logistics",
    "coking_coal_logistics",
    "wood_pellet_logistics",
    "wheat_export_logistics",
    "rice_export_logistics",
    "barley_malt_logistics",
    "cashew_logistics",
    "pistachio_logistics",
    "olive_oil_logistics",
    "honey_export_logistics",
    "cork_logistics",
    "jute_logistics",
    "quinoa_export_logistics",
    "lentil_trade_logistics",
    "chickpea_trade_logistics",
    "soybean_trade_logistics",
    "maize_export_logistics",
    "sorghum_trade_logistics",
    "millet_trade_logistics",
    "tea_export_logistics",
    "sesame_seed_logistics",
    "flax_fibre_logistics",
    "hemp_fibre_logistics",
    "sisal_fibre_logistics",
    "coir_fibre_logistics",
    "ramie_fibre_logistics",
    "zinc_concentrate_logistics",
    "lead_concentrate_logistics",
    "tin_concentrate_logistics",
    "cobalt_logistics",
    "tungsten_logistics",
    "molybdenum_logistics",
    "vanadium_logistics",
    "slate_logistics",
    "limestone_logistics",
    "silica_sand_logistics",
    "feldspar_logistics",
    "kaolin_logistics",
    "bentonite_logistics",
    "perlite_logistics",
    "banana_export_logistics",
    "citrus_export_logistics",
    "avocado_export_logistics",
    "mango_export_logistics",
    "pineapple_export_logistics",
    "grape_export_logistics",
    "berry_export_logistics",
    "semiconductor_logistics",
    "wind_turbine_component_logistics",
    "rail_rolling_stock_logistics",
    "ship_engine_logistics",
    "transformer_logistics",
    "data_centre_equipment_logistics",
    "medical_imaging_logistics",
    "bauxite_logistics",
    "alumina_logistics",
    "urea_logistics",
    "sulphur_logistics",
    "bitumen_logistics",
    "ethanol_logistics",
    "vaccine_logistics",
    "blood_product_logistics",
    "organ_transport_logistics",
    "currency_shipment_logistics",
)
_MODULES: tuple[ModuleType, ...] = tuple(
    import_module(f"manifestline.catalog_{name}") for name in _AREA_NAMES
)

ENTITIES: tuple[Entity, ...] = tuple(
    replace(entity, area=module.__name__.rsplit("catalog_", 1)[1])
    for module in _MODULES
    for entity in module.__dict__.values()
    if isinstance(entity, Entity)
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
