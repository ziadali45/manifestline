"""Catalogue declarations: inland_container_depot."""

from manifestline.declarations import declare

INLAND_DEPOT_CONSIGNMENT = declare(
    "inland_depot_consignment",
    "booked,received,stored,released,dispatched,cancelled",
    "reference:text:r container_kind:enum:dry|reefer|open_top|flat_rack|tank:r "
    "transport_mode:enum:rail|road|barge:r container_count:count freight_cents:cents "
    "arrival_on:date",
    transitions="booked>received booked>cancelled received>stored stored>released "
    "released>dispatched",
)
INLAND_DEPOT_GATE_MOVE = declare(
    "inland_depot_gate_move",
    "scheduled,checked_in,unloaded,checked_out,refused",
    "inland_depot_consignment:ref:inland_depot_consignment:r code:text:r gate_name:text:r "
    "slot_count:count dwell_bp:bp gate_cents:cents moved_on:date",
    transitions="scheduled>checked_in checked_in>unloaded checked_in>refused unloaded>checked_out",
)
INLAND_DEPOT_YARD_SLOT = declare(
    "inland_depot_yard_slot",
    "allocated,occupied,inspected,released,blocked",
    "inland_depot_consignment:ref:inland_depot_consignment:r code:text:r "
    "block_name:text:r capacity_count:count clearance_mm:mm slot_cents:cents "
    "allocated_on:date",
    transitions="allocated>occupied occupied>inspected inspected>released inspected>blocked "
    "blocked>released",
)
INLAND_DEPOT_LIFT = declare(
    "inland_depot_lift",
    "planned,lifted,placed,completed,aborted",
    "inland_depot_consignment:ref:inland_depot_consignment:r code:text:r "
    "crane_kind:enum:reach_stacker|gantry|forklift|mobile_crane:r lift_count:count "
    "load_grams:grams lift_cents:cents lifted_on:date",
    transitions="planned>lifted planned>aborted lifted>placed placed>completed",
)
INLAND_DEPOT_CUSTOMS_HOLD = declare(
    "inland_depot_customs_hold",
    "placed,examined,cleared,seized,released",
    "inland_depot_consignment:ref:inland_depot_consignment:r code:text:r "
    "hold_reason:enum:documentation|scanning|duty|sanitary:r document_count:count "
    "examination_bp:bp hold_cents:cents placed_on:date",
    transitions="placed>examined examined>cleared examined>seized cleared>released",
)
INLAND_DEPOT_REEFER_CHECK = declare(
    "inland_depot_reefer_check",
    "scheduled,plugged,monitored,alarmed,unplugged",
    "inland_depot_consignment:ref:inland_depot_consignment:r code:text:r "
    "probe_count:count excursion_bp:bp plug_count:count check_cents:cents checked_on:date",
    transitions="scheduled>plugged plugged>monitored monitored>alarmed alarmed>monitored "
    "monitored>unplugged",
)
INLAND_DEPOT_REPAIR_ESTIMATE = declare(
    "inland_depot_repair_estimate",
    "drafted,approved,in_repair,completed,rejected",
    "inland_depot_consignment:ref:inland_depot_consignment:r code:text:r "
    "damage_kind:enum:dent|hole|door|floor|corner_post:r panel_count:count "
    "steel_grams:grams estimate_cents:cents estimated_on:date",
    transitions="drafted>approved drafted>rejected approved>in_repair in_repair>completed",
)
INLAND_DEPOT_STORAGE_INVOICE = declare(
    "inland_depot_storage_invoice",
    "drafted,issued,paid,overdue,waived",
    "inland_depot_consignment:ref:inland_depot_consignment:r code:text:r "
    "storage_day_count:count free_day_count:count occupancy_bp:bp storage_cents:cents "
    "issued_on:date",
    transitions="drafted>issued issued>paid issued>overdue overdue>paid overdue>waived",
)
ENTITIES = (
    INLAND_DEPOT_CONSIGNMENT,
    INLAND_DEPOT_GATE_MOVE,
    INLAND_DEPOT_YARD_SLOT,
    INLAND_DEPOT_LIFT,
    INLAND_DEPOT_CUSTOMS_HOLD,
    INLAND_DEPOT_REEFER_CHECK,
    INLAND_DEPOT_REPAIR_ESTIMATE,
    INLAND_DEPOT_STORAGE_INVOICE,
)
