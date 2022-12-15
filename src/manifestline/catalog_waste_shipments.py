"""Catalogue declarations: waste_shipments."""

from manifestline.declarations import declare

WASTE_SHIPMENT = declare(
    "waste_shipments",
    "waste_shipment",
    "planned,collected,in_transit,delivered,rejected,returned",
    "reference:text:r shipment:ref:shipment waste_stream:text:r "
    "waste_category:enum:municipal|industrial|medical|electronic|construction:r "
    "load_grams:grams:r freight_cents:cents collected_on:date "
    "delivered_on:date",
    transitions="planned>collected planned>rejected collected>in_transit "
    "in_transit>delivered in_transit>returned returned>collected",
)
WASTE_TRANSFER_NOTE = declare(
    "waste_shipments",
    "waste_transfer_note",
    "drafted,issued,signed,archived,voided",
    "waste_shipment:ref:waste_shipment:r code:text:r producer_name:text:r "
    "carrier_name:text note_grams:grams fee_cents:cents issued_on:date",
    transitions="drafted>issued drafted>voided issued>signed signed>archived",
)
HAZARDOUS_WASTE_CONSIGNMENT = declare(
    "waste_shipments",
    "hazardous_waste_consignment",
    "prepared,declared,accepted,disposed,rejected",
    "waste_shipment:ref:waste_shipment:r code:text:r "
    "hazard_property:text:r package_count:count:r disposal_cents:cents "
    "manifested_on:date",
    transitions="prepared>declared declared>accepted declared>rejected accepted>disposed",
)
RECYCLING_FACILITY_RECEIPT = declare(
    "waste_shipments",
    "recycling_facility_receipt",
    "expected,received,processed,closed",
    "waste_shipment:ref:waste_shipment:r code:text:r facility_name:text:r "
    "accepted_grams:grams:r recovery_bp:bp gate_fee_cents:cents "
    "received_on:date",
    transitions="expected>received received>processed processed>closed",
)
WASTE_BROKER_REGISTRATION = declare(
    "waste_shipments",
    "waste_broker_registration",
    "applied,registered,refused,suspended,expired",
    "code:text:r broker_name:text:r country:text bond_cents:cents "
    "registered_on:date expires_on:date",
    transitions="applied>registered applied>refused registered>suspended "
    "registered>expired suspended>registered",
)
LANDFILL_DISPOSAL_TICKET = declare(
    "waste_shipments",
    "landfill_disposal_ticket",
    "issued,weighed,buried,closed",
    "waste_shipment:ref:waste_shipment:r code:text:r landfill_name:text:r "
    "buried_grams:grams tipping_cents:cents disposed_on:date",
    transitions="issued>weighed weighed>buried buried>closed",
)
WASTE_REJECTION_NOTICE = declare(
    "waste_shipments",
    "waste_rejection_notice",
    "raised,notified,returned,closed",
    "waste_shipment:ref:waste_shipment:r reference:text:r reason:text:r "
    "returned_grams:grams handling_cents:cents issued_on:date",
    transitions="raised>notified notified>returned returned>closed notified>closed",
)
SCRAP_METAL_LOT = declare(
    "waste_shipments",
    "scrap_metal_lot",
    "received,graded,sold,shipped",
    "code:text:r metal_type:text:r lot_grams:grams:r purity_bp:bp sale_cents:cents graded_on:date",
    transitions="received>graded graded>sold sold>shipped",
)

ENTITIES = (
    WASTE_SHIPMENT,
    WASTE_TRANSFER_NOTE,
    HAZARDOUS_WASTE_CONSIGNMENT,
    RECYCLING_FACILITY_RECEIPT,
    WASTE_BROKER_REGISTRATION,
    LANDFILL_DISPOSAL_TICKET,
    WASTE_REJECTION_NOTICE,
    SCRAP_METAL_LOT,
)
