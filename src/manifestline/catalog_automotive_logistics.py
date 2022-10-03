"""Catalogue declarations: automotive_logistics."""

from manifestline.declarations import declare

VEHICLE_SHIPMENT = declare(
    "automotive_logistics",
    "vehicle_shipment",
    "booked,loaded,in_transit,delivered,damaged,cancelled",
    "reference:text:r booking:ref:booking manufacturer:text:r model_range:text "
    "vehicle_count:count:r freight_cents:cents origin_port:text "
    "destination_port:text load_on:date",
    transitions="booked>loaded booked>cancelled loaded>in_transit in_transit>delivered "
    "in_transit>damaged damaged>delivered",
)
VEHICLE_UNIT = declare(
    "automotive_logistics",
    "vehicle_unit",
    "received,inspected,loaded,delivered,held",
    "vehicle_shipment:ref:vehicle_shipment:r code:text:r make_name:text:r "
    "model_name:text:r colour:text weight_grams:grams value_cents:cents "
    "received_on:date",
    transitions="received>inspected received>held inspected>loaded held>inspected loaded>delivered",
)
VEHICLE_DAMAGE_REPORT = declare(
    "automotive_logistics",
    "vehicle_damage_report",
    "reported,assessed,claimed,repaired,closed",
    "vehicle_unit:ref:vehicle_unit:r reference:text:r "
    "damage_type:enum:scratch|dent|glass|mechanical|water:r "
    "severity:enum:minor|major|critical:r labour_minutes:count repair_cents:cents "
    "reported_on:date",
    transitions="reported>assessed assessed>claimed assessed>repaired claimed>repaired "
    "repaired>closed",
)
CAR_CARRIER_VOYAGE = declare(
    "automotive_logistics",
    "car_carrier_voyage",
    "scheduled,loading,sailing,discharging,completed,cancelled",
    "code:text:r vessel_name:text:r carrier:ref:carrier capacity_vehicles:count "
    "loaded_vehicles:count freight_cents:cents sail_on:date",
    transitions="scheduled>loading scheduled>cancelled loading>sailing "
    "sailing>discharging discharging>completed",
)
COMPOUND_STORAGE = declare(
    "automotive_logistics",
    "compound_storage",
    "booked,stored,released,overdue",
    "vehicle_shipment:ref:vehicle_shipment:r code:text:r compound_name:text:r "
    "bay_count:count storage_cents:cents stored_on:date release_on:date",
    transitions="booked>stored stored>released stored>overdue overdue>released",
)
PDI_INSPECTION = declare(
    "automotive_logistics",
    "pdi_inspection",
    "scheduled,inspecting,passed,failed,rectified",
    "vehicle_unit:ref:vehicle_unit:r code:text:r inspector:text:r "
    "defect_count:count fee_cents:cents inspected_on:date",
    transitions="scheduled>inspecting inspecting>passed inspecting>failed "
    "failed>rectified rectified>passed",
)
PARTS_SHIPMENT = declare(
    "automotive_logistics",
    "parts_shipment",
    "packed,dispatched,in_transit,delivered,returned",
    "reference:text:r supplier_name:text:r part_number:text:r crate_count:count "
    "weight_grams:grams freight_cents:cents dispatch_on:date",
    transitions="packed>dispatched dispatched>in_transit in_transit>delivered in_transit>returned",
)
BATTERY_TRANSPORT_RECORD = declare(
    "automotive_logistics",
    "battery_transport_record",
    "declared,approved,loaded,delivered,rejected",
    "vehicle_shipment:ref:vehicle_shipment:r code:text:r "
    "chemistry:enum:lfp|nmc|nca:r charge_bp:bp pack_count:count "
    "handling_cents:cents declared_on:date",
    transitions="declared>approved declared>rejected approved>loaded loaded>delivered",
)

ENTITIES = (
    VEHICLE_SHIPMENT,
    VEHICLE_UNIT,
    VEHICLE_DAMAGE_REPORT,
    CAR_CARRIER_VOYAGE,
    COMPOUND_STORAGE,
    PDI_INSPECTION,
    PARTS_SHIPMENT,
    BATTERY_TRANSPORT_RECORD,
)
