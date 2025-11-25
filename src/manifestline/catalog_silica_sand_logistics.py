"""Catalogue declarations: silica_sand_logistics."""

from manifestline.declarations import declare

SILICA_SAND_CONSIGNMENT = declare(
    "silica_sand_consignment",
    "contracted,washed,shipped,delivered,cancelled",
    "reference:text:r sand_kind:enum:frac|glass|foundry|filter:r "
    "grade_kind:enum:coarse|medium|fine|extra_fine:r bulk_bag_count:count freight_cents:cents "
    "ship_on:date",
    transitions=(
        "contracted>washed contracted>cancelled washed>shipped shipped>delivered"
    ),
)
SILICA_SAND_PIT_LOT = declare(
    "silica_sand_pit_lot",
    "received,graded,washed,dried,rejected",
    "silica_sand_consignment:ref:silica_sand_consignment:r code:text:r pit_name:text:r "
    "bulk_bag_count:count sand_grams:grams lot_cents:cents received_on:date",
    transitions=(
        "received>graded received>rejected graded>washed washed>dried dried>rejected"
    ),
)
SILICA_SAND_WASHING_BATCH = declare(
    "silica_sand_washing_batch",
    "queued,washing,classified,dewatered,failed",
    "silica_sand_consignment:ref:silica_sand_consignment:r code:text:r plant_name:text:r "
    "batch_count:count washed_grams:grams washing_cents:cents washed_on:date",
    transitions=(
        "queued>washing washing>classified classified>dewatered washing>failed failed>queued"
    ),
)
SILICA_SAND_PURITY_ASSAY = declare(
    "silica_sand_purity_assay",
    "sampled,tested,passed,failed,retested",
    "silica_sand_consignment:ref:silica_sand_consignment:r code:text:r silica_bp:bp "
    "iron_oxide_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions=(
        "sampled>tested tested>passed tested>failed failed>retested retested>passed "
        "retested>failed"
    ),
)
SILICA_SAND_SCREENING_RUN = declare(
    "silica_sand_screening_run",
    "queued,screening,inspected,bagged,failed",
    "silica_sand_consignment:ref:silica_sand_consignment:r code:text:r "
    "screen_kind:enum:vibrating|rotary|air_classified:r screen_count:count screened_grams:grams "
    "screening_cents:cents screened_on:date",
    transitions=(
        "queued>screening screening>inspected inspected>bagged screening>failed failed>queued"
    ),
)
SILICA_SAND_EXPORT_DECLARATION = declare(
    "silica_sand_export_declaration",
    "drafted,declared,verified,rejected",
    "silica_sand_consignment:ref:silica_sand_consignment:r code:text:r "
    "declaration_kind:enum:origin|silica_content|respirable_silica:r pit_count:count "
    "declaration_cents:cents declared_on:date",
    transitions=(
        "drafted>declared declared>verified declared>rejected"
    ),
)
SILICA_SAND_SILO_RECEIPT = declare(
    "silica_sand_silo_receipt",
    "expected,received,stored,released,contaminated",
    "silica_sand_consignment:ref:silica_sand_consignment:r code:text:r silo_name:text:r "
    "bulk_bag_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions=(
        "expected>received received>stored stored>released received>contaminated "
        "contaminated>stored"
    ),
)
SILICA_SAND_BAGGING_ORDER = declare(
    "silica_sand_bagging_order",
    "requested,bagged,palletised,despatched,cancelled",
    "silica_sand_consignment:ref:silica_sand_consignment:r code:text:r bulk_bag_count:count "
    "bagged_grams:grams bagging_cents:cents ordered_on:date",
    transitions=(
        "requested>bagged requested>cancelled bagged>palletised palletised>despatched"
    ),
)
