"""Catalogue declarations: ro_ro_ferry."""

from manifestline.declarations import declare

FERRY_SAILING = declare(
    "ferry_sailing",
    "scheduled,boarding,at_sea,arrived,cancelled",
    "reference:text:r booking:ref:booking route_name:text:r vessel_name:text:r "
    "lane_metres:count freight_cents:cents sails_on:date",
    transitions="scheduled>boarding scheduled>cancelled boarding>at_sea at_sea>arrived",
)
VEHICLE_DECK_BOOKING = declare(
    "vehicle_deck_booking",
    "reserved,checked_in,boarded,landed,no_show",
    "ferry_sailing:ref:ferry_sailing:r code:text:r "
    "vehicle_type:enum:truck|trailer|car|bus|machinery:r plate_number:text:r "
    "lane_metres:count fare_cents:cents checkin_on:date",
    transitions="reserved>checked_in reserved>no_show checked_in>boarded boarded>landed",
)
DRIVER_ACCOMPANIMENT = declare(
    "driver_accompaniment",
    "booked,confirmed,embarked,disembarked",
    "ferry_sailing:ref:ferry_sailing:r code:text:r driver_name:text:r "
    "cabin_type:enum:none|shared|single:r meal_count:count supplement_cents:cents "
    "travels_on:date",
    transitions="booked>confirmed confirmed>embarked embarked>disembarked",
)
FERRY_LANE_ALLOCATION = declare(
    "ferry_lane_allocation",
    "planned,allocated,released,closed",
    "ferry_sailing:ref:ferry_sailing:r code:text:r deck_name:text:r allocated_metres:count "
    "used_metres:count allocated_on:date allocation_cents:cents",
    transitions="planned>allocated allocated>released released>closed",
)
RAMP_OPERATION = declare(
    "ramp_operation",
    "planned,loading,secured,completed",
    "ferry_sailing:ref:ferry_sailing:r code:text:r ramp_name:text:r vehicles_loaded:count "
    "loading_minutes:count operated_on:date service_cents:cents",
    transitions="planned>loading loading>secured secured>completed",
)
FERRY_DELAY_NOTICE = declare(
    "ferry_delay_notice",
    "issued,acknowledged,settled,closed",
    "ferry_sailing:ref:ferry_sailing:r code:text:r "
    "cause:enum:weather|technical|port|traffic:r delay_minutes:count passenger_count:count "
    "notified_on:date compensation_cents:cents",
    transitions="issued>acknowledged acknowledged>settled settled>closed",
)
UNACCOMPANIED_TRAILER = declare(
    "unaccompanied_trailer",
    "dropped,stored,loaded,collected",
    "ferry_sailing:ref:ferry_sailing:r code:text:r trailer_number:text:r "
    "drop_terminal:text:r pickup_terminal:text:r storage_days:count handling_cents:cents "
    "dropped_on:date",
    transitions="dropped>stored stored>loaded loaded>collected",
)
FERRY_PORT_DUES = declare(
    "ferry_port_dues",
    "assessed,disputed,confirmed,paid",
    "ferry_sailing:ref:ferry_sailing:r code:text:r port_name:text:r vehicle_count:count "
    "dues_cents:cents rebate_cents:cents assessed_on:date",
    transitions="assessed>confirmed assessed>disputed disputed>confirmed confirmed>paid",
)

ENTITIES = (
    FERRY_SAILING,
    VEHICLE_DECK_BOOKING,
    DRIVER_ACCOMPANIMENT,
    FERRY_LANE_ALLOCATION,
    RAMP_OPERATION,
    FERRY_DELAY_NOTICE,
    UNACCOMPANIED_TRAILER,
    FERRY_PORT_DUES,
)
