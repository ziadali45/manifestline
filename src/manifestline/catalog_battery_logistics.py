"""Catalogue declarations: battery_logistics."""

from manifestline.declarations import declare

TRACTION_BATTERY_CONSIGNMENT = declare(
    "traction_battery_consignment",
    "booked,inspected,packed,in_transit,delivered,cancelled",
    "reference:text:r chemistry:enum:lfp|nmc|nca|lto|sodium_ion:r "
    "form_factor:enum:cell|module|pack|rack:r unit_count:count freight_cents:cents "
    "ship_on:date",
    transitions="booked>inspected booked>cancelled inspected>packed packed>in_transit "
    "in_transit>delivered",
)
TRACTION_BATTERY_SOC_CHECK = declare(
    "traction_battery_soc_check",
    "scheduled,measured,adjusted,certified",
    "traction_battery_consignment:ref:traction_battery_consignment:r code:text:r "
    "pack_count:count target_soc_bp:bp measured_soc_bp:bp check_cents:cents "
    "measured_on:date",
    transitions="scheduled>measured measured>adjusted adjusted>certified",
)
TRACTION_BATTERY_THERMAL_CASE = declare(
    "traction_battery_thermal_case",
    "prepared,lined,packed,sealed,opened",
    "traction_battery_consignment:ref:traction_battery_consignment:r code:text:r "
    "case_kind:enum:steel|aluminium|composite|timber:r insulation_mm:mm "
    "vent_count:count case_cents:cents packed_on:date",
    transitions="prepared>lined lined>packed packed>sealed sealed>opened",
)
TRACTION_BATTERY_QUARANTINE = declare(
    "traction_battery_quarantine",
    "reported,isolated,assessed,disposed,released",
    "traction_battery_consignment:ref:traction_battery_consignment:r code:text:r "
    "damage_kind:enum:swelling|leak|thermal_event|crush|water_ingress:r "
    "quarantined_units:count sensor_count:count quarantine_cents:cents "
    "isolated_on:date",
    transitions="reported>isolated isolated>assessed assessed>disposed assessed>released",
)
TRACTION_BATTERY_RECYCLING_BATCH = declare(
    "traction_battery_recycling_batch",
    "collected,sorted,discharged,shredded,refined",
    "traction_battery_consignment:ref:traction_battery_consignment:r code:text:r "
    "recycler_name:text:r batch_weight_grams:grams recovery_bp:bp "
    "recycling_cents:cents collected_on:date",
    transitions="collected>sorted sorted>discharged discharged>shredded shredded>refined",
)
TRACTION_BATTERY_SECOND_LIFE = declare(
    "traction_battery_second_life",
    "booked,tested,graded,redeployed,rejected",
    "traction_battery_consignment:ref:traction_battery_consignment:r code:text:r "
    "grade:enum:a|b|c|reject:r module_count:count capacity_bp:bp "
    "assessment_cents:cents tested_on:date",
    transitions="booked>tested tested>graded graded>redeployed graded>rejected",
)
TRACTION_BATTERY_FIRE_KIT = declare(
    "traction_battery_fire_kit",
    "stocked,inspected,deployed,refilled",
    "traction_battery_consignment:ref:traction_battery_consignment:r code:text:r "
    "agent:enum:aerosol|foam|vermiculite|water_mist:r canister_count:count "
    "blanket_length_mm:mm kit_cents:cents inspected_on:date",
    transitions="stocked>inspected inspected>deployed deployed>refilled",
)
TRACTION_BATTERY_RETURN_SHIPMENT = declare(
    "traction_battery_return_shipment",
    "authorised,collected,in_transit,received,credited",
    "traction_battery_consignment:ref:traction_battery_consignment:r code:text:r "
    "return_reason:enum:warranty|recall|end_of_life|exchange:r pallet_count:count "
    "refund_bp:bp return_cents:cents collected_on:date",
    transitions="authorised>collected collected>in_transit in_transit>received received>credited",
)
ENTITIES = (
    TRACTION_BATTERY_CONSIGNMENT,
    TRACTION_BATTERY_SOC_CHECK,
    TRACTION_BATTERY_THERMAL_CASE,
    TRACTION_BATTERY_QUARANTINE,
    TRACTION_BATTERY_RECYCLING_BATCH,
    TRACTION_BATTERY_SECOND_LIFE,
    TRACTION_BATTERY_FIRE_KIT,
    TRACTION_BATTERY_RETURN_SHIPMENT,
)
