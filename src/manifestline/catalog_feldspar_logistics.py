"""Catalogue declarations: feldspar_logistics."""

from manifestline.declarations import declare

FELDSPAR_CONSIGNMENT = declare(
    "feldspar_consignment",
    "contracted,milled,shipped,delivered,cancelled",
    "reference:text:r feldspar_kind:enum:potash|soda|mixed_alkali|plagioclase:r "
    "product_kind:enum:ceramic_glaze|glass_flux|filler|abrasive:r bulk_bag_count:count "
    "freight_cents:cents ship_on:date",
    transitions=(
        "contracted>milled contracted>cancelled milled>shipped shipped>delivered"
    ),
)
FELDSPAR_ORE_LOT = declare(
    "feldspar_ore_lot",
    "received,graded,beneficiated,milled,rejected",
    "feldspar_consignment:ref:feldspar_consignment:r code:text:r mine_name:text:r "
    "bulk_bag_count:count ore_grams:grams lot_cents:cents received_on:date",
    transitions=(
        "received>graded received>rejected graded>beneficiated beneficiated>milled milled>rejected"
    ),
)
FELDSPAR_FLOTATION_BATCH = declare(
    "feldspar_flotation_batch",
    "queued,conditioned,floated,dewatered,failed",
    "feldspar_consignment:ref:feldspar_consignment:r code:text:r plant_name:text:r "
    "cell_count:count floated_grams:grams flotation_cents:cents floated_on:date",
    transitions=(
        "queued>conditioned conditioned>floated floated>dewatered conditioned>failed failed>queued"
    ),
)
FELDSPAR_ALKALI_ASSAY = declare(
    "feldspar_alkali_assay",
    "sampled,tested,passed,failed,retested",
    "feldspar_consignment:ref:feldspar_consignment:r code:text:r potash_bp:bp soda_bp:bp "
    "sample_count:count assay_cents:cents tested_on:date",
    transitions=(
        "sampled>tested tested>passed tested>failed failed>retested retested>passed "
        "retested>failed"
    ),
)
FELDSPAR_MILLING_RUN = declare(
    "feldspar_milling_run",
    "queued,milling,classified,bagged,failed",
    "feldspar_consignment:ref:feldspar_consignment:r code:text:r mill_kind:enum:ball|roller|jet:r "
    "mill_count:count milled_grams:grams milling_cents:cents milled_on:date",
    transitions=(
        "queued>milling milling>classified classified>bagged milling>failed failed>queued"
    ),
)
FELDSPAR_EXPORT_DECLARATION = declare(
    "feldspar_export_declaration",
    "drafted,declared,verified,rejected",
    "feldspar_consignment:ref:feldspar_consignment:r code:text:r "
    "declaration_kind:enum:origin|alkali_content|iron_content:r mine_count:count "
    "declaration_cents:cents declared_on:date",
    transitions=(
        "drafted>declared declared>verified declared>rejected"
    ),
)
FELDSPAR_WAREHOUSE_RECEIPT = declare(
    "feldspar_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "feldspar_consignment:ref:feldspar_consignment:r code:text:r warehouse_name:text:r "
    "bulk_bag_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions=(
        "expected>received received>stored stored>released received>damaged damaged>stored"
    ),
)
FELDSPAR_BAGGING_ORDER = declare(
    "feldspar_bagging_order",
    "requested,bagged,palletised,despatched,cancelled",
    "feldspar_consignment:ref:feldspar_consignment:r code:text:r bulk_bag_count:count "
    "bagged_grams:grams bagging_cents:cents ordered_on:date",
    transitions=(
        "requested>bagged requested>cancelled bagged>palletised palletised>despatched"
    ),
)
