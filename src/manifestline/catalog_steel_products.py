"""Catalogue declarations: steel_products."""

from manifestline.declarations import declare

STEEL_SHIPMENT = declare(
    "steel_products",
    "steel_shipment",
    "booked,loaded,in_transit,discharged,delivered,cancelled",
    "reference:text:r shipment:ref:shipment "
    "product_form:enum:coil|plate|beam|pipe|rebar|billet:r grade_name:text:r "
    "weight_grams:grams:r freight_cents:cents load_on:date",
    transitions="booked>loaded booked>cancelled loaded>in_transit in_transit>discharged "
    "discharged>delivered",
)
STEEL_COIL = declare(
    "steel_products",
    "steel_coil",
    "received,stored,loaded,delivered,held",
    "steel_shipment:ref:steel_shipment:r code:text:r width_mm:mm thickness_mm:mm "
    "weight_grams:grams value_cents:cents received_on:date",
    transitions="received>stored received>held stored>loaded held>stored loaded>delivered",
)
MILL_CERTIFICATE = declare(
    "steel_products",
    "mill_certificate",
    "requested,issued,verified,rejected",
    "steel_shipment:ref:steel_shipment:r reference:text:r mill_name:text:r "
    "heat_number:text:r tensile_mpa:count handling_cents:cents issued_on:date",
    transitions="requested>issued issued>verified issued>rejected",
)
STEEL_BUNDLE = declare(
    "steel_products",
    "steel_bundle",
    "packed,weighed,loaded,delivered",
    "steel_shipment:ref:steel_shipment:r code:text:r piece_count:count:r "
    "length_mm:mm weight_grams:grams packing_cents:cents",
    transitions="packed>weighed weighed>loaded loaded>delivered",
)
RUST_DAMAGE_CLAIM = declare(
    "steel_products",
    "rust_damage_claim",
    "reported,surveyed,claimed,settled,rejected",
    "steel_shipment:ref:steel_shipment:r reference:text:r affected_coils:count "
    "corrosion_bp:bp claim_cents:cents reported_on:date",
    transitions="reported>surveyed surveyed>claimed surveyed>rejected claimed>settled",
)
STEEL_STORAGE_LOT = declare(
    "steel_products",
    "steel_storage_lot",
    "booked,stored,released,overdue",
    "steel_shipment:ref:steel_shipment:r code:text:r warehouse_name:text:r "
    "bay_count:count storage_cents:cents stored_on:date",
    transitions="booked>stored stored>released stored>overdue overdue>released",
)
STEEL_QUALITY_TEST = declare(
    "steel_products",
    "steel_quality_test",
    "scheduled,testing,passed,failed",
    "steel_coil:ref:steel_coil:r code:text:r "
    "test_type:enum:tensile|bend|hardness|ultrasonic|chemical:r "
    "sample_count:count fee_cents:cents tested_on:date",
    transitions="scheduled>testing testing>passed testing>failed",
)
STEEL_CUTTING_ORDER = declare(
    "steel_products",
    "steel_cutting_order",
    "requested,cutting,completed,cancelled",
    "steel_coil:ref:steel_coil:r reference:text:r target_width_mm:mm:r "
    "pieces_produced:count scrap_grams:grams cutting_cents:cents "
    "requested_on:date",
    transitions="requested>cutting requested>cancelled cutting>completed",
)

ENTITIES = (
    STEEL_SHIPMENT,
    STEEL_COIL,
    MILL_CERTIFICATE,
    STEEL_BUNDLE,
    RUST_DAMAGE_CLAIM,
    STEEL_STORAGE_LOT,
    STEEL_QUALITY_TEST,
    STEEL_CUTTING_ORDER,
)
