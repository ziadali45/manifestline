"""Catalogue declarations: empty_repositioning."""

from manifestline.declarations import declare

EMPTY_REPOSITIONING_PLAN = declare(
    "empty_repositioning_plan",
    "drafted,approved,executing,completed,cancelled",
    "reference:text:r origin_depot:text:r destination_depot:text:r "
    "container_count:count:r reposition_cents:cents start_on:date "
    "container:ref:container",
    transitions="drafted>approved drafted>cancelled approved>executing "
    "approved>cancelled executing>completed",
)
EMPTY_CONTAINER_MOVE = declare(
    "empty_container_move",
    "planned,dispatched,in_transit,arrived,cancelled",
    "empty_repositioning_plan:ref:empty_repositioning_plan:r "
    "container:ref:container code:text:r "
    "equipment_kind:enum:dry|reefer|open_top|flat_rack:r move_on:date "
    "haulage_cents:cents transit_days:count",
    transitions="planned>dispatched planned>cancelled dispatched>in_transit in_transit>arrived",
)
DEPOT_SURPLUS_SNAPSHOT = declare(
    "depot_surplus_snapshot",
    "recorded,reviewed,acted_on,archived",
    "empty_repositioning_plan:ref:empty_repositioning_plan:r code:text:r "
    "depot_name:text:r surplus_count:count:r recorded_on:date "
    "storage_cents:cents",
    transitions="recorded>reviewed reviewed>acted_on acted_on>archived reviewed>archived",
)
REPOSITIONING_VESSEL_SLOT = declare(
    "repositioning_vessel_slot",
    "requested,confirmed,loaded,sailed,released",
    "empty_repositioning_plan:ref:empty_repositioning_plan:r "
    "reference:text:r vessel_name:text:r slot_count:count:r "
    "sailing_on:date slot_cents:cents",
    transitions="requested>confirmed requested>released confirmed>loaded "
    "confirmed>released loaded>sailed",
)
EMPTY_LEASE_RETURN = declare(
    "empty_lease_return",
    "notified,inspected,accepted,rejected",
    "empty_repositioning_plan:ref:empty_repositioning_plan:r "
    "container:ref:container code:text:r damage_count:count "
    "return_on:date repair_cents:cents",
    transitions="notified>inspected inspected>accepted inspected>rejected",
)
CONTAINER_DEFICIT_FORECAST = declare(
    "container_deficit_forecast",
    "drafted,published,revised,expired",
    "empty_repositioning_plan:ref:empty_repositioning_plan:r "
    "reference:text:r forecast_week:text:r deficit_count:count:r "
    "forecast_on:date shortage_cents:cents",
    transitions="drafted>published published>revised revised>published published>expired",
)
REPOSITIONING_RAIL_BLOCK = declare(
    "repositioning_rail_block",
    "booked,loading,departed,arrived,cancelled",
    "empty_repositioning_plan:ref:empty_repositioning_plan:r code:text:r "
    "train_reference:text:r wagon_count:count depart_on:date "
    "rail_cents:cents",
    transitions="booked>loading booked>cancelled loading>departed departed>arrived",
)
DEPOT_GATE_APPOINTMENT = declare(
    "depot_gate_appointment",
    "booked,checked_in,completed,no_show",
    "empty_repositioning_plan:ref:empty_repositioning_plan:r "
    "reference:text:r truck_plate:text:r appointment_on:date:r "
    "gate_minutes:count gate_cents:cents",
    transitions="booked>checked_in booked>no_show checked_in>completed",
)

ENTITIES = (
    EMPTY_REPOSITIONING_PLAN,
    EMPTY_CONTAINER_MOVE,
    DEPOT_SURPLUS_SNAPSHOT,
    REPOSITIONING_VESSEL_SLOT,
    EMPTY_LEASE_RETURN,
    CONTAINER_DEFICIT_FORECAST,
    REPOSITIONING_RAIL_BLOCK,
    DEPOT_GATE_APPOINTMENT,
)
