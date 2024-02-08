"""Catalogue declarations: cement_aggregates."""

from manifestline.declarations import declare

CEMENT_CONSIGNMENT = declare(
    "cement_consignment",
    "booked,batched,loaded,in_transit,delivered,cancelled",
    "reference:text:r material:enum:cement|aggregate|sand|gravel|ready_mix:r "
    "grade:enum:c25|c30|c40|m20:r load_grams:grams freight_cents:cents pour_on:date",
    transitions="booked>batched booked>cancelled batched>loaded loaded>in_transit "
    "in_transit>delivered",
)
CEMENT_SILO_ALLOCATION = declare(
    "cement_silo_allocation",
    "reserved,filled,drawn,depleted",
    "cement_consignment:ref:cement_consignment:r code:text:r silo_name:text:r "
    "capacity_grams:grams allocated_grams:grams handling_cents:cents allocated_on:date",
    transitions="reserved>filled filled>drawn drawn>depleted",
)
AGGREGATE_QUARRY_DISPATCH = declare(
    "aggregate_quarry_dispatch",
    "scheduled,crushed,screened,loaded,dispatched,cancelled",
    "cement_consignment:ref:cement_consignment:r code:text:r quarry_name:text:r "
    "stone_size_mm:mm truck_count:count dispatch_cents:cents dispatch_on:date",
    transitions="scheduled>crushed scheduled>cancelled crushed>screened screened>loaded "
    "loaded>dispatched",
)
CEMENT_MIXER_ROTATION = declare(
    "cement_mixer_rotation",
    "planned,assigned,rotating,washed,returned",
    "cement_consignment:ref:cement_consignment:r code:text:r "
    "mix_type:enum:standard|high_strength|self_compacting|fibre:r mixer_count:count "
    "rotation_minutes:count hire_cents:cents rotation_on:date",
    transitions="planned>assigned assigned>rotating rotating>washed washed>returned",
)
AGGREGATE_QUALITY_TEST = declare(
    "aggregate_quality_test",
    "sampled,tested,passed,failed,retested",
    "cement_consignment:ref:cement_consignment:r code:text:r "
    "test_type:enum:slump|compressive|sieve|moisture:r sample_grams:grams result_bp:bp "
    "test_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed",
)
CEMENT_BAGGING_RUN = declare(
    "cement_bagging_run",
    "queued,bagging,palletised,stored,shipped",
    "cement_consignment:ref:cement_consignment:r code:text:r bag_count:count "
    "bag_weight_grams:grams pallet_count:count bagging_cents:cents bagged_on:date",
    transitions="queued>bagging bagging>palletised palletised>stored stored>shipped",
)
AGGREGATE_WEIGHBRIDGE_TICKET = declare(
    "aggregate_weighbridge_ticket",
    "issued,weighed,verified,closed,disputed",
    "cement_consignment:ref:cement_consignment:r code:text:r vehicle_plate:text:r "
    "gross_grams:grams tare_grams:grams weighing_cents:cents weighed_on:date",
    transitions="issued>weighed weighed>verified verified>closed verified>disputed disputed>closed",
)
CEMENT_POUR_SCHEDULE = declare(
    "cement_pour_schedule",
    "proposed,confirmed,pouring,cured,completed,cancelled",
    "cement_consignment:ref:cement_consignment:r code:text:r site_name:text:r pump_count:count "
    "pour_cubic_metres:count pour_cents:cents pour_starts_on:date",
    transitions="proposed>confirmed proposed>cancelled confirmed>pouring pouring>cured "
    "cured>completed",
)

ENTITIES = (
    CEMENT_CONSIGNMENT,
    CEMENT_SILO_ALLOCATION,
    AGGREGATE_QUARRY_DISPATCH,
    CEMENT_MIXER_ROTATION,
    AGGREGATE_QUALITY_TEST,
    CEMENT_BAGGING_RUN,
    AGGREGATE_WEIGHBRIDGE_TICKET,
    CEMENT_POUR_SCHEDULE,
)
