"""Catalogue declarations: potash_logistics."""

from manifestline.declarations import declare

POTASH_CONSIGNMENT = declare(
    "potash_consignment",
    "contracted,bagged,shipped,delivered,cancelled",
    "reference:text:r potash_kind:enum:mop|sop|kainite|langbeinite:r "
    "grade_class:enum:granular|standard|fine|compacted:r bag_count:count freight_cents:cents "
    "ship_on:date",
    transitions="contracted>bagged contracted>cancelled bagged>shipped shipped>delivered",
)
POTASH_GRANULAR_LOT = declare(
    "potash_granular_lot",
    "compacted,screened,loaded,shipped,rejected",
    "potash_consignment:ref:potash_consignment:r code:text:r mine_name:text:r "
    "wagon_count:count lot_weight_grams:grams lot_cents:cents loaded_on:date",
    transitions="compacted>screened compacted>rejected screened>loaded loaded>shipped "
    "loaded>rejected",
)
POTASH_K2O_ASSAY = declare(
    "potash_k2o_assay",
    "sampled,assayed,passed,failed,retested",
    "potash_consignment:ref:potash_consignment:r code:text:r k2o_bp:bp chloride_bp:bp "
    "sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>assayed assayed>passed assayed>failed failed>retested retested>passed "
    "retested>failed",
)
POTASH_FLOTATION_RUN = declare(
    "potash_flotation_run",
    "queued,conditioning,floated,dried,failed",
    "potash_consignment:ref:potash_consignment:r code:text:r plant_name:text:r "
    "feed_grams:grams concentrate_grams:grams flotation_cents:cents run_on:date",
    transitions="queued>conditioning conditioning>floated floated>dried conditioning>failed "
    "failed>queued",
)
POTASH_ORIGIN_DECLARATION = declare(
    "potash_origin_declaration",
    "drafted,declared,verified,rejected",
    "potash_consignment:ref:potash_consignment:r code:text:r "
    "origin_kind:enum:mined|solution_mined|evaporite|recycled:r lot_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
POTASH_WAREHOUSE_RECEIPT = declare(
    "potash_warehouse_receipt",
    "expected,received,stored,released,caked",
    "potash_consignment:ref:potash_consignment:r code:text:r warehouse_name:text:r "
    "bay_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>caked caked>stored",
)
POTASH_FERTILIZER_BLEND_BATCH = declare(
    "potash_fertilizer_blend_batch",
    "formulated,blended,coated,bagged,scrapped",
    "potash_consignment:ref:potash_consignment:r code:text:r blend_kind:enum:npk|pk|straight:r "
    "coating_kind:enum:anti_caking|dust_suppressant|uncoated:r batch_count:count "
    "blend_grams:grams blending_cents:cents blended_on:date",
    transitions="formulated>blended blended>coated coated>bagged blended>scrapped "
    "scrapped>formulated",
)
POTASH_RAIL_WAGON_ORDER = declare(
    "potash_rail_wagon_order",
    "requested,spotted,loaded,despatched,cancelled",
    "potash_consignment:ref:potash_consignment:r code:text:r wagon_count:count "
    "loaded_grams:grams wagon_cents:cents ordered_on:date",
    transitions="requested>spotted requested>cancelled spotted>loaded loaded>despatched",
)
