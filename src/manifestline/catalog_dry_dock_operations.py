"""Catalogue declarations: dry_dock_operations."""

from manifestline.declarations import declare

DRYDOCK_BOOKING = declare(
    "drydock_booking",
    "booked,surveyed,docked,refloated,departed,cancelled",
    "reference:text:r vessel_kind:enum:bulk_carrier|tanker|container|ferry|tug:r "
    "dock_kind:enum:graving|floating|slipway:r displacement_grams:grams "
    "freight_cents:cents dock_on:date",
    transitions="booked>surveyed booked>cancelled surveyed>docked docked>refloated "
    "refloated>departed",
)
DRYDOCK_BLOCKING_PLAN = declare(
    "drydock_blocking_plan",
    "drafted,placed,checked,adjusted,removed",
    "drydock_booking:ref:drydock_booking:r code:text:r block_count:count "
    "block_height_mm:mm timber_grams:grams blocking_cents:cents placed_on:date",
    transitions="drafted>placed placed>checked checked>adjusted adjusted>checked checked>removed",
)
DRYDOCK_HULL_SURVEY = declare(
    "drydock_hull_survey",
    "scheduled,surveyed,passed,failed,rectified",
    "drydock_booking:ref:drydock_booking:r code:text:r plate_count:count wastage_bp:bp "
    "reading_count:count survey_cents:cents surveyed_on:date",
    transitions="scheduled>surveyed surveyed>passed surveyed>failed failed>rectified "
    "rectified>passed",
)
DRYDOCK_COATING_RUN = declare(
    "drydock_coating_run",
    "prepared,blasted,primed,coated,cured",
    "drydock_booking:ref:drydock_booking:r code:text:r "
    "coating_kind:enum:antifouling|epoxy|primer|ballast:r panel_count:count "
    "paint_grams:grams coating_cents:cents coated_on:date",
    transitions="prepared>blasted blasted>primed primed>coated coated>cured",
)
DRYDOCK_PROPELLER_REPAIR = declare(
    "drydock_propeller_repair",
    "removed,inspected,machined,balanced,refitted,condemned",
    "drydock_booking:ref:drydock_booking:r code:text:r blade_count:count pitch_mm:mm "
    "bronze_grams:grams repair_cents:cents removed_on:date",
    transitions="removed>inspected inspected>machined inspected>condemned machined>balanced "
    "balanced>refitted",
)
DRYDOCK_BALLAST_DISCHARGE = declare(
    "drydock_ballast_discharge",
    "planned,pumped,treated,discharged,held",
    "drydock_booking:ref:drydock_booking:r code:text:r tank_count:count "
    "discharge_grams:grams treatment_bp:bp discharge_cents:cents pumped_on:date",
    transitions="planned>pumped pumped>treated treated>discharged treated>held held>treated",
)
DRYDOCK_SCAFFOLD_PERMIT = declare(
    "drydock_scaffold_permit",
    "applied,inspected,issued,suspended,closed",
    "drydock_booking:ref:drydock_booking:r code:text:r bay_count:count "
    "platform_height_mm:mm tie_count:count permit_cents:cents issued_on:date",
    transitions="applied>inspected inspected>issued inspected>suspended issued>suspended "
    "suspended>issued issued>closed",
)
DRYDOCK_REFLOAT_CHECK = declare(
    "drydock_refloat_check",
    "prepared,flooded,checked,passed,failed",
    "drydock_booking:ref:drydock_booking:r code:text:r gate_count:count leak_bp:bp "
    "pump_count:count check_cents:cents checked_on:date",
    transitions="prepared>flooded flooded>checked checked>passed checked>failed",
)
ENTITIES = (
    DRYDOCK_BOOKING,
    DRYDOCK_BLOCKING_PLAN,
    DRYDOCK_HULL_SURVEY,
    DRYDOCK_COATING_RUN,
    DRYDOCK_PROPELLER_REPAIR,
    DRYDOCK_BALLAST_DISCHARGE,
    DRYDOCK_SCAFFOLD_PERMIT,
    DRYDOCK_REFLOAT_CHECK,
)
