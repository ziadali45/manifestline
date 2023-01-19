"""Catalogue declarations: machinery_equipment."""

from manifestline.declarations import declare

MACHINERY_SHIPMENT = declare(
    "machinery_equipment",
    "machinery_shipment",
    "booked,crated,in_transit,delivered,held,returned",
    "reference:text:r shipment:ref:shipment "
    "machine_type:enum:lathe|press|generator|excavator|packaging_line:r "
    "manufacturer:text:r unit_count:count:r weight_grams:grams "
    "freight_cents:cents dispatch_on:date oversize:bool",
    transitions="booked>crated booked>held crated>in_transit in_transit>delivered "
    "in_transit>held held>crated held>returned",
)
MACHINERY_CRATING_JOB = declare(
    "machinery_equipment",
    "machinery_crating_job",
    "planned,building,packed,inspected,rework,completed",
    "machinery_shipment:ref:machinery_shipment:r code:text:r "
    "crate_count:count:r timber_grade:text crating_cents:cents crated_on:date "
    "moisture_barrier:bool",
    transitions="planned>building building>packed packed>inspected inspected>completed "
    "inspected>rework rework>building",
)
MACHINERY_INSTALLATION_JOB = declare(
    "machinery_equipment",
    "machinery_installation_job",
    "scheduled,installing,commissioning,accepted,delayed",
    "machinery_shipment:ref:machinery_shipment:r code:text:r site_name:text:r "
    "engineer_name:text:r day_count:count installation_cents:cents "
    "starts_on:date",
    transitions="scheduled>installing installing>commissioning installing>delayed "
    "commissioning>accepted delayed>installing",
)
MACHINERY_SPARE_PARTS_KIT = declare(
    "machinery_equipment",
    "machinery_spare_parts_kit",
    "assembling,packed,shipped,delivered,short",
    "machinery_shipment:ref:machinery_shipment:r code:text:r kit_name:text:r "
    "part_count:count:r weight_grams:grams value_cents:cents packed_on:date",
    transitions="assembling>packed assembling>short packed>shipped shipped>delivered "
    "short>assembling",
)
MACHINERY_ACCEPTANCE_TEST = declare(
    "machinery_equipment",
    "machinery_acceptance_test",
    "planned,running,passed,failed,closed",
    "machinery_shipment:ref:machinery_shipment:r code:text:r test_name:text:r "
    "run_count:count:r pass_bp:bp fee_cents:cents tested_on:date "
    "witnessed:bool",
    transitions="planned>running running>passed running>failed passed>closed failed>closed",
)
MACHINERY_WARRANTY_CLAIM = declare(
    "machinery_equipment",
    "machinery_warranty_claim",
    "raised,diagnosing,approved,repaired,refused",
    "machinery_shipment:ref:machinery_shipment:r code:text:r "
    "fault:enum:motor|hydraulic|electrical|structural:r downtime_hours:count "
    "claim_cents:cents raised_on:date",
    transitions="raised>diagnosing diagnosing>approved diagnosing>refused approved>repaired",
)
MACHINERY_RIGGING_JOB = declare(
    "machinery_equipment",
    "machinery_rigging_job",
    "planned,rigging,lifted,set_down,cancelled",
    "machinery_shipment:ref:machinery_shipment:r code:text:r "
    "rigger_name:text:r sling_count:count:r crane_capacity_grams:grams "
    "rigging_cents:cents rigged_on:date",
    transitions="planned>rigging planned>cancelled rigging>lifted lifted>set_down",
)
MACHINERY_DIMENSION_SURVEY = declare(
    "machinery_equipment",
    "machinery_dimension_survey",
    "requested,measuring,reported,disputed,closed",
    "machinery_shipment:ref:machinery_shipment:r code:text:r length_mm:mm:r "
    "width_mm:mm height_mm:mm survey_fee_cents:cents surveyed_on:date",
    transitions="requested>measuring measuring>reported measuring>disputed "
    "reported>closed disputed>closed",
)

ENTITIES = (
    MACHINERY_SHIPMENT,
    MACHINERY_CRATING_JOB,
    MACHINERY_INSTALLATION_JOB,
    MACHINERY_SPARE_PARTS_KIT,
    MACHINERY_ACCEPTANCE_TEST,
    MACHINERY_WARRANTY_CLAIM,
    MACHINERY_RIGGING_JOB,
    MACHINERY_DIMENSION_SURVEY,
)
