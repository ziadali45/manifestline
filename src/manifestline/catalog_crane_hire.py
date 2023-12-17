"""Catalogue declarations: crane_hire."""

from manifestline.declarations import declare

CRANE_HIRE_BOOKING = declare(
    "crane_hire_booking",
    "enquired,quoted,confirmed,on_hire,off_hired,cancelled",
    "reference:text:r crane_class:enum:mobile|tower|crawler|spider|truck_mounted:r "
    "capacity_grams:grams boom_length_mm:mm hire_cents:cents starts_on:date",
    transitions="enquired>quoted enquired>cancelled quoted>confirmed quoted>cancelled "
    "confirmed>on_hire on_hire>off_hired",
)
CRANE_HIRE_SITE_ASSESSMENT = declare(
    "crane_hire_site_assessment",
    "booked,surveyed,assessed,approved,rejected",
    "crane_hire_booking:ref:crane_hire_booking:r code:text:r access_route:text:r "
    "ground_pressure_kpa:count overhead_obstructions:count assessment_cents:cents "
    "surveyed_on:date",
    transitions="booked>surveyed surveyed>assessed assessed>approved assessed>rejected",
)
CRANE_HIRE_OPERATOR_ASSIGNMENT = declare(
    "crane_hire_operator_assignment",
    "requested,assigned,briefed,on_shift,completed",
    "crane_hire_booking:ref:crane_hire_booking:r code:text:r operator_name:text:r "
    "licence_class:enum:cpcs_blue|npors|equivalent:r shift_hours:count operator_cents:cents "
    "shift_on:date",
    transitions="requested>assigned assigned>briefed briefed>on_shift on_shift>completed",
)
CRANE_HIRE_GROUND_CHECK = declare(
    "crane_hire_ground_check",
    "planned,tested,passed,failed,remediated",
    "crane_hire_booking:ref:crane_hire_booking:r code:text:r "
    "mat_type:enum:steel_plate|timber_mat|composite_mat:r mat_count:count settlement_mm:mm "
    "ground_cents:cents checked_on:date",
    transitions="planned>tested tested>passed tested>failed failed>remediated remediated>tested",
)
CRANE_HIRE_RIGGING_KIT = declare(
    "crane_hire_rigging_kit",
    "requested,inspected,issued,returned,quarantined",
    "crane_hire_booking:ref:crane_hire_booking:r code:text:r "
    "sling_type:enum:chain|wire_rope|webbing|round_sling:r sling_count:count "
    "rated_load_grams:grams rigging_cents:cents issued_on:date",
    transitions="requested>inspected inspected>issued issued>returned issued>quarantined "
    "quarantined>inspected",
)
CRANE_HIRE_EXCLUSION_ZONE = declare(
    "crane_hire_exclusion_zone",
    "planned,marked,guarded,lifted",
    "crane_hire_booking:ref:crane_hire_booking:r code:text:r zone_radius_mm:mm "
    "barrier_count:count marshal_count:count zone_cents:cents marked_on:date",
    transitions="planned>marked marked>guarded guarded>lifted",
)
CRANE_HIRE_WIND_WATCH = declare(
    "crane_hire_wind_watch",
    "scheduled,monitoring,stood_down,resumed,closed",
    "crane_hire_booking:ref:crane_hire_booking:r code:text:r anemometer_height_mm:mm "
    "gust_limit_kmh:count peak_gust_kmh:count watch_cents:cents watched_on:date",
    transitions="scheduled>monitoring monitoring>stood_down stood_down>resumed "
    "resumed>monitoring monitoring>closed",
)
CRANE_HIRE_OFFHIRE_RECORD = declare(
    "crane_hire_offhire_record",
    "expected,inspected,charged,closed,disputed",
    "crane_hire_booking:ref:crane_hire_booking:r code:text:r damage_items:count fuel_bp:bp "
    "overtime_hours:count offhire_cents:cents returned_on:date",
    transitions="expected>inspected inspected>charged charged>closed charged>disputed "
    "disputed>closed",
)

ENTITIES = (
    CRANE_HIRE_BOOKING,
    CRANE_HIRE_SITE_ASSESSMENT,
    CRANE_HIRE_OPERATOR_ASSIGNMENT,
    CRANE_HIRE_GROUND_CHECK,
    CRANE_HIRE_RIGGING_KIT,
    CRANE_HIRE_EXCLUSION_ZONE,
    CRANE_HIRE_WIND_WATCH,
    CRANE_HIRE_OFFHIRE_RECORD,
)
