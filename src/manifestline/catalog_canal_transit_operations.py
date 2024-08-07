"""Catalogue declarations: canal_transit_operations."""

from manifestline.declarations import declare

CANAL_TRANSIT_BOOKING = declare(
    "canal_transit_booking",
    "booked,scheduled,in_transit,locked_through,completed,cancelled",
    "reference:text:r vessel_kind:enum:bulk_carrier|container|tanker|lng_carrier|general_cargo:r "
    "canal_name:enum:suez|panama|kiel|corinth:r hold_count:count freight_cents:cents "
    "transit_on:date",
    transitions="booked>scheduled booked>cancelled scheduled>in_transit "
    "in_transit>locked_through locked_through>completed",
)
CANAL_TRANSIT_LOCKAGE = declare(
    "canal_transit_lockage",
    "queued,approaching,entering,locking,exiting,aborted",
    "canal_transit_booking:ref:canal_transit_booking:r code:text:r lock_name:text:r "
    "chamber_length_mm:mm gate_count:count lockage_cents:cents locked_on:date",
    transitions="queued>approaching approaching>entering entering>locking locking>exiting "
    "approaching>aborted",
)
CANAL_TRANSIT_PILOT_ASSIGNMENT = declare(
    "canal_transit_pilot_assignment",
    "requested,assigned,boarded,relieved,completed",
    "canal_transit_booking:ref:canal_transit_booking:r code:text:r "
    "pilot_grade:enum:senior|standard|trainee:r pilot_count:count boarding_height_mm:mm "
    "pilotage_cents:cents boarded_on:date",
    transitions="requested>assigned assigned>boarded boarded>relieved relieved>completed",
)
CANAL_TRANSIT_TUG_ESCORT = declare(
    "canal_transit_tug_escort",
    "ordered,mobilised,attached,escorting,released,stood_down",
    "canal_transit_booking:ref:canal_transit_booking:r code:text:r tug_name:text:r tug_count:count "
    "towline_length_mm:mm escort_cents:cents escorted_on:date",
    transitions="ordered>mobilised mobilised>attached attached>escorting escorting>released "
    "mobilised>stood_down",
)
CANAL_TRANSIT_CONVOY_SLOT = declare(
    "canal_transit_convoy_slot",
    "allocated,marshalled,departed,arrived,missed",
    "canal_transit_booking:ref:canal_transit_booking:r code:text:r "
    "slot_kind:enum:northbound|southbound|priority:r vessel_count:count slot_fee_cents:cents "
    "slot_on:date",
    transitions="allocated>marshalled marshalled>departed departed>arrived allocated>missed",
)
CANAL_TRANSIT_DRAFT_SURVEY = declare(
    "canal_transit_draft_survey",
    "requested,sounded,calculated,cleared,restricted",
    "canal_transit_booking:ref:canal_transit_booking:r code:text:r draft_mm:mm "
    "sounding_count:count survey_cents:cents surveyed_on:date",
    transitions="requested>sounded sounded>calculated calculated>cleared calculated>restricted",
)
CANAL_TRANSIT_TOLL_SETTLEMENT = declare(
    "canal_transit_toll_settlement",
    "drafted,issued,paid,disputed,settled",
    "canal_transit_booking:ref:canal_transit_booking:r code:text:r "
    "currency_kind:enum:usd|eur|sdr:r chargeable_tonnage_count:count toll_cents:cents "
    "issued_on:date",
    transitions="drafted>issued issued>paid issued>disputed disputed>settled",
)
CANAL_TRANSIT_DELAY_NOTICE = declare(
    "canal_transit_delay_notice",
    "raised,assessed,notified,resolved,escalated",
    "canal_transit_booking:ref:canal_transit_booking:r code:text:r "
    "cause_kind:enum:weather|congestion|lock_fault|inspection:r delay_hour_count:count "
    "demurrage_cents:cents raised_on:date",
    transitions="raised>assessed assessed>notified notified>resolved notified>escalated",
)
ENTITIES = (
    CANAL_TRANSIT_BOOKING,
    CANAL_TRANSIT_LOCKAGE,
    CANAL_TRANSIT_PILOT_ASSIGNMENT,
    CANAL_TRANSIT_TUG_ESCORT,
    CANAL_TRANSIT_CONVOY_SLOT,
    CANAL_TRANSIT_DRAFT_SURVEY,
    CANAL_TRANSIT_TOLL_SETTLEMENT,
    CANAL_TRANSIT_DELAY_NOTICE,
)
