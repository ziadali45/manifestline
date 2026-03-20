"""Catalogue declarations: limestone_logistics."""

from manifestline.declarations import declare

LIMESTONE_CONSIGNMENT = declare(
    "limestone_consignment",
    "contracted,crushed,shipped,delivered,cancelled",
    "reference:text:r limestone_kind:enum:high_calcium|dolomitic|oolitic|chalky:r "
    "product_kind:enum:aggregate|dimension_stone|quicklime_feed|cement_feed:r wagon_count:count "
    "freight_cents:cents ship_on:date",
    transitions=(
        "contracted>crushed contracted>cancelled crushed>shipped shipped>delivered"
    ),
)
LIMESTONE_QUARRY_LOT = declare(
    "limestone_quarry_lot",
    "received,graded,crushed,screened,rejected",
    "limestone_consignment:ref:limestone_consignment:r code:text:r quarry_name:text:r "
    "wagon_count:count stone_grams:grams lot_cents:cents received_on:date",
    transitions=(
        "received>graded received>rejected graded>crushed crushed>screened screened>rejected"
    ),
)
LIMESTONE_CALCINING_BATCH = declare(
    "limestone_calcining_batch",
    "charged,heated,calcined,cooled,failed",
    "limestone_consignment:ref:limestone_consignment:r code:text:r kiln_name:text:r "
    "charge_count:count calcined_grams:grams calcining_cents:cents calcined_on:date",
    transitions=(
        "charged>heated charged>failed heated>calcined calcined>cooled heated>failed"
    ),
)
LIMESTONE_PURITY_ASSAY = declare(
    "limestone_purity_assay",
    "sampled,tested,passed,failed,retested",
    "limestone_consignment:ref:limestone_consignment:r code:text:r calcium_carbonate_bp:bp "
    "silica_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions=(
        "sampled>tested tested>passed tested>failed failed>retested retested>passed "
        "retested>failed"
    ),
)
LIMESTONE_CRUSHING_RUN = declare(
    "limestone_crushing_run",
    "queued,crushing,screened,stockpiled,failed",
    "limestone_consignment:ref:limestone_consignment:r code:text:r "
    "crush_kind:enum:jaw|cone|impact:r crusher_count:count crushed_grams:grams "
    "crushing_cents:cents crushed_on:date",
    transitions=(
        "queued>crushing crushing>screened screened>stockpiled crushing>failed failed>queued"
    ),
)
LIMESTONE_EXPORT_DECLARATION = declare(
    "limestone_export_declaration",
    "drafted,declared,verified,rejected",
    "limestone_consignment:ref:limestone_consignment:r code:text:r "
    "declaration_kind:enum:origin|carbonate_content|quarry_source:r quarry_count:count "
    "declaration_cents:cents declared_on:date",
    transitions=(
        "drafted>declared declared>verified declared>rejected"
    ),
)
LIMESTONE_SILO_RECEIPT = declare(
    "limestone_silo_receipt",
    "expected,received,stored,released,contaminated",
    "limestone_consignment:ref:limestone_consignment:r code:text:r silo_name:text:r "
    "wagon_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions=(
        "expected>received received>stored stored>released received>contaminated "
        "contaminated>stored"
    ),
)
LIMESTONE_LOADING_ORDER = declare(
    "limestone_loading_order",
    "requested,loaded,weighed,despatched,cancelled",
    "limestone_consignment:ref:limestone_consignment:r code:text:r wagon_count:count "
    "loaded_grams:grams loading_cents:cents ordered_on:date",
    transitions=(
        "requested>loaded requested>cancelled loaded>weighed weighed>despatched"
    ),
)
