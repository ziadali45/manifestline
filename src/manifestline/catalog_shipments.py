"""Catalogue declarations: shipments."""

from manifestline.declarations import declare

SHIPMENT = declare(
    "shipments",
    "shipment",
    "booked,in_transit,arrived,delivered,closed",
    "reference:text:r booking:ref:booking shipper:ref:shipper:r "
    "consignee:ref:consignee:r mode:enum:sea|air|road|rail:r origin:text:r "
    "destination:text:r etd:date eta:date gross_grams:grams volume_mm3:count",
    transitions=(
        ("booked", "in_transit"),
        ("in_transit", "arrived"),
        ("arrived", "delivered"),
        ("delivered", "closed"),
    ),
)
SHIPMENT_LEG = declare(
    "shipments",
    "shipment_leg",
    "planned,departed,arrived,cancelled",
    "shipment:ref:shipment:r carrier:ref:carrier origin:text:r destination:text:r "
    "departs_on:date arrives_on:date",
)
HOUSE_BILL = declare(
    "shipments",
    "house_bill",
    "draft,issued,surrendered,void",
    "number:text:r shipment:ref:shipment:r shipper:ref:shipper "
    "consignee:ref:consignee issued_on:date freight_terms:enum:prepaid|collect",
)
MASTER_BILL = declare(
    "shipments",
    "master_bill",
    "draft,issued,surrendered,void",
    "number:text:r carrier:ref:carrier:r origin:text:r destination:text:r issued_on:date",
)
CONSOLIDATION = declare(
    "shipments",
    "consolidation",
    "open,closed,departed,arrived",
    "reference:text:r origin:text:r destination:text:r closes_on:date master_bill:ref:master_bill",
)
CONSOLIDATION_MEMBER = declare(
    "shipments",
    "consolidation_member",
    "booked,loaded,removed,delivered",
    "consolidation:ref:consolidation:r shipment:ref:shipment:r gross_grams:grams volume_mm3:count",
    transitions=(("booked", "loaded"), ("booked", "removed"), ("loaded", "delivered")),
)
CONTAINER = declare(
    "shipments",
    "container",
    "available,loaded,in_transit,discharged,returned",
    "number:text:r equipment_type:enum:20gp|40gp|40hc|reefer|flat_rack:r "
    "shipment:ref:shipment tare_grams:grams max_payload_grams:grams",
    transitions=(
        ("available", "loaded"),
        ("loaded", "in_transit"),
        ("in_transit", "discharged"),
        ("discharged", "returned"),
        ("returned", "available"),
    ),
)
SEAL_RECORD = declare(
    "shipments",
    "seal_record",
    "applied,verified,broken,replaced",
    "container:ref:container:r seal_number:text:r applied_on:date verified_by:text",
)

ENTITIES = (
    SHIPMENT,
    SHIPMENT_LEG,
    HOUSE_BILL,
    MASTER_BILL,
    CONSOLIDATION,
    CONSOLIDATION_MEMBER,
    CONTAINER,
    SEAL_RECORD,
)
