"""Catalogue declarations: coir_fibre_logistics."""

from manifestline.declarations import declare

COIR_CONSIGNMENT = declare(
    "coir_consignment",
    "contracted,cured,shipped,delivered,cancelled",
    "reference:text:r coir_kind:enum:brown|white|bristle|mattress:r "
    "output_kind:enum:rope|doormat|growing_medium|erosion_blanket:r bale_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>cured contracted>cancelled cured>shipped shipped>delivered",
)
COIR_HUSK_LOT = declare(
    "coir_husk_lot",
    "received,soaked,defibred,rejected",
    "coir_consignment:ref:coir_consignment:r code:text:r grove_name:text:r bale_count:count "
    "husk_grams:grams husk_cents:cents received_on:date",
    transitions="received>soaked received>rejected soaked>defibred defibred>rejected",
)
COIR_CURING_BATCH = declare(
    "coir_curing_batch",
    "pitted,soaking,cured,washed,failed",
    "coir_consignment:ref:coir_consignment:r code:text:r pit_name:text:r pit_count:count "
    "cured_grams:grams curing_cents:cents cured_on:date",
    transitions="pitted>soaking pitted>failed soaking>cured cured>washed soaking>failed",
)
COIR_SALT_ASSAY = declare(
    "coir_salt_assay",
    "sampled,leached,passed,failed,retested",
    "coir_consignment:ref:coir_consignment:r code:text:r salt_bp:bp ec_bp:bp "
    "sample_count:count salt_testing_cents:cents tested_on:date",
    transitions="sampled>leached leached>passed leached>failed failed>retested "
    "retested>passed retested>failed",
)
COIR_SPINNING_RUN = declare(
    "coir_spinning_run",
    "queued,spinning,twisted,coiled,failed",
    "coir_consignment:ref:coir_consignment:r code:text:r "
    "yarn_kind:enum:vycome|anjengo|alapat|rope_yarn:r wheel_count:count "
    "spun_coir_grams:grams spinning_cents:cents spun_on:date",
    transitions="queued>spinning spinning>twisted twisted>coiled spinning>failed failed>queued",
)
COIR_EXPORT_DECLARATION = declare(
    "coir_export_declaration",
    "drafted,declared,verified,rejected",
    "coir_consignment:ref:coir_consignment:r code:text:r "
    "filing_kind:enum:origin|salt_content|phytosanitary:r grove_count:count "
    "filing_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
COIR_WAREHOUSE_RECEIPT = declare(
    "coir_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "coir_consignment:ref:coir_consignment:r code:text:r warehouse_name:text:r "
    "bale_count:count stored_coir_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
COIR_BALE_STRAPPING_ORDER = declare(
    "coir_bale_strapping_order",
    "requested,compressed,strapped,despatched,cancelled",
    "coir_consignment:ref:coir_consignment:r code:text:r bale_count:count "
    "strapped_coir_grams:grams strapping_cents:cents ordered_on:date",
    transitions="requested>compressed requested>cancelled compressed>strapped strapped>despatched",
)
