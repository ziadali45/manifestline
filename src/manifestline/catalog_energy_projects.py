"""Catalogue declarations: energy_projects."""

from manifestline.declarations import declare

ENERGY_PROJECT_CARGO = declare(
    "energy_projects",
    "energy_project_cargo",
    "planned,booked,in_transit,delivered,installed,cancelled",
    "reference:text:r shipment:ref:shipment "
    "sector:enum:wind|solar|grid|offshore|storage:r site_name:text:r "
    "component_count:count:r freight_cents:cents dispatch_on:date "
    "install_on:date",
    transitions="planned>booked planned>cancelled booked>in_transit in_transit>delivered "
    "delivered>installed",
)
WIND_TURBINE_LIFT = declare(
    "energy_projects",
    "wind_turbine_lift",
    "planned,rigged,lifted,bolted,aborted",
    "energy_project_cargo:ref:energy_project_cargo:r code:text:r "
    "turbine_model:text:r blade_length_mm:mm:r nacelle_grams:grams "
    "crane_capacity_tonnes:count lift_cents:cents lift_on:date",
    transitions="planned>rigged rigged>lifted rigged>aborted lifted>bolted",
)
SOLAR_MODULE_CONSIGNMENT = declare(
    "energy_projects",
    "solar_module_consignment",
    "planned,packed,shipped,delivered,damaged,rejected",
    "energy_project_cargo:ref:energy_project_cargo:r code:text:r "
    "panel_count:count:r module_wattage:count pallet_count:count "
    "breakage_bp:bp freight_cents:cents eta_on:date",
    transitions="planned>packed planned>rejected packed>shipped shipped>delivered "
    "shipped>damaged damaged>delivered damaged>rejected",
)
TRANSFORMER_MOVE = declare(
    "energy_projects",
    "transformer_move",
    "planned,permitted,escorted,delivered,installed,cancelled",
    "energy_project_cargo:ref:energy_project_cargo:r reference:text:r "
    "voltage_kv:count:r weight_grams:grams:r escort_required:bool "
    "haulage_cents:cents move_on:date",
    transitions="planned>permitted planned>cancelled permitted>escorted "
    "escorted>delivered delivered>installed",
)
CABLE_DRUM_DELIVERY = declare(
    "energy_projects",
    "cable_drum_delivery",
    "planned,loaded,in_transit,delivered,returned",
    "energy_project_cargo:ref:energy_project_cargo:r code:text:r "
    "drum_count:count:r cable_metres:count drum_diameter_mm:mm "
    "freight_cents:cents deliver_on:date",
    transitions="planned>loaded loaded>in_transit in_transit>delivered in_transit>returned",
)
OFFSHORE_MODULE_LOADOUT = declare(
    "energy_projects",
    "offshore_module_loadout",
    "planned,ballasted,loaded,sailed,installed,aborted",
    "energy_project_cargo:ref:energy_project_cargo:r reference:text:r "
    "module_name:text:r deck_area_sqm:count ballast_tonnes:count "
    "loadout_cents:cents window_on:date",
    transitions="planned>ballasted planned>aborted ballasted>loaded loaded>sailed sailed>installed",
)
BATTERY_STORAGE_DELIVERY = declare(
    "energy_projects",
    "battery_storage_delivery",
    "planned,prepared,shipped,delivered,commissioned,quarantined",
    "energy_project_cargo:ref:energy_project_cargo:r code:text:r "
    "rack_count:count:r capacity_mwh:count charge_bp:bp hazmat_class:text "
    "freight_cents:cents eta_on:date",
    transitions="planned>prepared prepared>shipped shipped>delivered shipped>quarantined "
    "delivered>commissioned quarantined>delivered",
)
ENERGY_SITE_DELIVERY_SLOT = declare(
    "energy_projects",
    "energy_site_delivery_slot",
    "booked,confirmed,arrived,unloaded,missed,cancelled",
    "energy_project_cargo:ref:energy_project_cargo:r code:text:r "
    "gate_name:text:r vehicle_count:count escort_fee_cents:cents slot_on:date "
    "induction_complete:bool",
    transitions="booked>confirmed booked>cancelled confirmed>arrived confirmed>missed "
    "arrived>unloaded missed>confirmed",
)

ENTITIES = (
    ENERGY_PROJECT_CARGO,
    WIND_TURBINE_LIFT,
    SOLAR_MODULE_CONSIGNMENT,
    TRANSFORMER_MOVE,
    CABLE_DRUM_DELIVERY,
    OFFSHORE_MODULE_LOADOUT,
    BATTERY_STORAGE_DELIVERY,
    ENERGY_SITE_DELIVERY_SLOT,
)
