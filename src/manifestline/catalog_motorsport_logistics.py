"""Catalogue declarations: motorsport_logistics."""

from manifestline.declarations import declare

MOTORSPORT_CONSIGNMENT = declare(
    "motorsport_consignment",
    "booked,packed,shipped,at_circuit,returned,cancelled",
    "reference:text:r series:enum:formula|endurance|rally|motogp|touring:r "
    "cargo_kind:enum:race_car|spares|tyres|pit_equipment|fuel_rigs:r "
    "crate_count:count freight_cents:cents ship_on:date",
    transitions="booked>packed booked>cancelled packed>shipped shipped>at_circuit "
    "at_circuit>returned",
)
MOTORSPORT_CARNET = declare(
    "motorsport_carnet",
    "drafted,lodged,endorsed,discharged,expired",
    "motorsport_consignment:ref:motorsport_consignment:r code:text:r "
    "issuing_chamber:text:r vehicle_count:count border_crossings:count "
    "guarantee_cents:cents valid_until:date",
    transitions="drafted>lodged lodged>endorsed endorsed>discharged lodged>expired",
)
MOTORSPORT_TYRE_SET = declare(
    "motorsport_tyre_set",
    "allocated,shipped,fitted,returned,scrapped",
    "motorsport_consignment:ref:motorsport_consignment:r code:text:r "
    "compound:enum:soft|medium|hard|wet:r set_count:count tread_depth_mm:mm "
    "tyre_cents:cents fitted_on:date",
    transitions="allocated>shipped shipped>fitted fitted>returned returned>scrapped",
)
MOTORSPORT_PIT_KIT = declare(
    "motorsport_pit_kit",
    "prepared,sealed,loaded,unpacked,repacked",
    "motorsport_consignment:ref:motorsport_consignment:r code:text:r "
    "kit_kind:enum:jacks|wheel_guns|pit_wall|generators|data_racks:r "
    "case_count:count case_weight_grams:grams kit_cents:cents packed_on:date",
    transitions="prepared>sealed sealed>loaded loaded>unpacked unpacked>repacked",
)
MOTORSPORT_FUEL_RIG = declare(
    "motorsport_fuel_rig",
    "inspected,filled,sealed,delivered,emptied",
    "motorsport_consignment:ref:motorsport_consignment:r code:text:r "
    "fuel_grade:enum:e10|race_102|diesel|methanol:r drum_count:count "
    "litres_count:count ullage_bp:bp rig_cents:cents filled_on:date",
    transitions="inspected>filled filled>sealed sealed>delivered delivered>emptied",
)
MOTORSPORT_SPARES_CASE = declare(
    "motorsport_spares_case",
    "picked,checked,dispatched,received,restocked",
    "motorsport_consignment:ref:motorsport_consignment:r code:text:r "
    "part_family:enum:suspension|brakes|gearbox|bodywork|electronics:r "
    "part_count:count case_weight_grams:grams case_cents:cents dispatched_on:date",
    transitions="picked>checked checked>dispatched dispatched>received received>restocked",
)
MOTORSPORT_CATERING_LOAD = declare(
    "motorsport_catering_load",
    "planned,prepared,chilled,delivered,consumed",
    "motorsport_consignment:ref:motorsport_consignment:r code:text:r "
    "service_style:enum:buffet|hospitality|crew_meals:r covers_count:count "
    "coolbox_count:count catering_cents:cents service_on:date",
    transitions="planned>prepared prepared>chilled chilled>delivered delivered>consumed",
)
MOTORSPORT_RETURN_LEG = declare(
    "motorsport_return_leg",
    "scheduled,booked,loaded,in_transit,closed",
    "motorsport_consignment:ref:motorsport_consignment:r code:text:r "
    "return_mode:enum:air|sea|road:r pallet_count:count damage_count:count "
    "return_cents:cents departs_on:date",
    transitions="scheduled>booked booked>loaded loaded>in_transit in_transit>closed",
)
ENTITIES = (
    MOTORSPORT_CONSIGNMENT,
    MOTORSPORT_CARNET,
    MOTORSPORT_TYRE_SET,
    MOTORSPORT_PIT_KIT,
    MOTORSPORT_FUEL_RIG,
    MOTORSPORT_SPARES_CASE,
    MOTORSPORT_CATERING_LOAD,
    MOTORSPORT_RETURN_LEG,
)
