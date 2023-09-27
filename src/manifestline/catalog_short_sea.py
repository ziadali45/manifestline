"""Catalogue declarations: short_sea."""

from manifestline.declarations import declare

SHORT_SEA_SAILING = declare(
    "short_sea_sailing",
    "scheduled,loading,at_sea,berthed,cancelled",
    "reference:text:r booking:ref:booking container:ref:container route_name:text:r "
    "vessel_name:text:r teu_capacity:count freight_cents:cents sails_on:date",
    transitions="scheduled>loading scheduled>cancelled loading>at_sea at_sea>berthed",
)
SHORT_SEA_SLOT = declare(
    "short_sea_slot",
    "held,confirmed,loaded,rolled,cancelled",
    "short_sea_sailing:ref:short_sea_sailing:r code:text:r shipper_name:text:r "
    "teu_count:count slot_rate_cents:cents booked_on:date",
    transitions="held>confirmed held>cancelled confirmed>loaded confirmed>rolled rolled>confirmed",
)
PORT_ROTATION_CALL = declare(
    "port_rotation_call",
    "planned,confirmed,arrived,departed,skipped",
    "short_sea_sailing:ref:short_sea_sailing:r code:text:r port_name:text:r "
    "call_sequence:count eta_on:date dwell_hours:count call_cost_cents:cents",
    transitions="planned>confirmed planned>skipped confirmed>arrived arrived>departed",
)
SHORT_SEA_MANIFEST = declare(
    "short_sea_manifest",
    "drafted,filed,accepted,rejected,amended",
    "short_sea_sailing:ref:short_sea_sailing:r code:text:r "
    "manifest_type:enum:export|import|transit:r line_count:count gross_grams:grams "
    "filed_on:date filing_fee_cents:cents",
    transitions="drafted>filed filed>accepted filed>rejected filed>amended amended>filed",
)
CABOTAGE_PERMIT = declare(
    "cabotage_permit",
    "applied,under_review,granted,refused,expired",
    "short_sea_sailing:ref:short_sea_sailing:r code:text:r flag_state:text:r "
    "permit_type:enum:coastal|feeder|offshore:r valid_from:date valid_to:date "
    "fee_cents:cents",
    transitions="applied>under_review under_review>granted under_review>refused granted>expired",
)
WEATHER_ROUTING_ADVICE = declare(
    "weather_routing_advice",
    "issued,acknowledged,superseded,closed",
    "short_sea_sailing:ref:short_sea_sailing:r code:text:r sea_area:text:r "
    "wave_height_mm:mm delay_hours:count issued_on:date advisory_cents:cents",
    transitions="issued>acknowledged acknowledged>superseded acknowledged>closed superseded>closed",
)
SHORT_SEA_RATE_FILING = declare(
    "short_sea_rate_filing",
    "drafted,filed,effective,superseded",
    "short_sea_sailing:ref:short_sea_sailing:r code:text:r trade_lane:text:r "
    "base_rate_cents:cents bunker_surcharge_cents:cents effective_on:date teu_minimum:count",
    transitions="drafted>filed filed>effective effective>superseded",
)
SHORT_SEA_CONNECTION = declare(
    "short_sea_connection",
    "planned,protected,connected,missed",
    "short_sea_sailing:ref:short_sea_sailing:r code:text:r connecting_vessel:text:r "
    "connection_port:text:r buffer_hours:count guaranteed_on:date penalty_cents:cents",
    transitions="planned>protected protected>connected protected>missed",
)

ENTITIES = (
    SHORT_SEA_SAILING,
    SHORT_SEA_SLOT,
    PORT_ROTATION_CALL,
    SHORT_SEA_MANIFEST,
    CABOTAGE_PERMIT,
    WEATHER_ROUTING_ADVICE,
    SHORT_SEA_RATE_FILING,
    SHORT_SEA_CONNECTION,
)
