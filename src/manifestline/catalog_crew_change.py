"""Catalogue declarations: crew_change."""

from manifestline.declarations import declare

CREW_CHANGE_REQUEST = declare(
    "crew_change_request",
    "requested,approved,scheduled,completed,cancelled",
    "reference:text:r booking:ref:booking container:ref:container "
    "vessel_name:text:r port_name:text:r joining_count:count leaving_count:count "
    "agency_cents:cents change_on:date",
    transitions="requested>approved requested>cancelled approved>scheduled "
    "approved>cancelled scheduled>completed",
)
CREW_VISA_APPLICATION = declare(
    "crew_visa_application",
    "prepared,submitted,granted,refused",
    "crew_change_request:ref:crew_change_request:r code:text:r "
    "seafarer_name:text:r nationality:text:r "
    "visa_type:enum:transit|shore_pass|work:r visa_cents:cents submitted_on:date",
    transitions="prepared>submitted submitted>granted submitted>refused",
)
CREW_TRAVEL_ORDER = declare(
    "crew_travel_order",
    "booked,ticketed,travelled,no_show,refunded",
    "crew_change_request:ref:crew_change_request:r code:text:r "
    "mode:enum:flight|ferry|coach|launch:r passenger_count:count fare_cents:cents "
    "travel_on:date",
    transitions="booked>ticketed booked>refunded ticketed>travelled ticketed>no_show "
    "no_show>refunded",
)
CREW_MEDICAL_CERTIFICATE = declare(
    "crew_medical_certificate",
    "booked,examined,fit,unfit,expired",
    "crew_change_request:ref:crew_change_request:r code:text:r "
    "seafarer_name:text:r clinic_name:text:r exam_cents:cents examined_on:date "
    "expires_on:date",
    transitions="booked>examined examined>fit examined>unfit fit>expired",
)
CREW_SIGN_ON_RECORD = declare(
    "crew_sign_on_record",
    "expected,arrived,signed_on,inducted",
    "crew_change_request:ref:crew_change_request:r code:text:r "
    "seafarer_name:text:r rank_name:text:r advance_cents:cents signed_on:date",
    transitions="expected>arrived arrived>signed_on signed_on>inducted",
)
CREW_SIGN_OFF_RECORD = declare(
    "crew_sign_off_record",
    "due,cleared,signed_off,repatriated",
    "crew_change_request:ref:crew_change_request:r code:text:r "
    "seafarer_name:text:r rank_name:text:r balance_cents:cents signed_off_on:date",
    transitions="due>cleared cleared>signed_off signed_off>repatriated",
)
CREW_HANDOVER_NOTE = declare(
    "crew_handover_note",
    "drafted,briefed,acknowledged,archived",
    "crew_change_request:ref:crew_change_request:r code:text:r department:text:r "
    "open_item_count:count briefing_minutes:count handover_cents:cents "
    "briefed_on:date",
    transitions="drafted>briefed briefed>acknowledged acknowledged>archived",
)
CREW_REPATRIATION_CASE = declare(
    "crew_repatriation_case",
    "opened,arranged,travelled,closed,cancelled",
    "crew_change_request:ref:crew_change_request:r container:ref:container "
    "code:text:r reason:enum:contract_end|medical|compassionate|dismissal:r "
    "ticket_cents:cents hotel_nights:count opened_on:date",
    transitions="opened>arranged opened>cancelled arranged>travelled travelled>closed",
)

ENTITIES = (
    CREW_CHANGE_REQUEST,
    CREW_VISA_APPLICATION,
    CREW_TRAVEL_ORDER,
    CREW_MEDICAL_CERTIFICATE,
    CREW_SIGN_ON_RECORD,
    CREW_SIGN_OFF_RECORD,
    CREW_HANDOVER_NOTE,
    CREW_REPATRIATION_CASE,
)
