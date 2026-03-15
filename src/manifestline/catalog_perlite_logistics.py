"""Catalogue declarations: perlite_logistics."""

from manifestline.declarations import declare

PERLITE_CONSIGNMENT = declare(
    "perlite_consignment",
    "contracted,expanded,shipped,delivered,cancelled",
    "reference:text:r perlite_kind:enum:crude_ore|expanded_fines|expanded_coarse|microspheres:r "
    "product_kind:enum:insulation|growing_medium|filter_aid|lightweight_aggregate:r "
    "bulk_bag_count:count freight_cents:cents ship_on:date",
    transitions=(
        "contracted>expanded contracted>cancelled expanded>shipped shipped>delivered"
    ),
)
PERLITE_ORE_LOT = declare(
    "perlite_ore_lot",
    "received,graded,crushed,expanded,rejected",
    "perlite_consignment:ref:perlite_consignment:r code:text:r mine_name:text:r "
    "bulk_bag_count:count ore_grams:grams lot_cents:cents received_on:date",
    transitions=(
        "received>graded received>rejected graded>crushed crushed>expanded expanded>rejected"
    ),
)
PERLITE_EXPANSION_BATCH = declare(
    "perlite_expansion_batch",
    "queued,preheated,expanded,cooled,failed",
    "perlite_consignment:ref:perlite_consignment:r code:text:r furnace_name:text:r "
    "batch_count:count expanded_grams:grams expansion_cents:cents expanded_on:date",
    transitions=(
        "queued>preheated preheated>expanded expanded>cooled preheated>failed failed>queued"
    ),
)
PERLITE_DENSITY_ASSAY = declare(
    "perlite_density_assay",
    "sampled,tested,passed,failed,retested",
    "perlite_consignment:ref:perlite_consignment:r code:text:r expansion_ratio_bp:bp "
    "moisture_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions=(
        "sampled>tested tested>passed tested>failed failed>retested retested>passed "
        "retested>failed"
    ),
)
PERLITE_SCREENING_RUN = declare(
    "perlite_screening_run",
    "queued,screening,inspected,bagged,failed",
    "perlite_consignment:ref:perlite_consignment:r code:text:r "
    "screen_kind:enum:vibrating|air_classified|rotary:r screen_count:count screened_grams:grams "
    "screening_cents:cents screened_on:date",
    transitions=(
        "queued>screening screening>inspected inspected>bagged screening>failed failed>queued"
    ),
)
PERLITE_EXPORT_DECLARATION = declare(
    "perlite_export_declaration",
    "drafted,declared,verified,rejected",
    "perlite_consignment:ref:perlite_consignment:r code:text:r "
    "declaration_kind:enum:origin|bulk_density|moisture:r mine_count:count declaration_cents:cents "
    "declared_on:date",
    transitions=(
        "drafted>declared declared>verified declared>rejected"
    ),
)
PERLITE_WAREHOUSE_RECEIPT = declare(
    "perlite_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "perlite_consignment:ref:perlite_consignment:r code:text:r warehouse_name:text:r "
    "bulk_bag_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions=(
        "expected>received received>stored stored>released received>damaged damaged>stored"
    ),
)
PERLITE_BAGGING_ORDER = declare(
    "perlite_bagging_order",
    "requested,bagged,palletised,despatched,cancelled",
    "perlite_consignment:ref:perlite_consignment:r code:text:r bulk_bag_count:count "
    "bagged_grams:grams bagging_cents:cents ordered_on:date",
    transitions=(
        "requested>bagged requested>cancelled bagged>palletised palletised>despatched"
    ),
)
