"""Catalogue declarations: rail_wagon_leasing."""

from manifestline.declarations import declare

RAIL_WAGON_LEASE = declare(
    "rail_wagon_lease",
    "booked,inspected,accepted,in_service,returned,cancelled",
    "reference:text:r wagon_kind:enum:tank|hopper|flat|boxcar|gondola:r "
    "lease_term:enum:spot|annual|multi_year:r wagon_count:count "
    "freight_cents:cents ship_on:date",
    transitions="booked>inspected booked>cancelled inspected>accepted accepted>in_service "
    "in_service>returned",
)
RAIL_WAGON_INSPECTION = declare(
    "rail_wagon_inspection",
    "scheduled,inspected,passed,failed,rectified",
    "rail_wagon_lease:ref:rail_wagon_lease:r code:text:r depot_name:text:r "
    "bogie_count:count defect_count:count inspection_cents:cents "
    "inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>rectified "
    "rectified>passed",
)
RAIL_WAGON_MAINTENANCE_JOB = declare(
    "rail_wagon_maintenance_job",
    "planned,in_workshop,completed,overdue,cancelled",
    "rail_wagon_lease:ref:rail_wagon_lease:r code:text:r "
    "job_kind:enum:brake|wheel|body:r parts_count:count maintenance_cents:cents "
    "started_on:date",
    transitions="planned>in_workshop planned>cancelled in_workshop>completed "
    "in_workshop>overdue overdue>completed",
)
RAIL_WAGON_HIRE_INVOICE = declare(
    "rail_wagon_hire_invoice",
    "drafted,issued,paid,disputed,credited",
    "rail_wagon_lease:ref:rail_wagon_lease:r code:text:r billing_period:text:r "
    "hire_day_count:count invoice_cents:cents issued_on:date",
    transitions="drafted>issued issued>paid issued>disputed disputed>credited",
)
RAIL_WAGON_RELOCATION = declare(
    "rail_wagon_relocation",
    "planned,coupled,in_transit,arrived,uncoupled",
    "rail_wagon_lease:ref:rail_wagon_lease:r code:text:r route_name:text:r "
    "shunting_count:count relocation_cents:cents moved_on:date",
    transitions="planned>coupled coupled>in_transit in_transit>arrived arrived>uncoupled",
)
RAIL_WAGON_DAMAGE_REPORT = declare(
    "rail_wagon_damage_report",
    "reported,assessed,charged,waived,repaired",
    "rail_wagon_lease:ref:rail_wagon_lease:r code:text:r "
    "cause:enum:derailment|loading|vandalism:r damage_count:count "
    "repair_cents:cents reported_on:date",
    transitions="reported>assessed assessed>charged assessed>waived charged>repaired "
    "waived>repaired",
)
RAIL_WAGON_CLEANING_CERTIFICATE = declare(
    "rail_wagon_cleaning_certificate",
    "booked,cleaned,inspected,certified,rejected",
    "rail_wagon_lease:ref:rail_wagon_lease:r code:text:r "
    "cleaning_kind:enum:wash|steam|chemical:r residue_bp:bp cleaning_cents:cents "
    "cleaned_on:date",
    transitions="booked>cleaned cleaned>inspected inspected>certified inspected>rejected",
)
RAIL_WAGON_AVAILABILITY_SLOT = declare(
    "rail_wagon_availability_slot",
    "offered,reserved,confirmed,released,expired",
    "rail_wagon_lease:ref:rail_wagon_lease:r code:text:r slot_count:count "
    "idle_day_count:count reservation_cents:cents offered_on:date",
    transitions="offered>reserved reserved>confirmed reserved>released offered>expired",
)
ENTITIES = (
    RAIL_WAGON_LEASE,
    RAIL_WAGON_INSPECTION,
    RAIL_WAGON_MAINTENANCE_JOB,
    RAIL_WAGON_HIRE_INVOICE,
    RAIL_WAGON_RELOCATION,
    RAIL_WAGON_DAMAGE_REPORT,
    RAIL_WAGON_CLEANING_CERTIFICATE,
    RAIL_WAGON_AVAILABILITY_SLOT,
)
