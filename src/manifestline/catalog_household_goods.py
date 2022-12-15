"""Catalogue declarations: household_goods."""

from manifestline.declarations import declare

HOUSEHOLD_MOVE = declare(
    "household_goods",
    "household_move",
    "booked,surveyed,packed,in_transit,delivered,cancelled",
    "reference:text:r shipment:ref:shipment origin_city:text:r "
    "destination_city:text:r "
    "service_level:enum:door_to_door|port_to_port|storage_only:r "
    "carton_count:count:r freight_cents:cents survey_on:date move_on:date",
    transitions="booked>surveyed booked>cancelled surveyed>packed packed>in_transit "
    "in_transit>delivered",
)
HOUSEHOLD_SURVEY = declare(
    "household_goods",
    "household_survey",
    "scheduled,completed,quoted,expired",
    "household_move:ref:household_move:r code:text:r surveyor:text:r "
    "room_count:count:r estimated_cartons:count estimated_weight_grams:grams "
    "fee_cents:cents surveyed_on:date",
    transitions="scheduled>completed completed>quoted quoted>expired",
)
HOUSEHOLD_INVENTORY_ITEM = declare(
    "household_goods",
    "household_inventory_item",
    "listed,packed,loaded,delivered,missing",
    "household_move:ref:household_move:r code:text:r description:text:r "
    "room:enum:living|bedroom|kitchen|study|other:r quantity:count:r "
    "declared_value_cents:cents fragile:bool",
    transitions="listed>packed packed>loaded loaded>delivered loaded>missing missing>delivered",
)
HOUSEHOLD_PACKING_JOB = declare(
    "household_goods",
    "household_packing_job",
    "scheduled,packing,packed,quality_checked,cancelled",
    "household_move:ref:household_move:r code:text:r crew_lead:text:r "
    "crew_size:count:r carton_count:count material_cost_cents:cents "
    "packed_on:date",
    transitions="scheduled>packing packing>packed packed>quality_checked scheduled>cancelled",
)
HOUSEHOLD_STORAGE_BOOKING = declare(
    "household_goods",
    "household_storage_booking",
    "reserved,stored,retrieval_requested,released,cancelled",
    "household_move:ref:household_move:r code:text:r warehouse:text:r "
    "storage_months:count:r monthly_rate_cents:cents stored_on:date "
    "release_on:date",
    transitions="reserved>stored reserved>cancelled stored>retrieval_requested "
    "retrieval_requested>released",
)
HOUSEHOLD_DELIVERY_APPOINTMENT = declare(
    "household_goods",
    "household_delivery_appointment",
    "booked,crew_assigned,delivering,completed,failed",
    "household_move:ref:household_move:r code:text:r delivery_address:text:r "
    "crew_size:count:r unpacking_included:bool fee_cents:cents "
    "appointment_on:date",
    transitions="booked>crew_assigned crew_assigned>delivering delivering>completed "
    "delivering>failed failed>booked",
)
HOUSEHOLD_CUSTOMS_DECLARATION = declare(
    "household_goods",
    "household_customs_declaration",
    "drafted,submitted,cleared,held,rejected",
    "household_move:ref:household_move:r code:text:r origin_country:text:r "
    "destination_country:text:r used_goods_bp:bp duty_cents:cents "
    "submitted_on:date",
    transitions="drafted>submitted submitted>cleared submitted>held held>cleared "
    "submitted>rejected",
)
HOUSEHOLD_INSURANCE_VALUATION = declare(
    "household_goods",
    "household_insurance_valuation",
    "drafted,valued,insured,claim_open,closed",
    "household_move:ref:household_move:r code:text:r "
    "total_value_cents:cents:r premium_bp:bp premium_cents:cents "
    "valued_on:date",
    transitions="drafted>valued valued>insured insured>claim_open insured>closed claim_open>closed",
)

ENTITIES = (
    HOUSEHOLD_MOVE,
    HOUSEHOLD_SURVEY,
    HOUSEHOLD_INVENTORY_ITEM,
    HOUSEHOLD_PACKING_JOB,
    HOUSEHOLD_STORAGE_BOOKING,
    HOUSEHOLD_DELIVERY_APPOINTMENT,
    HOUSEHOLD_CUSTOMS_DECLARATION,
    HOUSEHOLD_INSURANCE_VALUATION,
)
