"""Catalogue declarations: nickel_logistics."""

from manifestline.declarations import declare

NICKEL_CONSIGNMENT = declare(
    "nickel_consignment",
    "booked,loaded,in_transit,delivered,cancelled",
    "reference:text:r "
    "product_form:enum:cathode|briquette|pellet|ferronickel|nickel_pig_iron:r "
    "purity_grade:enum:class_one|class_two:r drum_count:count freight_cents:cents "
    "ship_on:date",
    transitions="booked>loaded booked>cancelled loaded>in_transit in_transit>delivered",
)
NICKEL_CATHODE_BUNDLE = declare(
    "nickel_cathode_bundle",
    "strapped,weighed,shipped,rejected",
    "nickel_consignment:ref:nickel_consignment:r code:text:r "
    "bundle_form:enum:full_plate|cut_plate|broken_cathode:r plate_count:count "
    "bundle_weight_grams:grams bundle_cents:cents packed_on:date",
    transitions="strapped>weighed strapped>rejected weighed>shipped weighed>rejected",
)
NICKEL_ASSAY_CERTIFICATE = declare(
    "nickel_assay_certificate",
    "sampled,analysed,passed,failed,retested",
    "nickel_consignment:ref:nickel_consignment:r code:text:r laboratory_name:text:r "
    "nickel_content_bp:bp cobalt_content_bp:bp sample_count:count assay_cents:cents "
    "sampled_on:date",
    transitions="sampled>analysed analysed>passed analysed>failed failed>retested "
    "retested>passed retested>failed",
)
NICKEL_DRUM_PACK = declare(
    "nickel_drum_pack",
    "planned,packed,despatched,delivered,cancelled",
    "nickel_consignment:ref:nickel_consignment:r code:text:r "
    "drum_kind:enum:steel_open_head|fibre|plastic_lined:r drum_count:count "
    "pack_weight_grams:grams moisture_barrier:bool packing_cents:cents packed_on:date",
    transitions="planned>packed planned>cancelled packed>despatched despatched>delivered",
)
NICKEL_FERRONICKEL_LOT = declare(
    "nickel_ferronickel_lot",
    "cast,cooled,graded,shipped,rejected",
    "nickel_consignment:ref:nickel_consignment:r code:text:r furnace_name:text:r "
    "lot_weight_grams:grams nickel_grade_bp:bp ingot_count:count lot_cents:cents "
    "cast_on:date",
    transitions="cast>cooled cooled>graded graded>shipped graded>rejected",
)
NICKEL_BONDED_WAREHOUSE_RECEIPT = declare(
    "nickel_bonded_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "nickel_consignment:ref:nickel_consignment:r code:text:r warehouse_name:text:r "
    "pallet_count:count stored_weight_grams:grams warrant_issued:bool storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
NICKEL_PRICE_FIXATION = declare(
    "nickel_price_fixation",
    "offered,fixed,confirmed,expired",
    "nickel_consignment:ref:nickel_consignment:r code:text:r exchange:enum:lme|shfe:r "
    "quotational_period:enum:prompt|monthly_average|quarterly_average:r contract_count:count "
    "fixation_cents:cents fixed_on:date",
    transitions="offered>fixed offered>expired fixed>confirmed",
)
NICKEL_SECURITY_ESCORT = declare(
    "nickel_security_escort",
    "booked,escorted,handed_over,cancelled",
    "nickel_consignment:ref:nickel_consignment:r code:text:r escort_firm:text:r "
    "guard_count:count route_km:count sealed_load:bool escort_cents:cents escorted_on:date",
    transitions="booked>escorted booked>cancelled escorted>handed_over",
)
ENTITIES = (
    NICKEL_CONSIGNMENT,
    NICKEL_CATHODE_BUNDLE,
    NICKEL_ASSAY_CERTIFICATE,
    NICKEL_DRUM_PACK,
    NICKEL_FERRONICKEL_LOT,
    NICKEL_BONDED_WAREHOUSE_RECEIPT,
    NICKEL_PRICE_FIXATION,
    NICKEL_SECURITY_ESCORT,
)
