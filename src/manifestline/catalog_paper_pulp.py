"""Catalogue declarations: paper_pulp."""

from manifestline.declarations import declare

PULP_SHIPMENT = declare(
    "paper_pulp",
    "pulp_shipment",
    "planned,loaded,in_transit,delivered,damaged,rejected",
    "reference:text:r shipment:ref:shipment "
    "pulp_grade:enum:bleached_softwood|bleached_hardwood|unbleached|recycled:r "
    "bale_count:count:r freight_cents:cents dispatch_on:date "
    "arrival_on:date",
    transitions="planned>loaded planned>rejected loaded>in_transit in_transit>delivered "
    "in_transit>damaged damaged>delivered damaged>rejected",
)
PAPER_REEL_LOT = declare(
    "paper_pulp",
    "paper_reel_lot",
    "produced,wrapped,dispatched,delivered",
    "pulp_shipment:ref:pulp_shipment:r code:text:r reel_count:count:r "
    "reel_width_mm:mm grammage_gsm:count value_cents:cents "
    "produced_on:date",
    transitions="produced>wrapped wrapped>dispatched dispatched>delivered",
)
PULP_MOISTURE_TEST = declare(
    "paper_pulp",
    "pulp_moisture_test",
    "sampled,testing,passed,failed",
    "pulp_shipment:ref:pulp_shipment:r code:text:r moisture_bp:bp:r "
    "sample_count:count lab_name:text fee_cents:cents tested_on:date",
    transitions="sampled>testing testing>passed testing>failed",
)
PAPER_MILL_ORDER = declare(
    "paper_pulp",
    "paper_mill_order",
    "placed,confirmed,in_production,fulfilled,cancelled",
    "code:text:r mill_name:text:r paper_grade:text:r ordered_grams:grams "
    "order_value_cents:cents due_on:date",
    transitions="placed>confirmed placed>cancelled confirmed>in_production in_production>fulfilled",
)
RECYCLED_FIBRE_INTAKE = declare(
    "paper_pulp",
    "recycled_fibre_intake",
    "booked,received,graded,accepted,rejected",
    "code:text:r supplier_name:text:r intake_grams:grams:r "
    "contamination_bp:bp purchase_cents:cents received_on:date",
    transitions="booked>received received>graded graded>accepted graded>rejected",
)
REEL_DAMAGE_CLAIM = declare(
    "paper_pulp",
    "reel_damage_claim",
    "raised,surveyed,settled,rejected,closed",
    "pulp_shipment:ref:pulp_shipment:r reference:text:r "
    "damaged_reels:count:r claim_cents:cents surveyor:text raised_on:date",
    transitions="raised>surveyed surveyed>settled surveyed>rejected settled>closed rejected>closed",
)
PAPER_ROLL_STOCK_LOT = declare(
    "paper_pulp",
    "paper_roll_stock_lot",
    "counted,stored,reserved,dispatched",
    "code:text:r warehouse_name:text:r roll_count:count:r "
    "stock_grams:grams storage_cents:cents counted_on:date",
    transitions="counted>stored stored>reserved stored>dispatched reserved>dispatched",
)
PULP_QUALITY_CERTIFICATE = declare(
    "paper_pulp",
    "pulp_quality_certificate",
    "requested,testing,issued,refused",
    "pulp_shipment:ref:pulp_shipment:r code:text:r brightness_bp:bp "
    "viscosity_count:count issuer:text fee_cents:cents issued_on:date",
    transitions="requested>testing testing>issued testing>refused",
)

ENTITIES = (
    PULP_SHIPMENT,
    PAPER_REEL_LOT,
    PULP_MOISTURE_TEST,
    PAPER_MILL_ORDER,
    RECYCLED_FIBRE_INTAKE,
    REEL_DAMAGE_CLAIM,
    PAPER_ROLL_STOCK_LOT,
    PULP_QUALITY_CERTIFICATE,
)
