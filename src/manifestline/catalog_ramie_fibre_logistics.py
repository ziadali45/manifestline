"""Catalogue declarations: ramie_fibre_logistics."""

from manifestline.declarations import declare

RAMIE_CONSIGNMENT = declare(
    "ramie_consignment",
    "contracted,degummed,shipped,delivered,cancelled",
    "reference:text:r cultivar_kind:enum:zhongzhu|xiangzhu|local_white:r "
    "output_kind:enum:spinning_fibre|yarn|fabric|blend_top:r bale_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>degummed contracted>cancelled degummed>shipped shipped>delivered",
)
RAMIE_RIBBON_LOT = declare(
    "ramie_ribbon_lot",
    "received,scraped,degummed,rejected",
    "ramie_consignment:ref:ramie_consignment:r code:text:r grower_name:text:r "
    "bale_count:count ribbon_grams:grams ribbon_cents:cents received_on:date",
    transitions="received>scraped received>rejected scraped>degummed degummed>rejected",
)
RAMIE_DEGUMMING_BATCH = declare(
    "ramie_degumming_batch",
    "loaded,boiled,washed,softened,failed",
    "ramie_consignment:ref:ramie_consignment:r code:text:r vat_name:text:r vat_count:count "
    "degummed_grams:grams degumming_cents:cents degummed_on:date",
    transitions="loaded>boiled loaded>failed boiled>washed washed>softened boiled>failed",
)
RAMIE_GUM_ASSAY = declare(
    "ramie_gum_assay",
    "sampled,dissolved,passed,failed,retested",
    "ramie_consignment:ref:ramie_consignment:r code:text:r residual_gum_bp:bp "
    "whiteness_bp:bp sample_count:count gum_testing_cents:cents tested_on:date",
    transitions="sampled>dissolved dissolved>passed dissolved>failed failed>retested "
    "retested>passed retested>failed",
)
RAMIE_DRAFTING_RUN = declare(
    "ramie_drafting_run",
    "queued,drafting,combed,slivered,failed",
    "ramie_consignment:ref:ramie_consignment:r code:text:r "
    "sliver_kind:enum:fine|medium|coarse|blend:r frame_count:count drafted_grams:grams "
    "drafting_cents:cents drafted_on:date",
    transitions="queued>drafting drafting>combed combed>slivered drafting>failed failed>queued",
)
RAMIE_ORIGIN_CERTIFICATE = declare(
    "ramie_origin_certificate",
    "drafted,declared,verified,rejected",
    "ramie_consignment:ref:ramie_consignment:r code:text:r "
    "certificate_kind:enum:origin|degumming_method|fibre_content:r farm_count:count "
    "certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
RAMIE_WAREHOUSE_RECEIPT = declare(
    "ramie_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "ramie_consignment:ref:ramie_consignment:r code:text:r warehouse_name:text:r "
    "bale_count:count stored_ramie_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
RAMIE_BALE_PACKING_ORDER = declare(
    "ramie_bale_packing_order",
    "requested,packed,stitched,despatched,cancelled",
    "ramie_consignment:ref:ramie_consignment:r code:text:r bale_count:count "
    "packed_ramie_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>packed requested>cancelled packed>stitched stitched>despatched",
)
