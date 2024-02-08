"""Catalogue declarations: yacht_transport."""

from manifestline.declarations import declare

YACHT_SHIPMENT = declare(
    "yacht_shipment",
    "booked,prepared,loaded,in_transit,delivered,cancelled",
    "reference:text:r vessel_type:enum:sailing_yacht|motor_yacht|catamaran|superyacht:r "
    "hull_material:enum:grp|aluminium|steel|carbon:r length_mm:mm beam_mm:mm "
    "displacement_grams:grams freight_cents:cents sail_on:date",
    transitions="booked>prepared booked>cancelled prepared>loaded prepared>cancelled "
    "loaded>in_transit in_transit>delivered",
)
YACHT_CRADLE_PLAN = declare(
    "yacht_cradle_plan",
    "proposed,designed,fabricated,fitted,removed",
    "yacht_shipment:ref:yacht_shipment:r code:text:r "
    "cradle_type:enum:steel_frame|timber_bunk|adjustable_stand:r support_count:count "
    "pad_count:count cradle_cents:cents fitted_on:date",
    transitions="proposed>designed designed>fabricated fabricated>fitted fitted>removed",
)
YACHT_RIGGING_PLAN = declare(
    "yacht_rigging_plan",
    "assessed,dismantled,wrapped,stowed,reassembled",
    "yacht_shipment:ref:yacht_shipment:r code:text:r "
    "rig_scope:enum:mast_only|full_rig|sails_only:r mast_length_mm:mm spar_count:count "
    "rigging_cents:cents dismantled_on:date",
    transitions="assessed>dismantled dismantled>wrapped wrapped>stowed stowed>reassembled",
)
YACHT_MARINE_SURVEY = declare(
    "yacht_marine_survey",
    "instructed,inspected,reported,accepted,queried",
    "yacht_shipment:ref:yacht_shipment:r code:text:r "
    "survey_scope:enum:hull|machinery|full_condition|valuation:r defect_count:count "
    "moisture_bp:bp survey_cents:cents surveyed_on:date",
    transitions="instructed>inspected inspected>reported reported>accepted reported>queried "
    "queried>reported",
)
YACHT_CUSTOMS_ENTRY = declare(
    "yacht_customs_entry",
    "drafted,lodged,examined,released,held",
    "yacht_shipment:ref:yacht_shipment:r code:text:r "
    "regime:enum:temporary_admission|permanent_import|transit|re_export:r "
    "declared_value_cents:cents duty_bp:bp entry_cents:cents lodged_on:date",
    transitions="drafted>lodged lodged>examined examined>released examined>held held>examined",
)
YACHT_BERTH_BOOKING = declare(
    "yacht_berth_booking",
    "requested,reserved,occupied,vacated,cancelled",
    "yacht_shipment:ref:yacht_shipment:r code:text:r marina_name:text:r berth_length_mm:mm "
    "shore_power_amps:count berth_cents:cents arrives_on:date",
    transitions="requested>reserved requested>cancelled reserved>occupied "
    "reserved>cancelled occupied>vacated",
)
YACHT_CREW_DELIVERY = declare(
    "yacht_crew_delivery",
    "planned,crewed,underway,arrived,aborted",
    "yacht_shipment:ref:yacht_shipment:r code:text:r skipper_name:text:r crew_count:count "
    "passage_days:count delivery_cents:cents departs_on:date",
    transitions="planned>crewed crewed>underway underway>arrived underway>aborted",
)
YACHT_HANDOVER_INSPECTION = declare(
    "yacht_handover_inspection",
    "scheduled,walked_through,snagged,signed_off",
    "yacht_shipment:ref:yacht_shipment:r code:text:r "
    "condition:enum:pristine|minor_wear|damage_noted:r snag_count:count fuel_bp:bp "
    "handover_cents:cents inspected_on:date",
    transitions="scheduled>walked_through walked_through>snagged walked_through>signed_off "
    "snagged>signed_off",
)

ENTITIES = (
    YACHT_SHIPMENT,
    YACHT_CRADLE_PLAN,
    YACHT_RIGGING_PLAN,
    YACHT_MARINE_SURVEY,
    YACHT_CUSTOMS_ENTRY,
    YACHT_BERTH_BOOKING,
    YACHT_CREW_DELIVERY,
    YACHT_HANDOVER_INSPECTION,
)
