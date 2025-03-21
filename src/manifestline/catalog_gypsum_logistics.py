"""Catalogue declarations: gypsum_logistics."""

from manifestline.declarations import declare

GYPSUM_CONSIGNMENT = declare(
    "gypsum_consignment",
    "contracted,crushed,shipped,delivered,cancelled",
    "reference:text:r "
    "gypsum_kind:enum:mined_gypsum|fgd_gypsum|phosphogypsum|recycled_gypsum:r "
    "end_use_kind:enum:plasterboard|cement_retarder|agricultural|plaster:r "
    "wagon_count:count freight_cents:cents ship_on:date",
    transitions="contracted>crushed contracted>cancelled crushed>shipped shipped>delivered",
)
GYPSUM_QUARRY_LOT = declare(
    "gypsum_quarry_lot",
    "blasted,crushed,screened,loaded,rejected",
    "gypsum_consignment:ref:gypsum_consignment:r code:text:r quarry_name:text:r "
    "wagon_count:count lot_weight_grams:grams lot_cents:cents blasted_on:date",
    transitions="blasted>crushed blasted>rejected crushed>screened screened>loaded",
)
GYPSUM_PURITY_ASSAY = declare(
    "gypsum_purity_assay",
    "sampled,tested,passed,failed,retested",
    "gypsum_consignment:ref:gypsum_consignment:r code:text:r calcium_sulfate_bp:bp "
    "free_moisture_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
GYPSUM_CALCINING_RUN = declare(
    "gypsum_calcining_run",
    "queued,calcining,cooled,milled,failed",
    "gypsum_consignment:ref:gypsum_consignment:r code:text:r feed_grams:grams "
    "stucco_grams:grams calcining_cents:cents run_on:date",
    transitions="queued>calcining calcining>cooled cooled>milled calcining>failed failed>queued",
)
GYPSUM_BOARD_PLANT_DELIVERY = declare(
    "gypsum_board_plant_delivery",
    "scheduled,loaded,despatched,delivered,cancelled",
    "gypsum_consignment:ref:gypsum_consignment:r code:text:r plant_name:text:r "
    "truck_count:count delivery_grams:grams delivery_cents:cents delivered_on:date",
    transitions="scheduled>loaded scheduled>cancelled loaded>despatched despatched>delivered",
)
GYPSUM_RADIOACTIVITY_DECLARATION = declare(
    "gypsum_radioactivity_declaration",
    "drafted,surveyed,cleared,rejected",
    "gypsum_consignment:ref:gypsum_consignment:r code:text:r "
    "source_kind:enum:mined|fgd|phosphogypsum|recycled:r survey_count:count "
    "activity_bp:bp declaration_cents:cents declared_on:date",
    transitions="drafted>surveyed surveyed>cleared surveyed>rejected",
)
GYPSUM_STOCKPILE_RECEIPT = declare(
    "gypsum_stockpile_receipt",
    "expected,received,stored,released,wet",
    "gypsum_consignment:ref:gypsum_consignment:r code:text:r stockyard_name:text:r "
    "pile_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>wet wet>stored",
)
GYPSUM_DUST_CONTROL_RECORD = declare(
    "gypsum_dust_control_record",
    "planned,spraying,monitored,completed,breached",
    "gypsum_consignment:ref:gypsum_consignment:r code:text:r "
    "suppressant_kind:enum:water_spray|polymer_crust|wind_fence|covered_conveyor:r "
    "spray_count:count dust_bp:bp control_cents:cents recorded_on:date",
    transitions="planned>spraying spraying>monitored monitored>completed monitored>breached "
    "breached>spraying",
)
