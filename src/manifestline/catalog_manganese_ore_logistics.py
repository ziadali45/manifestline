"""Catalogue declarations: manganese_ore_logistics."""

from manifestline.declarations import declare

MANGANESE_ORE_CONSIGNMENT = declare(
    "manganese_ore_consignment",
    "contracted,stockpiled,shipped,discharged,cancelled",
    "reference:text:r ore_kind:enum:lump_ore|fines|sinter_feed|battery_grade:r "
    "grade_class:enum:high_grade|medium_grade|low_grade|ferruginous:r hold_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>stockpiled contracted>cancelled stockpiled>shipped shipped>discharged",
)
MANGANESE_ORE_STOCKPILE_LOT = declare(
    "manganese_ore_stockpile_lot",
    "mined,crushed,screened,loaded,rejected",
    "manganese_ore_consignment:ref:manganese_ore_consignment:r code:text:r "
    "mine_name:text:r pile_count:count lot_weight_grams:grams lot_cents:cents "
    "mined_on:date",
    transitions="mined>crushed mined>rejected crushed>screened screened>loaded",
)
MANGANESE_ORE_ASSAY_CERTIFICATE = declare(
    "manganese_ore_assay_certificate",
    "sampled,assayed,passed,failed,umpired",
    "manganese_ore_consignment:ref:manganese_ore_consignment:r code:text:r "
    "manganese_grade_bp:bp iron_content_bp:bp sample_count:count assay_cents:cents "
    "assayed_on:date",
    transitions="sampled>assayed assayed>passed assayed>failed failed>umpired umpired>passed "
    "umpired>failed",
)
MANGANESE_ORE_SINTERING_RUN = declare(
    "manganese_ore_sintering_run",
    "queued,sintering,cooled,crushed,failed",
    "manganese_ore_consignment:ref:manganese_ore_consignment:r code:text:r "
    "feed_grams:grams sinter_grams:grams sintering_cents:cents run_on:date",
    transitions="queued>sintering sintering>cooled cooled>crushed sintering>failed failed>queued",
)
MANGANESE_ORE_WASHING_PLANT_RUN = declare(
    "manganese_ore_washing_plant_run",
    "queued,washing,classified,dewatered,failed",
    "manganese_ore_consignment:ref:manganese_ore_consignment:r code:text:r "
    "feed_grams:grams washed_grams:grams washing_cents:cents run_on:date",
    transitions="queued>washing washing>classified classified>dewatered washing>failed "
    "failed>queued",
)
MANGANESE_ORE_EXPORT_DECLARATION = declare(
    "manganese_ore_export_declaration",
    "drafted,filed,cleared,rejected",
    "manganese_ore_consignment:ref:manganese_ore_consignment:r code:text:r "
    "end_use_kind:enum:ferromanganese|silicomanganese|battery_precursor|steel_alloy:r "
    "document_count:count declaration_cents:cents filed_on:date",
    transitions="drafted>filed filed>cleared filed>rejected",
)
MANGANESE_ORE_PORT_STOCKYARD_RECEIPT = declare(
    "manganese_ore_port_stockyard_receipt",
    "expected,received,stored,released,contaminated",
    "manganese_ore_consignment:ref:manganese_ore_consignment:r code:text:r "
    "stockyard_name:text:r pile_count:count stored_weight_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>contaminated "
    "contaminated>stored",
)
MANGANESE_ORE_FERROALLOY_DELIVERY = declare(
    "manganese_ore_ferroalloy_delivery",
    "scheduled,loaded,despatched,delivered,cancelled",
    "manganese_ore_consignment:ref:manganese_ore_consignment:r code:text:r "
    "plant_name:text:r wagon_count:count delivery_grams:grams delivery_cents:cents "
    "delivered_on:date",
    transitions="scheduled>loaded scheduled>cancelled loaded>despatched despatched>delivered",
)
