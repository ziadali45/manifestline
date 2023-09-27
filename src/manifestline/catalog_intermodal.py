"""Catalogue declarations: intermodal."""

from manifestline.declarations import declare

INTERMODAL_JOURNEY = declare(
    "intermodal_journey",
    "planned,booked,in_transit,delivered,cancelled",
    "reference:text:r booking:ref:booking container:ref:container origin_terminal:text:r "
    "destination_terminal:text:r mode_sequence:text:r freight_cents:cents starts_on:date",
    transitions="planned>booked planned>cancelled booked>in_transit in_transit>delivered",
)
MODE_TRANSFER_EVENT = declare(
    "mode_transfer_event",
    "scheduled,lifting,transferred,delayed",
    "intermodal_journey:ref:intermodal_journey:r code:text:r "
    "from_mode:enum:rail|road|barge|sea:r to_mode:enum:rail|road|barge|sea:r "
    "terminal_name:text:r handling_minutes:count transferred_on:date lift_cents:cents",
    transitions="scheduled>lifting scheduled>delayed lifting>transferred delayed>scheduled",
)
RAIL_ROAD_HANDOVER = declare(
    "rail_road_handover",
    "planned,arrived,exchanged,departed",
    "intermodal_journey:ref:intermodal_journey:r code:text:r handover_point:text:r "
    "wagon_number:text truck_plate:text handed_over_on:date fee_cents:cents",
    transitions="planned>arrived arrived>exchanged exchanged>departed",
)
INTERMODAL_UNIT_CHECK = declare(
    "intermodal_unit_check",
    "scheduled,passed,failed,rectified",
    "intermodal_journey:ref:intermodal_journey:r code:text:r unit_number:text:r "
    "check_type:enum:gate|damage|seal|weight:r defect_count:count checked_on:date "
    "fee_cents:cents",
    transitions="scheduled>passed scheduled>failed failed>rectified rectified>passed",
)
TERMINAL_DWELL_RECORD = declare(
    "terminal_dwell_record",
    "arrived,stored,released,departed",
    "intermodal_journey:ref:intermodal_journey:r code:text:r terminal_name:text:r "
    "dwell_hours:count free_hours:count arrived_on:date storage_cents:cents",
    transitions="arrived>stored stored>released released>departed",
)
COMBINED_TRANSPORT_DOCUMENT = declare(
    "combined_transport_document",
    "drafted,issued,endorsed,surrendered",
    "intermodal_journey:ref:intermodal_journey:r code:text:r "
    "document_type:enum:cim|cmr|through_bill|fiata:r issuer_name:text:r issued_on:date "
    "copies_count:count fee_cents:cents",
    transitions="drafted>issued issued>endorsed endorsed>surrendered",
)
INTERMODAL_CAPACITY_RESERVATION = declare(
    "intermodal_capacity_reservation",
    "held,confirmed,used,released,expired",
    "intermodal_journey:ref:intermodal_journey:r code:text:r operator_name:text:r "
    "slots_reserved:count slots_used:count reserved_on:date reservation_cents:cents",
    transitions="held>confirmed held>expired confirmed>used confirmed>released",
)
MODAL_DELAY_CLAIM = declare(
    "modal_delay_claim",
    "filed,investigating,accepted,rejected,paid",
    "intermodal_journey:ref:intermodal_journey:r code:text:r "
    "responsible_mode:enum:rail|road|terminal|barge:r delay_hours:count "
    "evidence_count:count claimed_cents:cents filed_on:date",
    transitions="filed>investigating investigating>accepted investigating>rejected accepted>paid",
)

ENTITIES = (
    INTERMODAL_JOURNEY,
    MODE_TRANSFER_EVENT,
    RAIL_ROAD_HANDOVER,
    INTERMODAL_UNIT_CHECK,
    TERMINAL_DWELL_RECORD,
    COMBINED_TRANSPORT_DOCUMENT,
    INTERMODAL_CAPACITY_RESERVATION,
    MODAL_DELAY_CLAIM,
)
