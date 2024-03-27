"""Catalogue declarations: vessel_chartering."""

from manifestline.declarations import declare

VESSEL_CHARTER_FIXTURE = declare(
    "vessel_charter_fixture",
    "negotiated,fixed,delivered,on_hire,redelivered,cancelled",
    "reference:text:r charter_kind:enum:voyage|time|bareboat|contract_of_affreightment:r "
    "vessel_kind:enum:bulk|tanker|container|gas|general_cargo:r deadweight_grams:grams "
    "freight_cents:cents laycan_on:date",
    transitions="negotiated>fixed negotiated>cancelled fixed>delivered delivered>on_hire "
    "on_hire>redelivered",
)
VESSEL_CHARTER_HIRE_STATEMENT = declare(
    "vessel_charter_hire_statement",
    "drafted,issued,paid,disputed,settled",
    "vessel_charter_fixture:ref:vessel_charter_fixture:r code:text:r hire_day_count:count "
    "offhire_bp:bp invoice_count:count hire_cents:cents issued_on:date",
    transitions="drafted>issued issued>paid issued>disputed disputed>settled disputed>paid",
)
VESSEL_CHARTER_OFFHIRE_EVENT = declare(
    "vessel_charter_offhire_event",
    "reported,investigated,agreed,rejected,credited",
    "vessel_charter_fixture:ref:vessel_charter_fixture:r code:text:r "
    "cause:enum:breakdown|drydock|weather|crew|port:r lost_day_count:count "
    "deduction_bp:bp offhire_cents:cents reported_on:date",
    transitions="reported>investigated investigated>agreed investigated>rejected agreed>credited",
)
VESSEL_CHARTER_BUNKER_SURVEY = declare(
    "vessel_charter_bunker_survey",
    "scheduled,sounded,calculated,agreed,disputed",
    "vessel_charter_fixture:ref:vessel_charter_fixture:r code:text:r tank_count:count "
    "bunker_grams:grams sounding_count:count survey_cents:cents sounded_on:date",
    transitions="scheduled>sounded sounded>calculated calculated>agreed calculated>disputed "
    "disputed>agreed",
)
VESSEL_CHARTER_SPEED_CLAIM = declare(
    "vessel_charter_speed_claim",
    "lodged,analysed,negotiated,settled,rejected",
    "vessel_charter_fixture:ref:vessel_charter_fixture:r code:text:r voyage_count:count "
    "speed_shortfall_bp:bp weather_day_count:count claim_cents:cents lodged_on:date",
    transitions="lodged>analysed analysed>negotiated analysed>rejected negotiated>settled "
    "negotiated>rejected",
)
VESSEL_CHARTER_DELIVERY_NOTICE = declare(
    "vessel_charter_delivery_notice",
    "drafted,sent,acknowledged,accepted,rejected",
    "vessel_charter_fixture:ref:vessel_charter_fixture:r code:text:r port_name:text:r "
    "tender_count:count waiting_bp:bp notice_cents:cents sent_on:date",
    transitions="drafted>sent sent>acknowledged acknowledged>accepted acknowledged>rejected",
)
VESSEL_CHARTER_REDELIVERY_SURVEY = declare(
    "vessel_charter_redelivery_survey",
    "scheduled,inspected,passed,failed,rectified",
    "vessel_charter_fixture:ref:vessel_charter_fixture:r code:text:r hold_count:count "
    "damage_count:count photo_count:count redelivery_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>rectified "
    "rectified>passed",
)
VESSEL_CHARTER_COMMISSION = declare(
    "vessel_charter_commission",
    "drafted,invoiced,paid,waived,disputed",
    "vessel_charter_fixture:ref:vessel_charter_fixture:r code:text:r broker_name:text:r "
    "commission_bp:bp invoice_count:count commission_cents:cents invoiced_on:date",
    transitions="drafted>invoiced invoiced>paid invoiced>disputed invoiced>waived disputed>paid",
)
ENTITIES = (
    VESSEL_CHARTER_FIXTURE,
    VESSEL_CHARTER_HIRE_STATEMENT,
    VESSEL_CHARTER_OFFHIRE_EVENT,
    VESSEL_CHARTER_BUNKER_SURVEY,
    VESSEL_CHARTER_SPEED_CLAIM,
    VESSEL_CHARTER_DELIVERY_NOTICE,
    VESSEL_CHARTER_REDELIVERY_SURVEY,
    VESSEL_CHARTER_COMMISSION,
)
