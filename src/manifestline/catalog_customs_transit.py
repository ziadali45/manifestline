"""Catalogue declarations: customs_transit."""

from manifestline.declarations import declare

TRANSIT_DECLARATION = declare(
    "transit_declaration",
    "lodged,accepted,in_transit,presented,discharged,cancelled",
    "reference:text:r booking:ref:booking container:ref:container "
    "procedure:enum:t1|t2|tir|ata_carnet|national:r office_of_departure:text:r "
    "office_of_destination:text:r duty_at_risk_cents:cents time_limit_days:count "
    "lodged_on:date",
    transitions="lodged>accepted lodged>cancelled accepted>in_transit "
    "accepted>cancelled in_transit>presented presented>discharged",
)
TRANSIT_GUARANTEE = declare(
    "transit_guarantee",
    "applied,issued,called,released",
    "transit_declaration:ref:transit_declaration:r code:text:r guarantor:text:r "
    "guarantee_type:enum:individual|comprehensive|flat_rate:r ceiling_cents:cents "
    "premium_cents:cents issued_on:date",
    transitions="applied>issued issued>called issued>released called>released",
)
TRANSIT_SEAL_CHECK = declare(
    "transit_seal_check",
    "scheduled,verified,intact,broken",
    "transit_declaration:ref:transit_declaration:r code:text:r seal_number:text:r "
    "seal_count:count check_fee_cents:cents checked_on:date",
    transitions="scheduled>verified verified>intact verified>broken",
)
TRANSIT_ROUTE_DEVIATION = declare(
    "transit_route_deviation",
    "reported,explained,accepted,penalised",
    "transit_declaration:ref:transit_declaration:r code:text:r "
    "deviation_type:enum:route_change|delay|office_change|incident:r "
    "extra_kilometres:count fine_cents:cents reported_on:date",
    transitions="reported>explained explained>accepted explained>penalised",
)
TRANSIT_OFFICE_PASSAGE = declare(
    "transit_office_passage",
    "expected,arrived,endorsed,departed",
    "transit_declaration:ref:transit_declaration:r code:text:r office:text:r "
    "waiting_minutes:count endorsement_cents:cents passed_on:date",
    transitions="expected>arrived arrived>endorsed endorsed>departed",
)
TRANSIT_DISCHARGE_RECORD = declare(
    "transit_discharge_record",
    "presented,checked,discharged,queried",
    "transit_declaration:ref:transit_declaration:r code:text:r "
    "discharge_office:text:r package_count:count shortage_count:count "
    "handling_cents:cents discharged_on:date",
    transitions="presented>checked checked>discharged checked>queried queried>discharged",
)
TRANSIT_DEBT_NOTICE = declare(
    "transit_debt_notice",
    "raised,notified,paid,appealed,waived",
    "transit_declaration:ref:transit_declaration:r code:text:r debtor:text:r "
    "duty_cents:cents interest_cents:cents notice_on:date",
    transitions="raised>notified notified>paid notified>appealed appealed>paid appealed>waived",
)
TRANSIT_ESCORT_ORDER = declare(
    "transit_escort_order",
    "requested,assigned,escorting,completed,cancelled",
    "transit_declaration:ref:transit_declaration:r container:ref:container "
    "code:text:r escort_type:enum:customs|police|private:r officer_count:count "
    "escort_cents:cents escort_on:date",
    transitions="requested>assigned requested>cancelled assigned>escorting escorting>completed",
)

ENTITIES = (
    TRANSIT_DECLARATION,
    TRANSIT_GUARANTEE,
    TRANSIT_SEAL_CHECK,
    TRANSIT_ROUTE_DEVIATION,
    TRANSIT_OFFICE_PASSAGE,
    TRANSIT_DISCHARGE_RECORD,
    TRANSIT_DEBT_NOTICE,
    TRANSIT_ESCORT_ORDER,
)
