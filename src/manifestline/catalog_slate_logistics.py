"""Catalogue declarations: slate_logistics."""

from manifestline.declarations import declare

SLATE_CONSIGNMENT = declare(
    "slate_consignment",
    "contracted,split,shipped,delivered,cancelled",
    "reference:text:r slate_kind:enum:roofing|flooring|cladding|paving:r "
    "finish_kind:enum:natural_cleft|honed|polished|riven:r crate_count:count freight_cents:cents "
    "ship_on:date",
    transitions=(
        "contracted>split contracted>cancelled split>shipped shipped>delivered"
    ),
)
SLATE_BLOCK_LOT = declare(
    "slate_block_lot",
    "received,graded,split,trimmed,rejected",
    "slate_consignment:ref:slate_consignment:r code:text:r quarry_name:text:r crate_count:count "
    "block_grams:grams lot_cents:cents received_on:date",
    transitions=(
        "received>graded received>rejected graded>split split>trimmed trimmed>rejected"
    ),
)
SLATE_SPLITTING_BATCH = declare(
    "slate_splitting_batch",
    "queued,splitting,inspected,stacked,failed",
    "slate_consignment:ref:slate_consignment:r code:text:r bench_name:text:r block_count:count "
    "split_grams:grams splitting_cents:cents split_on:date",
    transitions=(
        "queued>splitting splitting>inspected inspected>stacked splitting>failed failed>queued"
    ),
)
SLATE_FLEXURAL_ASSAY = declare(
    "slate_flexural_assay",
    "sampled,tested,passed,failed,retested",
    "slate_consignment:ref:slate_consignment:r code:text:r water_absorption_bp:bp "
    "delamination_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions=(
        "sampled>tested tested>passed tested>failed failed>retested retested>passed "
        "retested>failed"
    ),
)
SLATE_TRIMMING_RUN = declare(
    "slate_trimming_run",
    "queued,trimming,inspected,crated,failed",
    "slate_consignment:ref:slate_consignment:r code:text:r "
    "trim_kind:enum:guillotine|sawn|waterjet:r saw_count:count trimmed_grams:grams "
    "trimming_cents:cents trimmed_on:date",
    transitions=(
        "queued>trimming trimming>inspected inspected>crated trimming>failed failed>queued"
    ),
)
SLATE_ORIGIN_DECLARATION = declare(
    "slate_origin_declaration",
    "drafted,declared,verified,rejected",
    "slate_consignment:ref:slate_consignment:r code:text:r "
    "declaration_kind:enum:origin|quarry_source|ce_marking:r quarry_count:count "
    "declaration_cents:cents declared_on:date",
    transitions=(
        "drafted>declared declared>verified declared>rejected"
    ),
)
SLATE_WAREHOUSE_RECEIPT = declare(
    "slate_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "slate_consignment:ref:slate_consignment:r code:text:r warehouse_name:text:r crate_count:count "
    "stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions=(
        "expected>received received>stored stored>released received>damaged damaged>stored"
    ),
)
SLATE_CRATING_ORDER = declare(
    "slate_crating_order",
    "requested,packed,strapped,despatched,cancelled",
    "slate_consignment:ref:slate_consignment:r code:text:r crate_count:count crated_grams:grams "
    "crating_cents:cents ordered_on:date",
    transitions=(
        "requested>packed requested>cancelled packed>strapped strapped>despatched"
    ),
)
