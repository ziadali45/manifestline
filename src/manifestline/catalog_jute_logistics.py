"""Catalogue declarations: jute_logistics."""

from manifestline.declarations import declare

JUTE_CONSIGNMENT = declare(
    "jute_consignment",
    "contracted,baled,shipped,delivered,cancelled",
    "reference:text:r fibre_kind:enum:tossa|white|mesta|kenaf_blend:r "
    "product_kind:enum:hessian|sacking|yarn|twine|geotextile:r bale_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>baled contracted>cancelled baled>shipped shipped>delivered",
)
JUTE_FIBRE_LOT = declare(
    "jute_fibre_lot",
    "received,graded,softened,spun,rejected",
    "jute_consignment:ref:jute_consignment:r code:text:r supplier_name:text:r bale_count:count "
    "fibre_grams:grams lot_cents:cents received_on:date",
    transitions="received>graded received>rejected graded>softened softened>spun spun>rejected",
)
JUTE_RETTING_BATCH = declare(
    "jute_retting_batch",
    "bundled,submerged,retted,dried,failed",
    "jute_consignment:ref:jute_consignment:r code:text:r pond_name:text:r bundle_count:count "
    "retted_grams:grams retting_cents:cents retted_on:date",
    transitions="bundled>submerged bundled>failed submerged>retted retted>dried submerged>failed",
)
JUTE_MOISTURE_ASSAY = declare(
    "jute_moisture_assay",
    "sampled,tested,passed,failed,retested",
    "jute_consignment:ref:jute_consignment:r code:text:r moisture_bp:bp trash_bp:bp "
    "sample_count:count assay_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
JUTE_WEAVING_RUN = declare(
    "jute_weaving_run",
    "queued,weaving,inspected,rolled,failed",
    "jute_consignment:ref:jute_consignment:r code:text:r "
    "weave_kind:enum:plain|twill|herringbone:r loom_count:count woven_grams:grams "
    "weaving_cents:cents woven_on:date",
    transitions="queued>weaving weaving>inspected inspected>rolled weaving>failed failed>queued",
)
JUTE_EXPORT_DECLARATION = declare(
    "jute_export_declaration",
    "drafted,declared,verified,rejected",
    "jute_consignment:ref:jute_consignment:r code:text:r "
    "declaration_kind:enum:origin|fibre_content|phytosanitary:r farm_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
JUTE_WAREHOUSE_RECEIPT = declare(
    "jute_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "jute_consignment:ref:jute_consignment:r code:text:r warehouse_name:text:r bale_count:count "
    "stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
JUTE_BALING_ORDER = declare(
    "jute_baling_order",
    "requested,pressed,banded,despatched,cancelled",
    "jute_consignment:ref:jute_consignment:r code:text:r bale_count:count baled_grams:grams "
    "baling_cents:cents ordered_on:date",
    transitions="requested>pressed requested>cancelled pressed>banded banded>despatched",
)
