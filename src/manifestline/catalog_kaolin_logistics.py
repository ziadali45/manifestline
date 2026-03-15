"""Catalogue declarations: kaolin_logistics."""

from manifestline.declarations import declare

KAOLIN_CONSIGNMENT = declare(
    "kaolin_consignment",
    "contracted,refined,shipped,delivered,cancelled",
    "reference:text:r kaolin_kind:enum:china_clay|ball_clay|halloysite|calcined:r "
    "product_kind:enum:paper_coating|ceramic|paint_filler|rubber_filler:r pallet_count:count "
    "freight_cents:cents ship_on:date",
    transitions=(
        "contracted>refined contracted>cancelled refined>shipped shipped>delivered"
    ),
)
KAOLIN_PIT_LOT = declare(
    "kaolin_pit_lot",
    "received,graded,blunged,refined,rejected",
    "kaolin_consignment:ref:kaolin_consignment:r code:text:r pit_name:text:r pallet_count:count "
    "clay_grams:grams lot_cents:cents received_on:date",
    transitions=(
        "received>graded received>rejected graded>blunged blunged>refined refined>rejected"
    ),
)
KAOLIN_BLUNGING_BATCH = declare(
    "kaolin_blunging_batch",
    "queued,blunged,classified,filter_pressed,failed",
    "kaolin_consignment:ref:kaolin_consignment:r code:text:r plant_name:text:r batch_count:count "
    "blunged_grams:grams blunging_cents:cents blunged_on:date",
    transitions=(
        "queued>blunged blunged>classified classified>filter_pressed blunged>failed failed>queued"
    ),
)
KAOLIN_BRIGHTNESS_ASSAY = declare(
    "kaolin_brightness_assay",
    "sampled,tested,passed,failed,retested",
    "kaolin_consignment:ref:kaolin_consignment:r code:text:r brightness_bp:bp grit_bp:bp "
    "sample_count:count assay_cents:cents tested_on:date",
    transitions=(
        "sampled>tested tested>passed tested>failed failed>retested retested>passed "
        "retested>failed"
    ),
)
KAOLIN_DRYING_RUN = declare(
    "kaolin_drying_run",
    "queued,drying,inspected,bagged,failed",
    "kaolin_consignment:ref:kaolin_consignment:r code:text:r dryer_kind:enum:spray|rotary|flash:r "
    "dryer_count:count dried_grams:grams drying_cents:cents dried_on:date",
    transitions=(
        "queued>drying drying>inspected inspected>bagged drying>failed failed>queued"
    ),
)
KAOLIN_EXPORT_DECLARATION = declare(
    "kaolin_export_declaration",
    "drafted,declared,verified,rejected",
    "kaolin_consignment:ref:kaolin_consignment:r code:text:r "
    "declaration_kind:enum:origin|brightness|moisture:r pit_count:count declaration_cents:cents "
    "declared_on:date",
    transitions=(
        "drafted>declared declared>verified declared>rejected"
    ),
)
KAOLIN_WAREHOUSE_RECEIPT = declare(
    "kaolin_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "kaolin_consignment:ref:kaolin_consignment:r code:text:r warehouse_name:text:r "
    "pallet_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions=(
        "expected>received received>stored stored>released received>damaged damaged>stored"
    ),
)
KAOLIN_BAGGING_ORDER = declare(
    "kaolin_bagging_order",
    "requested,bagged,palletised,despatched,cancelled",
    "kaolin_consignment:ref:kaolin_consignment:r code:text:r pallet_count:count bagged_grams:grams "
    "bagging_cents:cents ordered_on:date",
    transitions=(
        "requested>bagged requested>cancelled bagged>palletised palletised>despatched"
    ),
)
