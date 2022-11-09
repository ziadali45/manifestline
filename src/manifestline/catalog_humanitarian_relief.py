"""Catalogue declarations: humanitarian_relief."""

from manifestline.declarations import declare

RELIEF_SHIPMENT = declare(
    "humanitarian_relief",
    "relief_shipment",
    "requested,confirmed,in_transit,delivered,cancelled",
    "reference:text:r booking:ref:booking shipment:ref:shipment "
    "aid_programme:text:r destination_country:text:r freight_cents:cents "
    "load_on:date",
    transitions="requested>confirmed requested>cancelled confirmed>in_transit "
    "confirmed>cancelled in_transit>delivered",
)
RELIEF_SUPPLY_LOT = declare(
    "humanitarian_relief",
    "relief_supply_lot",
    "pledged,received,allocated,dispatched,distributed",
    "relief_shipment:ref:relief_shipment:r code:text:r commodity:text:r "
    "donor_name:text:r unit_count:count:r net_grams:grams expiry_on:date "
    "value_cents:cents",
    transitions="pledged>received received>allocated allocated>dispatched dispatched>distributed",
)
RELIEF_DISTRIBUTION_RECORD = declare(
    "humanitarian_relief",
    "relief_distribution_record",
    "planned,ongoing,completed,suspended",
    "relief_shipment:ref:relief_shipment:r reference:text:r "
    "distribution_site:text:r beneficiary_count:count:r distributed_on:date "
    "distribution_cents:cents",
    transitions="planned>ongoing planned>suspended ongoing>completed ongoing>suspended "
    "suspended>ongoing",
)
DONOR_REPORTING_RECORD = declare(
    "humanitarian_relief",
    "donor_reporting_record",
    "drafted,submitted,accepted,queried",
    "relief_shipment:ref:relief_shipment:r reference:text:r donor_name:text:r "
    "report_kind:enum:interim|final|financial:r due_on:date submitted_on:date "
    "preparation_cents:cents",
    transitions="drafted>submitted submitted>accepted submitted>queried queried>submitted",
)
RELIEF_WAREHOUSE_RECEIPT = declare(
    "humanitarian_relief",
    "relief_warehouse_receipt",
    "booked,received,stored,released",
    "relief_shipment:ref:relief_shipment:r "
    "relief_supply_lot:ref:relief_supply_lot code:text:r "
    "warehouse_name:text:r received_units:count:r received_on:date "
    "storage_cents:cents",
    transitions="booked>received received>stored stored>released",
)
COLD_BOX_ASSIGNMENT = declare(
    "humanitarian_relief",
    "cold_box_assignment",
    "reserved,packed,in_transit,returned,cancelled",
    "relief_shipment:ref:relief_shipment:r code:text:r box_serial:text:r "
    "coolant_packs:count assigned_on:date hire_cents:cents return_due_on:date",
    transitions="reserved>packed reserved>cancelled packed>in_transit in_transit>returned",
)
RELIEF_NEEDS_ASSESSMENT = declare(
    "humanitarian_relief",
    "relief_needs_assessment",
    "opened,fieldwork,reported,closed",
    "relief_shipment:ref:relief_shipment:r reference:text:r "
    "assessment_area:text:r household_count:count:r "
    "priority:enum:critical|high|medium:r assessed_on:date "
    "assessment_cents:cents",
    transitions="opened>fieldwork fieldwork>reported reported>closed",
)
RELIEF_CONVOY_ESCORT = declare(
    "humanitarian_relief",
    "relief_convoy_escort",
    "requested,approved,underway,completed,cancelled",
    "relief_shipment:ref:relief_shipment:r reference:text:r "
    "escort_provider:text:r vehicle_count:count:r departure_on:date "
    "escort_cents:cents",
    transitions="requested>approved requested>cancelled approved>underway underway>completed",
)

ENTITIES = (
    RELIEF_SHIPMENT,
    RELIEF_SUPPLY_LOT,
    RELIEF_DISTRIBUTION_RECORD,
    DONOR_REPORTING_RECORD,
    RELIEF_WAREHOUSE_RECEIPT,
    COLD_BOX_ASSIGNMENT,
    RELIEF_NEEDS_ASSESSMENT,
    RELIEF_CONVOY_ESCORT,
)
