"""Catalogue declarations: electronics_logistics."""

from manifestline.declarations import declare

ELECTRONICS_SHIPMENT = declare(
    "electronics_logistics",
    "electronics_shipment",
    "planned,packed,in_transit,delivered,held,cancelled",
    "reference:text:r shipment:ref:shipment manufacturer:text:r "
    "device_type:enum:phones|laptops|tablets|components|appliances:r "
    "carton_count:count:r unit_count:count freight_cents:cents "
    "dispatch_on:date delivery_on:date",
    transitions="planned>packed planned>cancelled packed>in_transit in_transit>delivered "
    "in_transit>held held>delivered held>cancelled",
)
DEVICE_SERIAL_REGISTER = declare(
    "electronics_logistics",
    "device_serial_register",
    "drafted,registered,verified,archived",
    "electronics_shipment:ref:electronics_shipment:r code:text:r "
    "model_name:text:r serial_count:count:r value_cents:cents "
    "registered_on:date",
    transitions="drafted>registered registered>verified verified>archived",
)
LITHIUM_CELL_DECLARATION = declare(
    "electronics_logistics",
    "lithium_cell_declaration",
    "drafted,submitted,approved,rejected,expired",
    "electronics_shipment:ref:electronics_shipment:r code:text:r "
    "battery_type:enum:lithium_ion|lithium_metal:r cell_count:count:r "
    "charge_bp:bp fee_cents:cents declared_on:date",
    transitions="drafted>submitted submitted>approved submitted>rejected approved>expired",
)
ESD_PACK_CHECK = declare(
    "electronics_logistics",
    "esd_pack_check",
    "scheduled,checking,passed,failed,closed",
    "electronics_shipment:ref:electronics_shipment:r code:text:r checker:text "
    "sample_count:count:r failed_count:count pass_bp:bp fee_cents:cents "
    "checked_on:date",
    transitions="scheduled>checking checking>passed checking>failed passed>closed failed>closed",
)
DEVICE_REFURBISHMENT_ORDER = declare(
    "electronics_logistics",
    "device_refurbishment_order",
    "raised,diagnosed,repairing,tested,returned,rejected",
    "electronics_shipment:ref:electronics_shipment:r code:text:r "
    "device_model:text:r unit_count:count:r repair_cents:cents due_on:date",
    transitions="raised>diagnosed raised>rejected diagnosed>repairing repairing>tested "
    "tested>returned",
)
ELECTRONICS_SECURITY_ESCORT = declare(
    "electronics_logistics",
    "electronics_security_escort",
    "planned,assigned,escorting,completed,cancelled",
    "electronics_shipment:ref:electronics_shipment:r code:text:r "
    "provider_name:text:r guard_count:count escort_cents:cents escort_on:date",
    transitions="planned>assigned planned>cancelled assigned>escorting escorting>completed",
)
DEVICE_RETURN_AUTHORISATION = declare(
    "electronics_logistics",
    "device_return_authorisation",
    "requested,approved,received,inspected,closed,rejected",
    "electronics_shipment:ref:electronics_shipment:r code:text:r "
    "reason:text:r unit_count:count:r refund_cents:cents requested_on:date",
    transitions="requested>approved requested>rejected approved>received "
    "received>inspected inspected>closed",
)
ELECTRONICS_INSURANCE_COVER = declare(
    "electronics_logistics",
    "electronics_insurance_cover",
    "quoted,bound,active,expired,cancelled",
    "electronics_shipment:ref:electronics_shipment:r code:text:r "
    "insurer_name:text:r insured_value_cents:cents premium_cents:cents "
    "starts_on:date ends_on:date",
    transitions="quoted>bound quoted>cancelled bound>active active>expired",
)

ENTITIES = (
    ELECTRONICS_SHIPMENT,
    DEVICE_SERIAL_REGISTER,
    LITHIUM_CELL_DECLARATION,
    ESD_PACK_CHECK,
    DEVICE_REFURBISHMENT_ORDER,
    ELECTRONICS_SECURITY_ESCORT,
    DEVICE_RETURN_AUTHORISATION,
    ELECTRONICS_INSURANCE_COVER,
)
