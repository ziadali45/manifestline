"""Catalogue declarations: agricultural_machinery_logistics."""

from manifestline.declarations import declare

FARM_MACHINERY_CONSIGNMENT = declare(
    "farm_machinery_consignment",
    "booked,loaded,in_transit,delivered,cancelled",
    "reference:text:r "
    "machine_kind:enum:tractor|combine_harvester|baler|seeder|sprayer|forage_harvester:r "
    "unit_count:count freight_cents:cents ship_on:date",
    transitions="booked>loaded booked>cancelled loaded>in_transit in_transit>delivered",
)
FARM_MACHINERY_UNIT_PREPARATION = declare(
    "farm_machinery_unit_preparation",
    "received,washed,prepared,loaded,rejected",
    "farm_machinery_consignment:ref:farm_machinery_consignment:r code:text:r "
    "depot_name:text:r unit_count:count preparation_cents:cents prepared_on:date",
    transitions="received>washed received>rejected washed>prepared prepared>loaded "
    "prepared>rejected",
)
FARM_MACHINERY_WHEEL_SET = declare(
    "farm_machinery_wheel_set",
    "removed,crated,despatched,delivered,cancelled",
    "farm_machinery_consignment:ref:farm_machinery_consignment:r code:text:r "
    "tyre_size:text:r set_count:count set_weight_grams:grams crating_cents:cents "
    "crated_on:date",
    transitions="removed>crated removed>cancelled crated>despatched despatched>delivered",
)
FARM_MACHINERY_HEADER_TRAILER_LOAD = declare(
    "farm_machinery_header_trailer_load",
    "planned,loaded,despatched,delivered,cancelled",
    "farm_machinery_consignment:ref:farm_machinery_consignment:r code:text:r "
    "header_width_mm:mm load_weight_grams:grams transport_cents:cents loaded_on:date",
    transitions="planned>loaded planned>cancelled loaded>despatched despatched>delivered",
)
FARM_MACHINERY_PLANT_HEALTH_INSPECTION = declare(
    "farm_machinery_plant_health_inspection",
    "scheduled,inspected,passed,failed,cleaned",
    "farm_machinery_consignment:ref:farm_machinery_consignment:r code:text:r "
    "soil_residue_bp:bp seed_count:count inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>cleaned "
    "cleaned>inspected",
)
FARM_MACHINERY_BATTERY_ISOLATION = declare(
    "farm_machinery_battery_isolation",
    "identified,isolated,certified,reconnected",
    "farm_machinery_consignment:ref:farm_machinery_consignment:r code:text:r "
    "battery_count:count terminal_covers:bool isolation_cents:cents isolated_on:date",
    transitions="identified>isolated isolated>certified certified>reconnected",
)
FARM_MACHINERY_DEALER_DELIVERY = declare(
    "farm_machinery_dealer_delivery",
    "scheduled,despatched,delivered,accepted,refused",
    "farm_machinery_consignment:ref:farm_machinery_consignment:r code:text:r "
    "dealer_name:text:r unit_count:count delivery_cents:cents delivered_on:date",
    transitions="scheduled>despatched despatched>delivered delivered>accepted "
    "delivered>refused refused>scheduled",
)
FARM_MACHINERY_SPARE_PARTS_KIT = declare(
    "farm_machinery_spare_parts_kit",
    "picked,packed,despatched,delivered,cancelled",
    "farm_machinery_consignment:ref:farm_machinery_consignment:r code:text:r "
    "kit_kind:enum:filters|belts|hydraulics|electrical|wear_parts:r kit_count:count "
    "kit_weight_grams:grams kit_cents:cents packed_on:date",
    transitions="picked>packed picked>cancelled packed>despatched despatched>delivered",
)
ENTITIES = (
    FARM_MACHINERY_CONSIGNMENT,
    FARM_MACHINERY_UNIT_PREPARATION,
    FARM_MACHINERY_WHEEL_SET,
    FARM_MACHINERY_HEADER_TRAILER_LOAD,
    FARM_MACHINERY_PLANT_HEALTH_INSPECTION,
    FARM_MACHINERY_BATTERY_ISOLATION,
    FARM_MACHINERY_DEALER_DELIVERY,
    FARM_MACHINERY_SPARE_PARTS_KIT,
)
