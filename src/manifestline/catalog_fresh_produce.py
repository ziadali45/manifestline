"""Catalogue declarations: fresh_produce."""

from manifestline.declarations import declare

PRODUCE_SHIPMENT = declare(
    "fresh_produce",
    "produce_shipment",
    "requested,confirmed,in_transit,delivered,cancelled",
    "reference:text:r booking:ref:booking container:ref:container "
    "commodity:text:r variety:text harvest_on:date freight_cents:cents "
    "load_on:date",
    transitions="requested>confirmed requested>cancelled confirmed>in_transit "
    "confirmed>cancelled in_transit>delivered",
)
PRODUCE_HARVEST_LOT = declare(
    "fresh_produce",
    "produce_harvest_lot",
    "registered,graded,packed,shipped,rejected",
    "produce_shipment:ref:produce_shipment:r code:text:r grower_name:text:r "
    "field_code:text harvested_on:date:r crate_count:count:r net_grams:grams",
    transitions="registered>graded registered>rejected graded>packed packed>shipped",
)
PACKHOUSE_GRADING_RECORD = declare(
    "fresh_produce",
    "packhouse_grading_record",
    "scheduled,grading,completed,disputed",
    "produce_shipment:ref:produce_shipment:r code:text:r grader:text:r "
    "grade:enum:premium|standard|processing|reject:r sampled_count:count "
    "rejected_count:count fee_cents:cents graded_on:date",
    transitions="scheduled>grading grading>completed grading>disputed disputed>completed",
)
PRODUCE_PRECOOLING_RECORD = declare(
    "fresh_produce",
    "produce_precooling_record",
    "scheduled,cooling,reached_target,failed",
    "produce_shipment:ref:produce_shipment:r code:text:r "
    "target_celsius:text:r started_on:date duration_minutes:count "
    "energy_kwh:count cost_cents:cents",
    transitions="scheduled>cooling cooling>reached_target cooling>failed",
)
SHELF_LIFE_ASSESSMENT = declare(
    "fresh_produce",
    "shelf_life_assessment",
    "opened,assessed,flagged,closed",
    "produce_shipment:ref:produce_shipment:r reference:text:r assessor:text:r "
    "remaining_days:count:r ripeness_bp:bp assessed_on:date "
    "assessment_cents:cents",
    transitions="opened>assessed opened>flagged assessed>closed flagged>closed",
)
PRODUCE_QUALITY_CLAIM = declare(
    "fresh_produce",
    "produce_quality_claim",
    "raised,investigating,settled,rejected,closed",
    "produce_shipment:ref:produce_shipment:r reference:text:r "
    "defect:enum:bruising|mould|overripe|undersize|contamination:r "
    "affected_crates:count:r claim_cents:cents detected_on:date",
    transitions="raised>investigating raised>rejected investigating>settled "
    "investigating>rejected settled>closed",
)
ETHYLENE_CONTROL_RECORD = declare(
    "fresh_produce",
    "ethylene_control_record",
    "scheduled,installed,monitoring,removed",
    "produce_shipment:ref:produce_shipment:r code:text:r "
    "method:enum:scrubber|ventilation|absorber_sachet:r "
    "ethylene_ppm_tenths:count replaced_on:date cost_cents:cents",
    transitions="scheduled>installed installed>monitoring monitoring>removed",
)
PRODUCE_DISPATCH_NOTE = declare(
    "fresh_produce",
    "produce_dispatch_note",
    "drafted,dispatched,arrived,closed",
    "produce_shipment:ref:produce_shipment:r reference:text:r "
    "vehicle_plate:text:r dispatched_on:date:r crate_count:count "
    "seal_number:text dispatch_cents:cents",
    transitions="drafted>dispatched dispatched>arrived arrived>closed",
)

ENTITIES = (
    PRODUCE_SHIPMENT,
    PRODUCE_HARVEST_LOT,
    PACKHOUSE_GRADING_RECORD,
    PRODUCE_PRECOOLING_RECORD,
    SHELF_LIFE_ASSESSMENT,
    PRODUCE_QUALITY_CLAIM,
    ETHYLENE_CONTROL_RECORD,
    PRODUCE_DISPATCH_NOTE,
)
