"""Catalogue declarations: phosphate_logistics."""

from manifestline.declarations import declare

PHOSPHATE_CONSIGNMENT = declare(
    "phosphate_consignment",
    "contracted,loaded,shipped,delivered,cancelled",
    "reference:text:r phosphate_kind:enum:rock|dap|map|tsp|ssp:r "
    "grade_class:enum:premium|standard|low_grade:r parcel_count:count freight_cents:cents "
    "ship_on:date",
    transitions="contracted>loaded contracted>cancelled loaded>shipped shipped>delivered",
)
PHOSPHATE_ROCK_LOT = declare(
    "phosphate_rock_lot",
    "mined,crushed,loaded,shipped,rejected",
    "phosphate_consignment:ref:phosphate_consignment:r code:text:r mine_name:text:r "
    "parcel_count:count lot_weight_grams:grams lot_cents:cents loaded_on:date",
    transitions="mined>crushed mined>rejected crushed>loaded loaded>shipped loaded>rejected",
)
PHOSPHATE_P2O5_ASSAY = declare(
    "phosphate_p2o5_assay",
    "sampled,assayed,passed,failed,retested",
    "phosphate_consignment:ref:phosphate_consignment:r code:text:r p2o5_bp:bp moisture_bp:bp "
    "sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>assayed assayed>passed assayed>failed failed>retested retested>passed "
    "retested>failed",
)
PHOSPHATE_BENEFICIATION_RUN = declare(
    "phosphate_beneficiation_run",
    "queued,washing,flotation,dried,failed",
    "phosphate_consignment:ref:phosphate_consignment:r code:text:r plant_name:text:r "
    "feed_grams:grams concentrate_grams:grams beneficiation_cents:cents run_on:date",
    transitions="queued>washing washing>flotation flotation>dried washing>failed failed>queued",
)
PHOSPHATE_CADMIUM_DECLARATION = declare(
    "phosphate_cadmium_declaration",
    "drafted,declared,verified,rejected",
    "phosphate_consignment:ref:phosphate_consignment:r code:text:r "
    "cadmium_class:enum:low|standard|high|restricted:r lot_count:count declaration_cents:cents "
    "declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
PHOSPHATE_SILO_STORAGE_RECEIPT = declare(
    "phosphate_silo_storage_receipt",
    "expected,received,stored,released,contaminated",
    "phosphate_consignment:ref:phosphate_consignment:r code:text:r silo_name:text:r "
    "cell_count:count stored_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>contaminated "
    "contaminated>stored",
)
PHOSPHATE_FERTILIZER_BLENDING_BATCH = declare(
    "phosphate_fertilizer_blending_batch",
    "formulated,blended,granulated,bagged,scrapped",
    "phosphate_consignment:ref:phosphate_consignment:r code:text:r "
    "blend_kind:enum:dap|map|npk|ssp:r nutrient_class:enum:high|medium|low:r batch_count:count "
    "blend_grams:grams blending_cents:cents blended_on:date",
    transitions="formulated>blended blended>granulated granulated>bagged blended>scrapped "
    "scrapped>formulated",
)
PHOSPHATE_BULK_VESSEL_LOADING_ORDER = declare(
    "phosphate_bulk_vessel_loading_order",
    "requested,loading,trimmed,sailed,cancelled",
    "phosphate_consignment:ref:phosphate_consignment:r code:text:r hold_count:count "
    "loaded_grams:grams loading_cents:cents ordered_on:date",
    transitions="requested>loading requested>cancelled loading>trimmed trimmed>sailed",
)
