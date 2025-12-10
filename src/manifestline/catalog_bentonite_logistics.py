"""Catalogue declarations: bentonite_logistics."""

from manifestline.declarations import declare

BENTONITE_CONSIGNMENT = declare(
    "bentonite_consignment",
    "contracted,activated,shipped,delivered,cancelled",
    "reference:text:r bentonite_kind:enum:sodium|calcium|organophilic|acid_activated:r "
    "product_kind:enum:drilling_mud|foundry_binder|cat_litter|iron_ore_pelletising:r "
    "bulk_bag_count:count freight_cents:cents ship_on:date",
    transitions=(
        "contracted>activated contracted>cancelled activated>shipped shipped>delivered"
    ),
)
BENTONITE_PIT_LOT = declare(
    "bentonite_pit_lot",
    "received,graded,dried,activated,rejected",
    "bentonite_consignment:ref:bentonite_consignment:r code:text:r pit_name:text:r "
    "bulk_bag_count:count clay_grams:grams lot_cents:cents received_on:date",
    transitions=(
        "received>graded received>rejected graded>dried dried>activated activated>rejected"
    ),
)
BENTONITE_ACTIVATION_BATCH = declare(
    "bentonite_activation_batch",
    "queued,mixed,activated,cured,failed",
    "bentonite_consignment:ref:bentonite_consignment:r code:text:r plant_name:text:r "
    "batch_count:count activated_grams:grams activation_cents:cents activated_on:date",
    transitions=(
        "queued>mixed mixed>activated activated>cured mixed>failed failed>queued"
    ),
)
BENTONITE_SWELLING_ASSAY = declare(
    "bentonite_swelling_assay",
    "sampled,tested,passed,failed,retested",
    "bentonite_consignment:ref:bentonite_consignment:r code:text:r swelling_bp:bp moisture_bp:bp "
    "sample_count:count assay_cents:cents tested_on:date",
    transitions=(
        "sampled>tested tested>passed tested>failed failed>retested retested>passed "
        "retested>failed"
    ),
)
BENTONITE_MILLING_RUN = declare(
    "bentonite_milling_run",
    "queued,milling,classified,bagged,failed",
    "bentonite_consignment:ref:bentonite_consignment:r code:text:r "
    "mill_kind:enum:roller|hammer|pin:r mill_count:count milled_grams:grams milling_cents:cents "
    "milled_on:date",
    transitions=(
        "queued>milling milling>classified classified>bagged milling>failed failed>queued"
    ),
)
BENTONITE_EXPORT_DECLARATION = declare(
    "bentonite_export_declaration",
    "drafted,declared,verified,rejected",
    "bentonite_consignment:ref:bentonite_consignment:r code:text:r "
    "declaration_kind:enum:origin|swelling_index|moisture:r pit_count:count "
    "declaration_cents:cents declared_on:date",
    transitions=(
        "drafted>declared declared>verified declared>rejected"
    ),
)
BENTONITE_WAREHOUSE_RECEIPT = declare(
    "bentonite_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "bentonite_consignment:ref:bentonite_consignment:r code:text:r warehouse_name:text:r "
    "bulk_bag_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions=(
        "expected>received received>stored stored>released received>damaged damaged>stored"
    ),
)
BENTONITE_BAGGING_ORDER = declare(
    "bentonite_bagging_order",
    "requested,bagged,palletised,despatched,cancelled",
    "bentonite_consignment:ref:bentonite_consignment:r code:text:r bulk_bag_count:count "
    "bagged_grams:grams bagging_cents:cents ordered_on:date",
    transitions=(
        "requested>bagged requested>cancelled bagged>palletised palletised>despatched"
    ),
)
