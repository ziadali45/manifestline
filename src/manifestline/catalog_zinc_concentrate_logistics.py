"""Catalogue declarations: zinc_concentrate_logistics."""

from manifestline.declarations import declare

ZINC_CONCENTRATE_CONSIGNMENT = declare(
    "zinc_concentrate_consignment",
    "contracted,stockpiled,shipped,delivered,cancelled",
    "reference:text:r concentrate_kind:enum:sphalerite|marmatite|mixed_zinc_lead|oxide_carbonate:r "
    "destination_kind:enum:smelter|roaster|blending_terminal|trader_warehouse:r bag_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>stockpiled contracted>cancelled stockpiled>shipped shipped>delivered",
)
ZINC_CONCENTRATE_STOCKPILE_LOT = declare(
    "zinc_concentrate_stockpile_lot",
    "received,blended,stockpiled,loaded,rejected",
    "zinc_concentrate_consignment:ref:zinc_concentrate_consignment:r code:text:r "
    "terminal_name:text:r bag_count:count concentrate_grams:grams lot_cents:cents received_on:date",
    transitions="received>blended received>rejected blended>stockpiled stockpiled>loaded",
)
ZINC_CONCENTRATE_BLENDING_RUN = declare(
    "zinc_concentrate_blending_run",
    "planned,blending,homogenised,loaded,failed",
    "zinc_concentrate_consignment:ref:zinc_concentrate_consignment:r code:text:r "
    "blend_kind:enum:low_iron|high_iron|low_silica:r feed_grams:grams blended_grams:grams "
    "blending_cents:cents run_on:date",
    transitions="planned>blending blending>homogenised homogenised>loaded blending>failed "
    "failed>planned",
)
ZINC_CONCENTRATE_ASSAY_CERTIFICATE = declare(
    "zinc_concentrate_assay_certificate",
    "sampled,assayed,passed,failed,umpired",
    "zinc_concentrate_consignment:ref:zinc_concentrate_consignment:r code:text:r zinc_grade_bp:bp "
    "moisture_bp:bp sample_count:count assay_cents:cents assayed_on:date",
    transitions="sampled>assayed assayed>passed assayed>failed failed>umpired umpired>passed "
    "umpired>failed",
)
ZINC_CONCENTRATE_MOISTURE_TEST = declare(
    "zinc_concentrate_moisture_test",
    "sampled,tested,within_limit,over_limit,retested",
    "zinc_concentrate_consignment:ref:zinc_concentrate_consignment:r code:text:r moisture_bp:bp "
    "tml_bp:bp sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>tested tested>within_limit tested>over_limit over_limit>retested "
    "retested>within_limit retested>over_limit",
)
ZINC_CONCENTRATE_IMSBC_DECLARATION = declare(
    "zinc_concentrate_imsbc_declaration",
    "drafted,declared,verified,rejected",
    "zinc_concentrate_consignment:ref:zinc_concentrate_consignment:r code:text:r "
    "cargo_group:enum:group_a|group_b|group_a_and_b:r document_count:count declaration_cents:cents "
    "declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
ZINC_CONCENTRATE_WAREHOUSE_RECEIPT = declare(
    "zinc_concentrate_warehouse_receipt",
    "expected,received,stored,released,contaminated",
    "zinc_concentrate_consignment:ref:zinc_concentrate_consignment:r code:text:r "
    "warehouse_name:text:r bag_count:count stored_weight_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>contaminated "
    "contaminated>stored",
)
ZINC_CONCENTRATE_BAGGING_ORDER = declare(
    "zinc_concentrate_bagging_order",
    "requested,filled,sealed,despatched,cancelled",
    "zinc_concentrate_consignment:ref:zinc_concentrate_consignment:r code:text:r bag_count:count "
    "bagged_grams:grams bagging_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
