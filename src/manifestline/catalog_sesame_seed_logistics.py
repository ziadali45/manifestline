"""Catalogue declarations: sesame_seed_logistics."""

from manifestline.declarations import declare

SESAME_CONSIGNMENT = declare(
    "sesame_consignment",
    "contracted,cleaned,shipped,delivered,cancelled",
    "reference:text:r seed_kind:enum:hulled|natural_white|black|golden:r "
    "grade_kind:enum:bakery_grade|tahini_grade|oil_press|spice_blend:r bag_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>cleaned contracted>cancelled cleaned>shipped shipped>delivered",
)
SESAME_HARVEST_LOT = declare(
    "sesame_harvest_lot",
    "received,cleaned,accepted,rejected",
    "sesame_consignment:ref:sesame_consignment:r code:text:r farm_name:text:r "
    "bag_count:count seed_grams:grams seed_cents:cents received_on:date",
    transitions="received>cleaned received>rejected cleaned>accepted accepted>rejected",
)
SESAME_HULLING_BATCH = declare(
    "sesame_hulling_batch",
    "soaked,hulled,washed,dried,failed",
    "sesame_consignment:ref:sesame_consignment:r code:text:r line_name:text:r "
    "tank_count:count hulled_grams:grams hulling_cents:cents hulled_on:date",
    transitions="soaked>hulled soaked>failed hulled>washed washed>dried hulled>failed",
)
SESAME_PURITY_ASSAY = declare(
    "sesame_purity_assay",
    "sampled,sieved,passed,failed,retested",
    "sesame_consignment:ref:sesame_consignment:r code:text:r purity_bp:bp "
    "foreign_matter_bp:bp sample_count:count testing_cents:cents tested_on:date",
    transitions="sampled>sieved sieved>passed sieved>failed failed>retested retested>passed "
    "retested>failed",
)
SESAME_SORTING_RUN = declare(
    "sesame_sorting_run",
    "queued,sorting,graded,bagged,failed",
    "sesame_consignment:ref:sesame_consignment:r code:text:r "
    "sort_kind:enum:colour|gravity|magnetic|size:r sorter_count:count sorted_grams:grams "
    "sorting_cents:cents sorted_on:date",
    transitions="queued>sorting sorting>graded graded>bagged sorting>failed failed>queued",
)
SESAME_EXPORT_DECLARATION = declare(
    "sesame_export_declaration",
    "drafted,declared,verified,rejected",
    "sesame_consignment:ref:sesame_consignment:r code:text:r "
    "filing_kind:enum:origin|aflatoxin_free|phytosanitary|non_gmo:r grower_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
SESAME_WAREHOUSE_RECEIPT = declare(
    "sesame_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "sesame_consignment:ref:sesame_consignment:r code:text:r warehouse_name:text:r "
    "bag_count:count stored_seed_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
SESAME_BAGGING_ORDER = declare(
    "sesame_bagging_order",
    "requested,filled,stitched,despatched,cancelled",
    "sesame_consignment:ref:sesame_consignment:r code:text:r bag_count:count "
    "bagged_grams:grams bagging_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>stitched stitched>despatched",
)
