"""Catalogue declarations: sports_event."""

from manifestline.declarations import declare

SPORTS_EVENT_CONSIGNMENT = declare(
    "sports_event_consignment",
    "booked,packed,in_transit,venue_received,returned,cancelled",
    "reference:text:r discipline:enum:athletics|football|rugby|cricket|tennis|aquatics:r "
    "crate_count:count freight_cents:cents event_on:date",
    transitions="booked>packed booked>cancelled packed>in_transit in_transit>venue_received "
    "venue_received>returned",
)
SPORTS_TIMING_SYSTEM = declare(
    "sports_timing_system",
    "reserved,installed,calibrated,live,removed",
    "sports_event_consignment:ref:sports_event_consignment:r code:text:r "
    "system_type:enum:photo_finish|transponder|manual|video:r lane_count:count "
    "sensor_count:count timing_cents:cents installed_on:date",
    transitions="reserved>installed installed>calibrated calibrated>live live>removed",
)
SPORTS_BROADCAST_COMPOUND = declare(
    "sports_broadcast_compound",
    "planned,built,tested,on_air,struck",
    "sports_event_consignment:ref:sports_event_consignment:r code:text:r "
    "camera_positions:count cable_length_mm:mm compound_cents:cents build_on:date",
    transitions="planned>built built>tested tested>on_air on_air>struck",
)
SPORTS_ANTI_DOPING_KIT = declare(
    "sports_anti_doping_kit",
    "issued,collected,sealed,lab_received,analysed",
    "sports_event_consignment:ref:sports_event_consignment:r code:text:r "
    "sample_type:enum:urine|blood|both:r sample_count:count kit_weight_grams:grams "
    "courier_cents:cents collected_on:date",
    transitions="issued>collected collected>sealed sealed>lab_received lab_received>analysed",
)
SPORTS_MEDAL_CEREMONY = declare(
    "sports_medal_ceremony",
    "scheduled,rehearsed,presented,completed",
    "sports_event_consignment:ref:sports_event_consignment:r code:text:r medal_count:count "
    "podium_width_mm:mm ceremony_cents:cents ceremony_on:date",
    transitions="scheduled>rehearsed rehearsed>presented presented>completed",
)
SPORTS_TICKET_SCANNER_BATCH = declare(
    "sports_ticket_scanner_batch",
    "configured,distributed,scanning,reconciled,returned",
    "sports_event_consignment:ref:sports_event_consignment:r code:text:r scanner_count:count "
    "gate_count:count scanner_cents:cents deployed_on:date",
    transitions="configured>distributed distributed>scanning scanning>reconciled "
    "reconciled>returned",
)
SPORTS_PITCH_PREPARATION = declare(
    "sports_pitch_preparation",
    "assessed,mown,marked,inspected,match_ready",
    "sports_event_consignment:ref:sports_event_consignment:r code:text:r "
    "surface:enum:grass|hybrid|artificial|clay:r grass_height_mm:mm line_count:count "
    "preparation_cents:cents prepared_on:date",
    transitions="assessed>mown mown>marked marked>inspected inspected>match_ready",
)
SPORTS_ATHLETE_TRANSPORT = declare(
    "sports_athlete_transport",
    "scheduled,boarding,en_route,arrived,completed,cancelled",
    "sports_event_consignment:ref:sports_event_consignment:r code:text:r route_name:text:r "
    "athlete_count:count vehicle_count:count transport_cents:cents departs_on:date",
    transitions="scheduled>boarding scheduled>cancelled boarding>en_route en_route>arrived "
    "arrived>completed",
)

ENTITIES = (
    SPORTS_EVENT_CONSIGNMENT,
    SPORTS_TIMING_SYSTEM,
    SPORTS_BROADCAST_COMPOUND,
    SPORTS_ANTI_DOPING_KIT,
    SPORTS_MEDAL_CEREMONY,
    SPORTS_TICKET_SCANNER_BATCH,
    SPORTS_PITCH_PREPARATION,
    SPORTS_ATHLETE_TRANSPORT,
)
