"""Catalogue declarations: cross_border_parcels."""

from manifestline.declarations import declare

CROSS_BORDER_PARCEL = declare(
    "cross_border_parcels",
    "cross_border_parcel",
    "accepted,exported,in_transit,customs_hold,out_for_delivery,delivered,returned",
    "reference:text:r shipper:ref:shipper consignee:ref:consignee "
    "origin_country:text:r destination_country:text:r "
    "service:enum:standard|express|economy|return:r weight_grams:grams:r "
    "postage_cents:cents posted_on:date",
    transitions="accepted>exported exported>in_transit in_transit>customs_hold "
    "in_transit>out_for_delivery customs_hold>out_for_delivery "
    "customs_hold>returned out_for_delivery>delivered "
    "out_for_delivery>returned",
)
PARCEL_CUSTOMS_DECLARATION = declare(
    "cross_border_parcels",
    "parcel_customs_declaration",
    "drafted,submitted,assessed,cleared,held",
    "cross_border_parcel:ref:cross_border_parcel:r code:text:r "
    "contents:text:r hs_code:text declared_value_cents:cents duty_bp:bp "
    "declared_on:date",
    transitions="drafted>submitted submitted>assessed assessed>cleared assessed>held held>cleared",
)
PARCEL_DUTY_PAYMENT = declare(
    "cross_border_parcels",
    "parcel_duty_payment",
    "assessed,requested,paid,waived,refunded",
    "parcel_customs_declaration:ref:parcel_customs_declaration:r "
    "reference:text:r payer:enum:sender|recipient|broker:r "
    "amount_cents:cents:r paid_on:date",
    transitions="assessed>requested requested>paid requested>waived paid>refunded",
)
PARCEL_HUB_SORT = declare(
    "cross_border_parcels",
    "parcel_hub_sort",
    "received,sorted,mis_sorted,resorted,dispatched",
    "cross_border_parcel:ref:cross_border_parcel:r code:text:r "
    "hub_name:text:r sort_lane:text handling_cents:cents sorted_on:date "
    "scanned:bool",
    transitions="received>sorted sorted>dispatched sorted>mis_sorted mis_sorted>resorted "
    "resorted>dispatched",
)
PARCEL_LAST_MILE_ATTEMPT = declare(
    "cross_border_parcels",
    "parcel_last_mile_attempt",
    "scheduled,out_for_delivery,delivered,failed,returned",
    "cross_border_parcel:ref:cross_border_parcel:r code:text:r "
    "attempt_count:count:r courier_name:text "
    "outcome:enum:pending|delivered|absent|refused|address_issue:r "
    "fee_cents:cents attempted_on:date",
    transitions="scheduled>out_for_delivery out_for_delivery>delivered "
    "out_for_delivery>failed failed>scheduled failed>returned",
)
PARCEL_RETURN_SHIPMENT = declare(
    "cross_border_parcels",
    "parcel_return_shipment",
    "raised,authorised,in_transit,received,restocked,disposed",
    "cross_border_parcel:ref:cross_border_parcel:r reference:text:r "
    "reason:enum:refused|undeliverable|damaged|customs_hold:r "
    "weight_grams:grams return_freight_cents:cents returned_on:date",
    transitions="raised>authorised authorised>in_transit in_transit>received "
    "received>restocked received>disposed",
)
PARCEL_LOCKER_DROP = declare(
    "cross_border_parcels",
    "parcel_locker_drop",
    "booked,deposited,collected,expired,returned",
    "cross_border_parcel:ref:cross_border_parcel:r code:text:r "
    "locker_bank:text:r compartment_size:enum:small|medium|large:r "
    "fee_cents:cents expires_on:date pin_issued:bool",
    transitions="booked>deposited deposited>collected deposited>expired expired>returned",
)
PARCEL_LINEHAUL_MANIFEST = declare(
    "cross_border_parcels",
    "parcel_linehaul_manifest",
    "drafted,loaded,departed,arrived,reconciled,short",
    "carrier:ref:carrier code:text:r origin_hub:text:r destination_hub:text:r "
    "parcel_count:count:r total_grams:grams linehaul_cents:cents "
    "departs_on:date",
    transitions="drafted>loaded loaded>departed departed>arrived arrived>reconciled "
    "arrived>short short>reconciled",
)

ENTITIES = (
    CROSS_BORDER_PARCEL,
    PARCEL_CUSTOMS_DECLARATION,
    PARCEL_DUTY_PAYMENT,
    PARCEL_HUB_SORT,
    PARCEL_LAST_MILE_ATTEMPT,
    PARCEL_RETURN_SHIPMENT,
    PARCEL_LOCKER_DROP,
    PARCEL_LINEHAUL_MANIFEST,
)
