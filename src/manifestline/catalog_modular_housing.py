"""Catalogue declarations: modular_housing."""

from manifestline.declarations import declare

MODULAR_HOME_SHIPMENT = declare(
    "modular_home_shipment",
    "booked,fabricated,dispatched,in_transit,delivered,cancelled",
    "reference:text:r home_type:enum:detached|semi_detached|terraced|apartment_block|annexe:r "
    "module_count:count module_length_mm:mm freight_cents:cents dispatch_on:date",
    transitions="booked>fabricated booked>cancelled fabricated>dispatched "
    "dispatched>in_transit in_transit>delivered",
)
MODULAR_MODULE_MANIFEST = declare(
    "modular_module_manifest",
    "drafted,itemised,checked,sealed",
    "modular_home_shipment:ref:modular_home_shipment:r code:text:r "
    "room_type:enum:kitchen|bathroom|bedroom|living|plant_room:r fixture_count:count "
    "module_weight_grams:grams manifest_cents:cents sealed_on:date",
    transitions="drafted>itemised itemised>checked checked>sealed",
)
MODULAR_FOUNDATION_READINESS = declare(
    "modular_foundation_readiness",
    "booked,surveyed,ready,not_ready,remedied",
    "modular_home_shipment:ref:modular_home_shipment:r code:text:r "
    "foundation_type:enum:strip|raft|pile|screw_pile:r level_tolerance_mm:mm anchor_count:count "
    "readiness_cents:cents surveyed_on:date",
    transitions="booked>surveyed surveyed>ready surveyed>not_ready not_ready>remedied "
    "remedied>surveyed",
)
MODULAR_SET_DAY_PLAN = declare(
    "modular_set_day_plan",
    "drafted,briefed,lifting,set,weather_delayed",
    "modular_home_shipment:ref:modular_home_shipment:r code:text:r lift_sequence:text:r "
    "crane_hours:count crew_count:count set_cents:cents set_on:date",
    transitions="drafted>briefed briefed>lifting briefed>weather_delayed lifting>set "
    "weather_delayed>briefed",
)
MODULAR_ESCORT_PERMIT = declare(
    "modular_escort_permit",
    "applied,approved,escorted,completed,refused",
    "modular_home_shipment:ref:modular_home_shipment:r code:text:r "
    "route_class:enum:abnormal_load|wide_load|long_load|standard:r escort_vehicles:count "
    "route_kilometres:count permit_cents:cents valid_on:date",
    transitions="applied>approved applied>refused approved>escorted escorted>completed",
)
MODULAR_UTILITY_HOOKUP = declare(
    "modular_utility_hookup",
    "requested,booked,connected,certified,failed",
    "modular_home_shipment:ref:modular_home_shipment:r code:text:r "
    "utility:enum:water|electricity|drainage|broadband|heating:r meter_reading_count:count "
    "trench_length_mm:mm hookup_cents:cents connected_on:date",
    transitions="requested>booked booked>connected connected>certified connected>failed "
    "failed>booked",
)
MODULAR_WEATHERPROOFING_CHECK = declare(
    "modular_weatherproofing_check",
    "scheduled,inspected,sealed,leak_found,resealed",
    "modular_home_shipment:ref:modular_home_shipment:r code:text:r "
    "membrane_type:enum:epdm|bitumen|liquid_applied|standing_seam:r joint_count:count "
    "moisture_bp:bp weatherproofing_cents:cents checked_on:date",
    transitions="scheduled>inspected inspected>sealed inspected>leak_found "
    "leak_found>resealed resealed>sealed",
)
MODULAR_HANDOVER_PACK = declare(
    "modular_handover_pack",
    "compiled,reviewed,issued,acknowledged",
    "modular_home_shipment:ref:modular_home_shipment:r code:text:r warranty_years:count "
    "manual_count:count key_count:count handover_cents:cents issued_on:date",
    transitions="compiled>reviewed reviewed>issued issued>acknowledged",
)

ENTITIES = (
    MODULAR_HOME_SHIPMENT,
    MODULAR_MODULE_MANIFEST,
    MODULAR_FOUNDATION_READINESS,
    MODULAR_SET_DAY_PLAN,
    MODULAR_ESCORT_PERMIT,
    MODULAR_UTILITY_HOOKUP,
    MODULAR_WEATHERPROOFING_CHECK,
    MODULAR_HANDOVER_PACK,
)
