"""Catalogue declarations: cork_logistics."""

from manifestline.declarations import declare

CORK_CONSIGNMENT = declare(
    "cork_consignment",
    "contracted,baled,shipped,delivered,cancelled",
    "reference:text:r cork_kind:enum:natural_stopper|agglomerated|granulate|insulation_board:r "
    "grade_kind:enum:premium|standard|commercial:r bale_count:count freight_cents:cents "
    "ship_on:date",
    transitions="contracted>baled contracted>cancelled baled>shipped shipped>delivered",
)
CORK_BARK_HARVEST_LOT = declare(
    "cork_bark_harvest_lot",
    "stripped,stacked,dried,graded,rejected",
    "cork_consignment:ref:cork_consignment:r code:text:r forest_name:text:r plank_count:count "
    "bark_grams:grams lot_cents:cents stripped_on:date",
    transitions="stripped>stacked stripped>rejected stacked>dried dried>graded graded>rejected",
)
CORK_BOILING_TREATMENT = declare(
    "cork_boiling_treatment",
    "queued,boiling,rested,flattened,failed",
    "cork_consignment:ref:cork_consignment:r code:text:r vat_name:text:r plank_count:count "
    "boiled_grams:grams treatment_cents:cents treated_on:date",
    transitions="queued>boiling boiling>rested rested>flattened boiling>failed failed>queued",
)
CORK_TCA_SCREENING_CERTIFICATE = declare(
    "cork_tca_screening_certificate",
    "sampled,tested,passed,failed,retested",
    "cork_consignment:ref:cork_consignment:r code:text:r contamination_bp:bp moisture_bp:bp "
    "sample_count:count screening_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
CORK_STOPPER_PUNCHING_RUN = declare(
    "cork_stopper_punching_run",
    "queued,punching,sorted,packed,failed",
    "cork_consignment:ref:cork_consignment:r code:text:r "
    "stopper_format:enum:natural|colmate|twin_top|champagne:r stopper_count:count "
    "punched_grams:grams punching_cents:cents punched_on:date",
    transitions="queued>punching punching>sorted sorted>packed punching>failed failed>queued",
)
CORK_FOREST_CERTIFICATION_DECLARATION = declare(
    "cork_forest_certification_declaration",
    "drafted,declared,verified,rejected",
    "cork_consignment:ref:cork_consignment:r code:text:r scheme_kind:enum:fsc|pefc|organic:r "
    "forest_count:count declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
CORK_WAREHOUSE_RECEIPT = declare(
    "cork_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "cork_consignment:ref:cork_consignment:r code:text:r warehouse_name:text:r bale_count:count "
    "stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
CORK_BALE_PRESSING_ORDER = declare(
    "cork_bale_pressing_order",
    "requested,pressed,banded,despatched,cancelled",
    "cork_consignment:ref:cork_consignment:r code:text:r bale_count:count pressed_grams:grams "
    "pressing_cents:cents ordered_on:date",
    transitions="requested>pressed requested>cancelled pressed>banded banded>despatched",
)
