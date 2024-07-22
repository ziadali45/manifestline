"""Catalogue declarations: equine_transport."""

from manifestline.declarations import declare

EQUINE_CONSIGNMENT = declare(
    "equine_consignment",
    "booked,loaded,in_transit,delivered,cancelled",
    "reference:text:r horse_class:enum:racehorse|sport_horse|breeding|pony|draft:r "
    "journey_kind:enum:competition|sale|breeding|relocation|veterinary:r "
    "horse_count:count freight_cents:cents ship_on:date",
    transitions="booked>loaded booked>cancelled loaded>in_transit in_transit>delivered",
)
EQUINE_VET_CHECK = declare(
    "equine_vet_check",
    "scheduled,examined,passed,failed,retested",
    "equine_consignment:ref:equine_consignment:r code:text:r "
    "check_kind:enum:fitness|export|pre_travel|quarantine:r examined_count:count "
    "sample_count:count check_cents:cents examined_on:date",
    transitions="scheduled>examined examined>passed examined>failed failed>retested "
    "retested>passed",
)
EQUINE_STABLE_ALLOCATION = declare(
    "equine_stable_allocation",
    "planned,reserved,occupied,vacated,released",
    "equine_consignment:ref:equine_consignment:r code:text:r stable_name:text:r "
    "stall_count:count bedding_grams:grams occupancy_bp:bp allocation_cents:cents "
    "allocated_on:date",
    transitions="planned>reserved reserved>occupied occupied>vacated planned>released",
)
EQUINE_FEED_SUPPLY = declare(
    "equine_feed_supply",
    "ordered,loaded,fed,reconciled,spoiled",
    "equine_consignment:ref:equine_consignment:r code:text:r "
    "feed_kind:enum:hay|haylage|concentrate|supplement:r bale_count:count "
    "feed_grams:grams wastage_bp:bp supply_cents:cents loaded_on:date",
    transitions="ordered>loaded loaded>fed fed>reconciled loaded>spoiled",
)
EQUINE_GROOM_ROSTER = declare(
    "equine_groom_roster",
    "drafted,assigned,travelled,returned,cancelled",
    "equine_consignment:ref:equine_consignment:r code:text:r groom_count:count "
    "shift_count:count night_watch:bool roster_cents:cents starts_on:date",
    transitions="drafted>assigned assigned>travelled travelled>returned drafted>cancelled",
)
EQUINE_RAMP_LOADING = declare(
    "equine_ramp_loading",
    "planned,positioned,loaded,secured,aborted",
    "equine_consignment:ref:equine_consignment:r code:text:r "
    "ramp_kind:enum:side|rear|dock:r loaded_count:count ramp_width_mm:mm "
    "loading_cents:cents loaded_on:date",
    transitions="planned>positioned positioned>loaded loaded>secured planned>aborted",
)
EQUINE_WATERING_STOP = declare(
    "equine_watering_stop",
    "planned,stopped,watered,departed,skipped",
    "equine_consignment:ref:equine_consignment:r code:text:r stop_name:text:r "
    "bucket_count:count water_grams:grams stop_cents:cents stopped_on:date",
    transitions="planned>stopped stopped>watered watered>departed planned>skipped",
)
EQUINE_PASSPORT_CHECK = declare(
    "equine_passport_check",
    "submitted,verified,endorsed,rejected",
    "equine_consignment:ref:equine_consignment:r code:text:r "
    "document_kind:enum:passport|health_certificate|movement_licence:r "
    "page_count:count discrepancy_count:count verification_cents:cents "
    "submitted_on:date",
    transitions="submitted>verified submitted>rejected verified>endorsed",
)
ENTITIES = (
    EQUINE_CONSIGNMENT,
    EQUINE_VET_CHECK,
    EQUINE_STABLE_ALLOCATION,
    EQUINE_FEED_SUPPLY,
    EQUINE_GROOM_ROSTER,
    EQUINE_RAMP_LOADING,
    EQUINE_WATERING_STOP,
    EQUINE_PASSPORT_CHECK,
)
