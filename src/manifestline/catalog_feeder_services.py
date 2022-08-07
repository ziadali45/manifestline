"""Catalogue declarations: feeder_services."""

from manifestline.declarations import declare

FEEDER_SERVICE = declare(
    "feeder_services",
    "feeder_service",
    "planned,active,suspended,withdrawn",
    "code:text:r carrier:ref:carrier name:text:r rotation:text "
    "frequency:enum:weekly|twice_weekly|fortnightly|monthly:r "
    "capacity_teu:count reefer_plugs:bool start_on:date",
    transitions=(
        "planned>active planned>withdrawn active>suspended suspended>active active>withdrawn"
    ),
)
FEEDER_VOYAGE = declare(
    "feeder_services",
    "feeder_voyage",
    "scheduled,departed,arrived,completed,cancelled",
    "feeder_service:ref:feeder_service:r reference:text:r vessel_name:text:r "
    "voyage_number:text etd_on:date eta_on:date teu_loaded:count "
    "teu_discharged:count",
    transitions=("scheduled>departed scheduled>cancelled departed>arrived arrived>completed"),
)
TRANSHIPMENT_CONNECTION = declare(
    "feeder_services",
    "transhipment_connection",
    "booked,confirmed,loaded,missed,cancelled",
    "feeder_voyage:ref:feeder_voyage:r booking:ref:booking "
    "container:ref:container hub_port:text:r "
    "priority:enum:guaranteed|waitlisted|rolled dwell_hours:count "
    "cost_cents:cents",
    transitions=("booked>confirmed booked>cancelled confirmed>loaded confirmed>missed"),
)
FEEDER_SLOT_ALLOCATION = declare(
    "feeder_services",
    "feeder_slot_allocation",
    "requested,confirmed,exhausted,expired,cancelled",
    "feeder_service:ref:feeder_service:r code:text:r partner:text:r "
    "allocated_teu:count:r used_teu:count slot_rate_cents:cents "
    "valid_from:date valid_to:date",
    transitions=("requested>confirmed requested>cancelled confirmed>exhausted confirmed>expired"),
)
HUB_DWELL_RECORD = declare(
    "feeder_services",
    "hub_dwell_record",
    "dwelling,released,overstayed,closed",
    "transhipment_connection:ref:transhipment_connection:r "
    "container:ref:container arrived_on:date:r departed_on:date "
    "dwell_hours:count storage_cents:cents",
    transitions=("dwelling>released dwelling>overstayed released>closed overstayed>closed"),
)
FEEDER_RATE_AGREEMENT = declare(
    "feeder_services",
    "feeder_rate_agreement",
    "draft,agreed,active,expired,terminated",
    "feeder_service:ref:feeder_service:r carrier:ref:carrier reference:text:r "
    "origin_port:text:r destination_port:text:r rate_cents_per_teu:cents "
    "valid_from:date valid_to:date",
    transitions=("draft>agreed draft>terminated agreed>active active>expired active>terminated"),
)
MISSED_CONNECTION_CASE = declare(
    "feeder_services",
    "missed_connection_case",
    "opened,rebooked,compensated,closed",
    "transhipment_connection:ref:transhipment_connection:r reference:text:r "
    "reason:enum:late_arrival|capacity|customs_hold|weather|equipment:r "
    "affected_teu:count extra_cost_cents:cents rebooked_on:date",
    transitions=("opened>rebooked opened>closed rebooked>compensated compensated>closed"),
)
FEEDER_PERFORMANCE_REVIEW = declare(
    "feeder_services",
    "feeder_performance_review",
    "scheduled,completed,action_required,closed",
    "feeder_service:ref:feeder_service:r code:text:r period_label:text:r "
    "on_time_bp:bp rollover_bp:bp reviewer:text reviewed_on:date",
    transitions=(
        "scheduled>completed completed>action_required completed>closed action_required>closed"
    ),
)

ENTITIES = (
    FEEDER_SERVICE,
    FEEDER_VOYAGE,
    TRANSHIPMENT_CONNECTION,
    FEEDER_SLOT_ALLOCATION,
    HUB_DWELL_RECORD,
    FEEDER_RATE_AGREEMENT,
    MISSED_CONNECTION_CASE,
    FEEDER_PERFORMANCE_REVIEW,
)
