"""Catalogue declarations: towage."""

from manifestline.declarations import declare

TOWAGE_JOB = declare(
    "towage_job",
    "booked,dispatched,connected,towing,berthed,cancelled",
    "reference:text:r vessel_name:text:r tug_name:text:r "
    "tow_kind:enum:harbour|coastal|ocean|escort:r "
    "bollard_pull_tonnes:count towage_cents:cents tow_on:date "
    "booking:ref:booking",
    transitions="booked>dispatched booked>cancelled dispatched>connected "
    "connected>towing towing>berthed",
)
TUG_DISPATCH = declare(
    "tug_dispatch",
    "ordered,underway,arrived,released,cancelled",
    "towage_job:ref:towage_job:r code:text:r tug_name:text:r "
    "transit_minutes:count dispatched_on:date callout_cents:cents",
    transitions="ordered>underway ordered>cancelled underway>arrived arrived>released",
)
TOW_WIRE_INSPECTION = declare(
    "tow_wire_inspection",
    "scheduled,passed,failed,replaced",
    "towage_job:ref:towage_job:r code:text:r wire_length_mm:mm "
    "breaking_strain_tonnes:count inspected_on:date fee_cents:cents",
    transitions="scheduled>passed scheduled>failed failed>replaced replaced>passed",
)
BERTHING_ASSIST = declare(
    "berthing_assist",
    "requested,positioned,pushing,completed",
    "towage_job:ref:towage_job:r reference:text:r berth:text:r "
    "assist_minutes:count assist_on:date charge_cents:cents",
    transitions="requested>positioned positioned>pushing pushing>completed",
)
TOWAGE_DELAY = declare(
    "towage_delay",
    "reported,investigating,accepted,rejected",
    "towage_job:ref:towage_job:r reference:text:r delay_minutes:count:r "
    "cause:enum:weather|traffic|breakdown|berth_not_ready:r "
    "reported_on:date demurrage_cents:cents",
    transitions="reported>investigating investigating>accepted investigating>rejected",
)
ESCORT_TUG_ASSIGNMENT = declare(
    "escort_tug_assignment",
    "assigned,shadowing,intervened,stood_down",
    "towage_job:ref:towage_job:r code:text:r escort_zone:text:r "
    "escort_hours:count assigned_on:date escort_cents:cents",
    transitions="assigned>shadowing shadowing>intervened "
    "shadowing>stood_down intervened>stood_down",
)
TOWAGE_INVOICE_LINE = declare(
    "towage_invoice_line",
    "drafted,issued,disputed,paid",
    "towage_job:ref:towage_job:r reference:text:r description:text:r "
    "amount_cents:cents:r issued_on:date due_on:date",
    transitions="drafted>issued issued>disputed issued>paid disputed>issued",
)
TUG_FUEL_BUNKER = declare(
    "tug_fuel_bunker",
    "ordered,delivered,consumed,reconciled",
    "towage_job:ref:towage_job:r code:text:r litres_count:count:r "
    "unit_price_cents:cents bunkered_on:date supplier:text",
    transitions="ordered>delivered delivered>consumed consumed>reconciled",
)

ENTITIES = (
    TOWAGE_JOB,
    TUG_DISPATCH,
    TOW_WIRE_INSPECTION,
    BERTHING_ASSIST,
    TOWAGE_DELAY,
    ESCORT_TUG_ASSIGNMENT,
    TOWAGE_INVOICE_LINE,
    TUG_FUEL_BUNKER,
)
