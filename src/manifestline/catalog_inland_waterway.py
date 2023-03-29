"""Catalogue declarations: inland_waterway."""

from manifestline.declarations import declare

BARGE_VOYAGE = declare(
    "barge_voyage",
    "planned,loading,underway,arrived,cancelled",
    "reference:text:r booking:ref:booking container:ref:container waterway:text:r "
    "origin_terminal:text:r destination_terminal:text:r cargo_tonnes:count "
    "freight_cents:cents departs_on:date",
    transitions="planned>loading planned>cancelled loading>underway underway>arrived",
)
LOCK_TRANSIT = declare(
    "lock_transit",
    "booked,queued,transiting,cleared,missed",
    "barge_voyage:ref:barge_voyage:r code:text:r lock_name:text:r scheduled_on:date "
    "waiting_minutes:count chamber_length_mm:mm lock_fee_cents:cents",
    transitions="booked>queued booked>missed queued>transiting transiting>cleared",
)
TOWAGE_ASSIGNMENT = declare(
    "towage_assignment",
    "reserved,coupled,towing,released,cancelled",
    "barge_voyage:ref:barge_voyage:r code:text:r tug_name:text:r tow_distance_km:count "
    "bollard_pull_tonnes:count hire_cents:cents starts_on:date",
    transitions="reserved>coupled reserved>cancelled coupled>towing towing>released",
)
RIVER_GAUGE_READING = declare(
    "river_gauge_reading",
    "recorded,reviewed,restricted,closed",
    "barge_voyage:ref:barge_voyage:r code:text:r gauge_station:text:r water_level_mm:mm "
    "draught_limit_mm:mm recorded_on:date low_water_surcharge_cents:cents",
    transitions="recorded>reviewed recorded>restricted reviewed>closed restricted>closed",
)
BARGE_HOLD_SURVEY = declare(
    "barge_hold_survey",
    "scheduled,passed,failed,rectified",
    "barge_voyage:ref:barge_voyage:r code:text:r surveyor:text:r hold_count:count "
    "defect_count:count surveyed_on:date fee_cents:cents",
    transitions="scheduled>passed scheduled>failed failed>rectified rectified>passed",
)
CANAL_TOLL_ASSESSMENT = declare(
    "canal_toll_assessment",
    "assessed,disputed,confirmed,paid",
    "barge_voyage:ref:barge_voyage:r code:text:r canal_name:text:r passage_count:count "
    "toll_cents:cents assessed_on:date",
    transitions="assessed>confirmed assessed>disputed disputed>confirmed confirmed>paid",
)
BARGE_COUPLING_RECORD = declare(
    "barge_coupling_record",
    "planned,coupled,underway,decoupled",
    "barge_voyage:ref:barge_voyage:r code:text:r barge_name:text:r coupling_minutes:count "
    "crew_count:count coupled_on:date service_cents:cents",
    transitions="planned>coupled coupled>underway underway>decoupled",
)
INLAND_PORT_CALL = declare(
    "inland_port_call",
    "expected,berthed,working,departed",
    "barge_voyage:ref:barge_voyage:r code:text:r port_name:text:r berth_code:text "
    "arrived_on:date dwell_hours:count port_dues_cents:cents",
    transitions="expected>berthed berthed>working working>departed",
)

ENTITIES = (
    BARGE_VOYAGE,
    LOCK_TRANSIT,
    TOWAGE_ASSIGNMENT,
    RIVER_GAUGE_READING,
    BARGE_HOLD_SURVEY,
    CANAL_TOLL_ASSESSMENT,
    BARGE_COUPLING_RECORD,
    INLAND_PORT_CALL,
)
