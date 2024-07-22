"""Catalogue declarations: chassis_pooling."""

from manifestline.declarations import declare

CHASSIS_POOL_AGREEMENT = declare(
    "chassis_pool_agreement",
    "booked,active,expanded,closed,cancelled",
    "reference:text:r pool_model:enum:cooperative|private|grey_pool|motor_carrier:r "
    "region:enum:north|south|east|west|central:r chassis_count:count freight_cents:cents "
    "start_on:date",
    transitions="booked>active booked>cancelled active>expanded expanded>closed active>closed",
)
CHASSIS_POOL_UNIT = declare(
    "chassis_pool_unit",
    "registered,inspected,available,dispatched,returned,retired",
    "chassis_pool_agreement:ref:chassis_pool_agreement:r code:text:r "
    "size_kind:enum:twenty|forty|fortyfive|fiftythree:r axle_count:count tare_grams:grams "
    "daily_rate_cents:cents registered_on:date",
    transitions="registered>inspected inspected>available inspected>retired "
    "available>dispatched dispatched>returned returned>available "
    "available>retired",
)
CHASSIS_POOL_INSPECTION = declare(
    "chassis_pool_inspection",
    "scheduled,inspected,passed,failed,rectified",
    "chassis_pool_agreement:ref:chassis_pool_agreement:r code:text:r tyre_count:count "
    "tread_depth_mm:mm defect_count:count inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>rectified "
    "rectified>passed",
)
CHASSIS_POOL_DISPATCH = declare(
    "chassis_pool_dispatch",
    "planned,released,in_use,returned,billed",
    "chassis_pool_agreement:ref:chassis_pool_agreement:r code:text:r driver_name:text:r "
    "trip_count:count loaded_grams:grams dispatch_cents:cents released_on:date",
    transitions="planned>released released>in_use in_use>returned returned>billed",
)
CHASSIS_POOL_REPAIR = declare(
    "chassis_pool_repair",
    "reported,assessed,in_repair,completed,condemned",
    "chassis_pool_agreement:ref:chassis_pool_agreement:r code:text:r "
    "repair_kind:enum:brake|tyre|lighting|frame|landing_gear:r part_count:count "
    "downtime_bp:bp repair_cents:cents reported_on:date",
    transitions="reported>assessed assessed>in_repair assessed>condemned in_repair>completed "
    "in_repair>condemned",
)
CHASSIS_POOL_BILLING = declare(
    "chassis_pool_billing",
    "drafted,issued,paid,disputed,credited",
    "chassis_pool_agreement:ref:chassis_pool_agreement:r code:text:r "
    "rental_day_count:count utilisation_bp:bp billing_cents:cents issued_on:date",
    transitions="drafted>issued issued>paid issued>disputed disputed>credited disputed>paid",
)
CHASSIS_POOL_REPOSITION = declare(
    "chassis_pool_reposition",
    "planned,moved,arrived,verified,cancelled",
    "chassis_pool_agreement:ref:chassis_pool_agreement:r code:text:r origin_name:text:r "
    "unit_count:count empty_bp:bp reposition_cents:cents moved_on:date",
    transitions="planned>moved planned>cancelled moved>arrived arrived>verified",
)
CHASSIS_POOL_UTILISATION_SNAPSHOT = declare(
    "chassis_pool_utilisation_snapshot",
    "captured,reviewed,published,archived",
    "chassis_pool_agreement:ref:chassis_pool_agreement:r code:text:r "
    "available_count:count dispatched_count:count utilisation_bp:bp reporting_cents:cents "
    "captured_on:date",
    transitions="captured>reviewed reviewed>published published>archived",
)
ENTITIES = (
    CHASSIS_POOL_AGREEMENT,
    CHASSIS_POOL_UNIT,
    CHASSIS_POOL_INSPECTION,
    CHASSIS_POOL_DISPATCH,
    CHASSIS_POOL_REPAIR,
    CHASSIS_POOL_BILLING,
    CHASSIS_POOL_REPOSITION,
    CHASSIS_POOL_UTILISATION_SNAPSHOT,
)
