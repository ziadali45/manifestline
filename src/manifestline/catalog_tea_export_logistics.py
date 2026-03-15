"""Catalogue declarations: tea_export_logistics."""

from manifestline.declarations import declare

TEA_CONSIGNMENT = declare(
    "tea_consignment",
    "contracted,blended,shipped,delivered,cancelled",
    "reference:text:r leaf_kind:enum:assam|darjeeling|ceylon|kenyan_ctc|sencha:r "
    "pack_kind:enum:chest|paper_sack|foil_liner|retail_carton:r chest_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>blended contracted>cancelled blended>shipped shipped>delivered",
)
TEA_GARDEN_LOT = declare(
    "tea_garden_lot",
    "received,graded,accepted,rejected",
    "tea_consignment:ref:tea_consignment:r code:text:r garden_name:text:r chest_count:count "
    "leaf_grams:grams leaf_cents:cents received_on:date",
    transitions="received>graded received>rejected graded>accepted accepted>rejected",
)
TEA_WITHERING_BATCH = declare(
    "tea_withering_batch",
    "spread,withered,rolled,oxidised,failed",
    "tea_consignment:ref:tea_consignment:r code:text:r trough_name:text:r "
    "trough_count:count withered_grams:grams withering_cents:cents withered_on:date",
    transitions="spread>withered spread>failed withered>rolled rolled>oxidised withered>failed",
)
TEA_TASTING_ASSAY = declare(
    "tea_tasting_assay",
    "sampled,infused,passed,failed,retasted",
    "tea_consignment:ref:tea_consignment:r code:text:r liquor_strength_bp:bp "
    "astringency_bp:bp sample_count:count tasting_cents:cents tasted_on:date",
    transitions="sampled>infused infused>passed infused>failed failed>retasted "
    "retasted>passed retasted>failed",
)
TEA_BLENDING_RUN = declare(
    "tea_blending_run",
    "queued,blending,sieved,bulked,failed",
    "tea_consignment:ref:tea_consignment:r code:text:r "
    "blend_kind:enum:breakfast|earl_grey|masala|green|herbal:r drum_count:count "
    "blended_grams:grams blending_cents:cents blended_on:date",
    transitions="queued>blending blending>sieved sieved>bulked blending>failed failed>queued",
)
TEA_EXPORT_CERTIFICATE = declare(
    "tea_export_certificate",
    "drafted,declared,verified,rejected",
    "tea_consignment:ref:tea_consignment:r code:text:r "
    "certificate_kind:enum:origin|pesticide_residue|phytosanitary|fairtrade:r "
    "estate_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
TEA_WAREHOUSE_RECEIPT = declare(
    "tea_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "tea_consignment:ref:tea_consignment:r code:text:r warehouse_name:text:r "
    "chest_count:count stored_leaf_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
TEA_CHEST_PACKING_ORDER = declare(
    "tea_chest_packing_order",
    "requested,lined,filled,sealed,despatched,cancelled",
    "tea_consignment:ref:tea_consignment:r code:text:r chest_count:count "
    "packed_leaf_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>lined requested>cancelled lined>filled filled>sealed sealed>despatched",
)
