"""Catalogue declarations: valuables."""

from manifestline.declarations import declare

VALUABLE_SHIPMENT = declare(
    "valuables",
    "valuable_shipment",
    "booked,sealed,in_transit,delivered,cancelled",
    "reference:text:r shipment:ref:shipment origin_vault:text:r "
    "destination_vault:text:r "
    "commodity:enum:bullion|currency|jewellery|documents:r "
    "parcel_count:count:r freight_cents:cents dispatch_on:date",
    transitions="booked>sealed booked>cancelled sealed>in_transit in_transit>delivered",
)
VALUABLE_PARCEL = declare(
    "valuables",
    "valuable_parcel",
    "registered,sealed,in_transit,delivered,held",
    "valuable_shipment:ref:valuable_shipment:r code:text:r contents:text:r "
    "weight_grams:grams:r declared_value_cents:cents seal_number:text",
    transitions="registered>sealed sealed>in_transit in_transit>delivered in_transit>held "
    "held>delivered",
)
VAULT_DEPOSIT_RECORD = declare(
    "valuables",
    "vault_deposit_record",
    "expected,received,stored,released,audited",
    "valuable_shipment:ref:valuable_shipment:r code:text:r vault_name:text:r "
    "shelf_code:text deposit_value_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released stored>audited audited>stored",
)
ARMORED_VEHICLE_RUN = declare(
    "valuables",
    "armored_vehicle_run",
    "scheduled,loaded,en_route,arrived,closed",
    "valuable_shipment:ref:valuable_shipment:r code:text:r "
    "vehicle_plate:text:r crew_size:count:r route_name:text "
    "run_cost_cents:cents run_on:date",
    transitions="scheduled>loaded loaded>en_route en_route>arrived arrived>closed",
)
VALUABLE_ESCORT_ASSIGNMENT = declare(
    "valuables",
    "valuable_escort_assignment",
    "assigned,briefed,escorting,handed_over,closed",
    "valuable_shipment:ref:valuable_shipment:r code:text:r "
    "staff_member:ref:staff_member escort_name:text:r fee_cents:cents "
    "travel_cost_cents:cents starts_on:date",
    transitions="assigned>briefed briefed>escorting escorting>handed_over handed_over>closed",
)
BULLION_BAR_RECORD = declare(
    "valuables",
    "bullion_bar_record",
    "registered,assayed,sealed,shipped,delivered",
    "valuable_parcel:ref:valuable_parcel:r code:text:r "
    "metal:enum:gold|silver|platinum:r fineness_bp:bp weight_grams:grams:r "
    "value_cents:cents assayed_on:date",
    transitions="registered>assayed assayed>sealed sealed>shipped shipped>delivered",
)
VALUABLE_SEAL_CHECK = declare(
    "valuables",
    "valuable_seal_check",
    "scheduled,checking,intact,broken,closed",
    "valuable_parcel:ref:valuable_parcel:r code:text:r checker:text:r "
    "seal_number:text:r fee_cents:cents checked_on:date",
    transitions="scheduled>checking checking>intact checking>broken intact>closed broken>closed",
)
VALUABLE_INSURANCE_COVER = declare(
    "valuables",
    "valuable_insurance_cover",
    "drafted,bound,active,claim_open,expired",
    "valuable_shipment:ref:valuable_shipment:r code:text:r "
    "insured_value_cents:cents:r premium_bp:bp premium_cents:cents "
    "starts_on:date ends_on:date",
    transitions="drafted>bound bound>active active>claim_open active>expired claim_open>expired",
)

ENTITIES = (
    VALUABLE_SHIPMENT,
    VALUABLE_PARCEL,
    VAULT_DEPOSIT_RECORD,
    ARMORED_VEHICLE_RUN,
    VALUABLE_ESCORT_ASSIGNMENT,
    BULLION_BAR_RECORD,
    VALUABLE_SEAL_CHECK,
    VALUABLE_INSURANCE_COVER,
)
