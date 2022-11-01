"""Catalogue declarations: exhibition_freight."""

from manifestline.declarations import declare

EXHIBITION_SHIPMENT = declare(
    "exhibition_freight",
    "exhibition_shipment",
    "requested,confirmed,in_transit,delivered,returned,cancelled",
    "reference:text:r booking:ref:booking exhibitor_name:text:r "
    "fair_name:text:r venue_city:text:r freight_cents:cents load_on:date",
    transitions="requested>confirmed requested>cancelled confirmed>in_transit "
    "confirmed>cancelled in_transit>delivered delivered>returned",
)
EXHIBITION_STAND_PLAN = declare(
    "exhibition_freight",
    "exhibition_stand_plan",
    "drafted,approved,built,dismantled",
    "exhibition_shipment:ref:exhibition_shipment:r code:text:r "
    "hall_name:text:r stand_number:text:r floor_area_centi:count "
    "build_on:date dismantle_on:date plan_cents:cents",
    transitions="drafted>approved approved>built built>dismantled",
)
EXHIBIT_CRATE_RECORD = declare(
    "exhibition_freight",
    "exhibit_crate_record",
    "packed,labelled,in_transit,delivered,returned",
    "exhibition_shipment:ref:exhibition_shipment:r code:text:r "
    "crate_label:text:r contents_summary:text:r gross_grams:grams "
    "length_mm:mm width_mm:mm value_cents:cents",
    transitions="packed>labelled labelled>in_transit in_transit>delivered delivered>returned",
)
EXHIBITION_CUSTOMS_ENTRY = declare(
    "exhibition_freight",
    "exhibition_customs_entry",
    "drafted,lodged,cleared,reexported,closed",
    "exhibition_shipment:ref:exhibition_shipment:r reference:text:r "
    "entry_kind:enum:temporary_import|ata_carnet|permanent:r "
    "broker_name:text:r lodged_on:date duty_cents:cents reexport_due_on:date",
    transitions="drafted>lodged lodged>cleared cleared>reexported reexported>closed",
)
VENUE_DELIVERY_SLOT = declare(
    "exhibition_freight",
    "venue_delivery_slot",
    "requested,confirmed,used,missed,cancelled",
    "exhibition_shipment:ref:exhibition_shipment:r code:text:r "
    "venue_name:text:r slot_on:date:r slot_start:text:r dock_number:text "
    "slot_fee_cents:cents",
    transitions="requested>confirmed requested>cancelled confirmed>used confirmed>missed",
)
EXHIBIT_CONDITION_REPORT = declare(
    "exhibition_freight",
    "exhibit_condition_report",
    "opened,reviewed,claim_raised,closed",
    "exhibition_shipment:ref:exhibition_shipment:r "
    "exhibit_crate_record:ref:exhibit_crate_record code:text:r "
    "inspector:text:r condition:enum:pristine|scuffed|damaged:r "
    "photo_count:count reported_on:date fee_cents:cents",
    transitions="opened>reviewed opened>claim_raised reviewed>closed claim_raised>closed",
)
EXHIBITION_INSURANCE_COVER = declare(
    "exhibition_freight",
    "exhibition_insurance_cover",
    "quoted,bound,expired,claimed",
    "exhibition_shipment:ref:exhibition_shipment:r reference:text:r "
    "insurer_name:text:r insured_value_cents:cents:r premium_cents:cents "
    "cover_from:date cover_until:date",
    transitions="quoted>bound bound>expired bound>claimed",
)
STAND_INSTALLATION_ORDER = declare(
    "exhibition_freight",
    "stand_installation_order",
    "ordered,scheduled,installed,removed",
    "exhibition_shipment:ref:exhibition_shipment:r reference:text:r "
    "contractor_name:text:r install_on:date:r crew_count:count "
    "installation_cents:cents",
    transitions="ordered>scheduled scheduled>installed installed>removed",
)

ENTITIES = (
    EXHIBITION_SHIPMENT,
    EXHIBITION_STAND_PLAN,
    EXHIBIT_CRATE_RECORD,
    EXHIBITION_CUSTOMS_ENTRY,
    VENUE_DELIVERY_SLOT,
    EXHIBIT_CONDITION_REPORT,
    EXHIBITION_INSURANCE_COVER,
    STAND_INSTALLATION_ORDER,
)
