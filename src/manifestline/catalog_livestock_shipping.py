"""Catalogue declarations: livestock_shipping."""

from manifestline.declarations import declare

LIVESTOCK_CONSIGNMENT = declare(
    "livestock_consignment",
    "booked,loaded,in_transit,quarantined,delivered,cancelled",
    "reference:text:r species:enum:cattle|sheep|goats|pigs|horses:r "
    "route_mode:enum:sea|road|rail|air:r head_count:count freight_cents:cents load_on:date",
    transitions="booked>loaded booked>cancelled loaded>in_transit in_transit>quarantined "
    "in_transit>delivered quarantined>delivered",
)
LIVESTOCK_HEALTH_CERTIFICATE = declare(
    "livestock_health_certificate",
    "drafted,examined,issued,rejected",
    "livestock_consignment:ref:livestock_consignment:r code:text:r vet_name:text:r "
    "animal_count:count vaccination_bp:bp certificate_cents:cents examined_on:date",
    transitions="drafted>examined examined>issued examined>rejected",
)
LIVESTOCK_DECK_PLAN = declare(
    "livestock_deck_plan",
    "planned,fitted,inspected,loaded",
    "livestock_consignment:ref:livestock_consignment:r code:text:r deck_count:count "
    "pen_count:count bedding_grams:grams fitting_cents:cents fitted_on:date",
    transitions="planned>fitted fitted>inspected inspected>loaded",
)
LIVESTOCK_FEED_RESERVE = declare(
    "livestock_feed_reserve",
    "ordered,stored,issued,depleted",
    "livestock_consignment:ref:livestock_consignment:r code:text:r "
    "feed_kind:enum:hay|silage|concentrate|minerals:r reserve_grams:grams "
    "daily_ration_grams:grams reserve_cents:cents stored_on:date",
    transitions="ordered>stored stored>issued issued>depleted",
)
LIVESTOCK_WELFARE_INSPECTION = declare(
    "livestock_welfare_inspection",
    "scheduled,inspected,passed,failed,rectified",
    "livestock_consignment:ref:livestock_consignment:r code:text:r inspector_name:text:r "
    "mortality_bp:bp injury_count:count inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>rectified "
    "rectified>passed",
)
LIVESTOCK_QUARANTINE_HOLD = declare(
    "livestock_quarantine_hold",
    "imposed,observed,released,extended",
    "livestock_consignment:ref:livestock_consignment:r code:text:r station_name:text:r "
    "hold_days:count tested_count:count vet_present:bool hold_cents:cents imposed_on:date",
    transitions="imposed>observed observed>released observed>extended extended>observed",
)
LIVESTOCK_WATERING_LOG = declare(
    "livestock_watering_log",
    "planned,filled,checked,closed",
    "livestock_consignment:ref:livestock_consignment:r code:text:r tank_count:count "
    "water_grams:grams chlorination_bp:bp watering_cents:cents logged_on:date",
    transitions="planned>filled filled>checked checked>closed",
)
LIVESTOCK_DISEMBARKATION_RECORD = declare(
    "livestock_disembarkation_record",
    "berthed,unloading,counted,completed,disputed",
    "livestock_consignment:ref:livestock_consignment:r code:text:r berth_name:text:r "
    "landed_count:count short_count:count handling_cents:cents landed_on:date",
    transitions="berthed>unloading unloading>counted counted>completed counted>disputed "
    "disputed>completed",
)
ENTITIES = (
    LIVESTOCK_CONSIGNMENT,
    LIVESTOCK_HEALTH_CERTIFICATE,
    LIVESTOCK_DECK_PLAN,
    LIVESTOCK_FEED_RESERVE,
    LIVESTOCK_WELFARE_INSPECTION,
    LIVESTOCK_QUARANTINE_HOLD,
    LIVESTOCK_WATERING_LOG,
    LIVESTOCK_DISEMBARKATION_RECORD,
)
