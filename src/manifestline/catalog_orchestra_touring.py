"""Catalogue declarations: orchestra_touring."""

from manifestline.declarations import declare

ORCHESTRA_TOUR_CONSIGNMENT = declare(
    "orchestra_tour_consignment",
    "booked,packed,in_transit,venue_received,returned,cancelled",
    "reference:text:r ensemble:enum:full_orchestra|chamber|choir|soloist|youth:r "
    "case_count:count freight_cents:cents tour_on:date",
    transitions="booked>packed booked>cancelled packed>in_transit in_transit>venue_received "
    "venue_received>returned",
)
ORCHESTRA_INSTRUMENT_CASE = declare(
    "orchestra_instrument_case",
    "inspected,packed,loaded,unloaded,checked",
    "orchestra_tour_consignment:ref:orchestra_tour_consignment:r code:text:r instrument:text:r "
    "case_weight_grams:grams case_length_mm:mm handling_cents:cents packed_on:date",
    transitions="inspected>packed packed>loaded loaded>unloaded unloaded>checked",
)
ORCHESTRA_STAGE_RISER = declare(
    "orchestra_stage_riser",
    "reserved,delivered,assembled,performed_on,struck",
    "orchestra_tour_consignment:ref:orchestra_tour_consignment:r code:text:r riser_count:count "
    "riser_height_mm:mm hire_cents:cents assembled_on:date",
    transitions="reserved>delivered delivered>assembled assembled>performed_on performed_on>struck",
)
ORCHESTRA_SHEET_MUSIC_SET = declare(
    "orchestra_sheet_music_set",
    "collated,shipped,distributed,collected,archived",
    "orchestra_tour_consignment:ref:orchestra_tour_consignment:r code:text:r work_title:text:r "
    "part_count:count page_count:count printing_cents:cents distributed_on:date",
    transitions="collated>shipped shipped>distributed distributed>collected collected>archived",
)
ORCHESTRA_ACOUSTIC_SHELL = declare(
    "orchestra_acoustic_shell",
    "designed,transported,installed,tuned,removed",
    "orchestra_tour_consignment:ref:orchestra_tour_consignment:r code:text:r panel_count:count "
    "panel_height_mm:mm install_cents:cents installed_on:date",
    transitions="designed>transported transported>installed installed>tuned tuned>removed",
)
ORCHESTRA_MUSICIAN_TRANSFER = declare(
    "orchestra_musician_transfer",
    "scheduled,boarding,en_route,arrived,completed,cancelled",
    "orchestra_tour_consignment:ref:orchestra_tour_consignment:r code:text:r hotel_name:text:r "
    "musician_count:count coach_count:count transfer_cents:cents departs_on:date",
    transitions="scheduled>boarding scheduled>cancelled boarding>en_route en_route>arrived "
    "arrived>completed",
)
ORCHESTRA_REHEARSAL_BOOKING = declare(
    "orchestra_rehearsal_booking",
    "requested,confirmed,rehearsing,completed,cancelled",
    "orchestra_tour_consignment:ref:orchestra_tour_consignment:r code:text:r hall_name:text:r "
    "session:enum:morning|afternoon|evening|dress:r chair_count:count hall_cents:cents "
    "rehearsal_on:date",
    transitions="requested>confirmed requested>cancelled confirmed>rehearsing rehearsing>completed",
)
ORCHESTRA_TUNING_SERVICE = declare(
    "orchestra_tuning_service",
    "booked,attended,tuned,certified",
    "orchestra_tour_consignment:ref:orchestra_tour_consignment:r code:text:r technician:text:r "
    "piano_count:count deviation_bp:bp tuning_cents:cents tuned_on:date",
    transitions="booked>attended attended>tuned tuned>certified",
)

ENTITIES = (
    ORCHESTRA_TOUR_CONSIGNMENT,
    ORCHESTRA_INSTRUMENT_CASE,
    ORCHESTRA_STAGE_RISER,
    ORCHESTRA_SHEET_MUSIC_SET,
    ORCHESTRA_ACOUSTIC_SHELL,
    ORCHESTRA_MUSICIAN_TRANSFER,
    ORCHESTRA_REHEARSAL_BOOKING,
    ORCHESTRA_TUNING_SERVICE,
)
